import sys
sys.path.insert(0, "scripts")
from bk import sec, ex, tab, replace

P = "scripts/book/ch08.json"


# ============================ 8.4 Computer graphics ============================
S = [
 sec("Display hardware, raster vs vector graphics and frame buffers", [
  r"Graphics hardware draws images in two fundamental ways. **Random-scan (vector) displays** deflect an electron beam directly along geometric line strokes — razor-sharp lines, zero jagged aliasing, but poor at filled photorealistic scenes. **Raster-scan displays** (every modern monitor/phone/TV) sweep a grid of discrete **pixels** stored in a **Frame Buffer (VRAM)**. For width $W$, height $H$, and color depth $b$ bits/pixel (e.g., 24-bit True Color = 8 bits each for R, G, B), frame buffer size is:",
  r"$$\text{Frame Buffer (bytes)} = \frac{W \times H \times b}{8} \tag{8.6}$$",
  r"In classic CRT color displays, **Shadow Mask** uses 3 RGB electron guns through a perforated mask to produce millions of colors (raster), whereas **Beam Penetration** uses 1 gun hitting 2 phosphor layers (red/green) at varying voltages, yielding only **4 colors** (red, orange, yellow, green — vector). Modern flat panels use **LCD** (liquid crystals modulating a backlight) and **OLED** (self-emissive pixels, true black).",
 ]),

 sec("Scan-conversion: DDA vs Bresenham's line algorithm", [
  r"Drawing a mathematical line from $(x_1, y_1)$ to $(x_2, y_2)$ on a discrete pixel grid is called **rasterization (scan conversion)**. The **DDA (Digital Differential Analyzer)** steps along the longer axis ($\text{steps} = \max(|\Delta x|, |\Delta y|)$) adding floating-point increments $x_{\text{inc}} = \Delta x/\text{steps}$, $y_{\text{inc}} = \Delta y/\text{steps}$ and rounding at every pixel — simple, but slow due to floating-point arithmetic and prone to cumulative rounding drift.",
  r"**Bresenham's Line Algorithm** eliminates all floating-point math and rounding by tracking an **integer decision parameter $p_k$**. For slope $0 < m < 1$ ($\Delta x > \Delta y > 0$):",
  r"$$p_0 = 2\Delta y - \Delta x; \quad \text{if } p_k < 0: (x_k+1, y_k),\; p_{k+1} = p_k + 2\Delta y; \quad \text{else: } (x_k+1, y_k+1),\; p_{k+1} = p_k + 2\Delta y - 2\Delta x \tag{8.7}$$",
  r"Using only integer addition and bit-shifts, Bresenham's is blazingly fast and exact — directly implementable in GPU silicon.",
 ]),

 sec("Midpoint circle algorithm and polygon filling", [
  r"A circle $x^2 + y^2 = r^2$ has **8-way symmetry**: computing one pixel $(x, y)$ in the first octant ($0 \le x \le y$) immediately plots all 8 symmetric points $(\pm x, \pm y)$ and $(\pm y, \pm x)$ — slashing computation by **$87.5\%$** ($1/8$ of the circle!). The **Midpoint Circle Algorithm** starts at $(0, r)$ with integer decision parameter $p_0 = 1 - r$: if $p_k < 0$, pick $(x_k+1, y_k)$ and set $p_{k+1} = p_k + 2x_{k+1} + 1$; else pick $(x_k+1, y_k-1)$ and set $p_{k+1} = p_k + 2x_{k+1} + 1 - 2y_{k+1}$.",
  r"Filled regions use **Scan-Line Polygon Fill** (sorted edge table + parity rule) or seed-based **Boundary Fill** / **Flood Fill** (4-connected vs 8-connected neighbours).",
 ]),
]

EX = [
 ex("Frame buffer memory calculation",
    r"Calculate the minimum frame buffer size (in MB) for a $1920 \times 1080$ Full HD display with 24-bit True Color.",
    [r"Bytes $= \frac{1920 \times 1080 \times 24}{8} = 1920 \times 1080 \times 3 = 6{,}220{,}800\text{ bytes}$.",
     r"In MiB: $6{,}220{,}800 / (1024 \times 1024) \approx 5.93\text{ MiB}$ (or $6.22\text{ MB}$ decimal)."],
    "24 bits = 3 bytes/pixel; 32-bit RGBA = 4 bytes/pixel."),
 ex("Tracing Bresenham's line algorithm",
    r"Rasterize the first 3 pixels from $(2, 2)$ to $(7, 5)$ using Bresenham's algorithm.",
    [r"$\Delta x = 5, \Delta y = 3$ ($0 < m = 0.6 < 1$). Constants: $2\Delta y = 6$, $2\Delta y - 2\Delta x = -4$.",
     r"$p_0 = 2(3) - 5 = +1 \ge 0 \implies$ plot $(3, 3)$, $p_1 = 1 + (-4) = -3$.",
     r"$p_1 = -3 < 0 \implies$ plot $(4, 3)$, $p_2 = -3 + 6 = +3$.",
     r"$p_2 = +3 \ge 0 \implies$ plot $(5, 4)$, $p_3 = 3 - 4 = -1$."],
    r"Pure integer math: $p_k < 0$ stays on same $y$ ($+2\Delta y$); $p_k \ge 0$ steps $y+1$ ($+2\Delta y - 2\Delta x$)."),
 ex("Midpoint circle first step",
    r"For a circle of radius $r = 10$ centered at $(0,0)$, find $p_0$ and the first plotted point after $(0, 10)$.",
    [r"$p_0 = 1 - r = 1 - 10 = -9 < 0$.",
     r"Since $p_0 < 0$, move East to $(1, 10)$ and update $p_1 = -9 + 2(1) + 1 = -6$."],
    r"Start at $(0, r)$ and stop when $x \ge y$; mirror each point across all 8 octants."),
]

replace(P, "8.4", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Saying DDA is faster than Bresenham.** Bresenham uses pure integer adds/shifts and beats DDA in both speed and accuracy.",
  r"**Confusing Shadow Mask (3 guns, millions of colors) with Beam Penetration (1 gun, 4 colors).**",
  r"**Forgetting to divide by 8** when converting frame buffer bits to bytes.",
 ],
 bigPicture=r"Computer graphics begins at the pixel grid: turning continuous lines, circles, and polygons into crisp discrete pixels in a frame buffer using fast integer scan-conversion algorithms.",
 keyPoints=[
  r"Frame buffer bytes $= (W \times H \times \text{bpp})/8$; Shadow Mask = 3 RGB guns; Beam Penetration = 1 gun, 4 colors.",
  r"Bresenham ($0<m<1$): pure integer, $p_0 = 2\Delta y - \Delta x$ (faster/more accurate than floating-point DDA).",
  r"Midpoint circle: $p_0 = 1 - r$; 8-way symmetry saves $87.5\%$ of pixel computations.",
 ])

# ============================ 8.5 Two-dimensional transformation ============================
S = [
 sec("Homogeneous coordinates and 2D geometric transformations", [
  r"In plain 2D Cartesian coordinates, Scaling and Rotation are $2\times 2$ matrix multiplications, but **Translation** ($x' = x + t_x$) is vector *addition* — preventing us from combining all transforms into one matrix! **Homogeneous coordinates** solve this elegantly by adding a third component $[x,\; y,\; 1]^T$ so every affine transform becomes a **$3\times 3$ matrix multiplication**:",
  r"$$T(t_x, t_y) = \begin{bmatrix}1&0&t_x\\0&1&t_y\\0&0&1\end{bmatrix},\quad S(s_x, s_y) = \begin{bmatrix}s_x&0&0\\0&s_y&0\\0&0&1\end{bmatrix},\quad R(\theta) = \begin{bmatrix}\cos\theta&-\sin\theta&0\\\sin\theta&\cos\theta&0\\0&0&1\end{bmatrix} \tag{8.8}$$",
  r"**Composite transformations** multiply matrices right-to-left for column vectors (the **rightmost matrix applies first**; order matters because matrix multiplication is **non-commutative**!). To rotate by $\theta$ about an arbitrary **pivot point $(x_p, y_p)$**: translate pivot to origin, rotate, translate back: $P' = T(x_p, y_p)\,R(\theta)\,T(-x_p, -y_p)\,P$. **Reflection** flips signs (x-axis: $y'=-y$; y-axis: $x'=-x$; line $y=x$: swap $x,y$); **Shear** skews shapes ($x' = x + sh_x y$ for X-shear; $y' = y + sh_y x$ for Y-shear).",
 ]),

 sec("Viewing pipeline: Window-to-Viewport mapping", [
  r"A **Window** selects *what* rectangular region of world coordinates to view; a **Viewport** selects *where* on the physical display screen to draw it. Mapping a world point $(x_w, y_w)$ in $[x_{w\min}, x_{w\max}]$ to viewport $[x_{v\min}, x_{v\max}]$ is a simple translate-scale-translate preserving relative proportions: $x_v = x_{v\min} + (x_w - x_{w\min})\frac{x_{v\max}-x_{v\min}}{x_{w\max}-x_{w\min}}$ (and identically for $y$).",
 ]),

 sec("Line and polygon clipping: Cohen–Sutherland, Liang–Barsky and Sutherland–Hodgman", [
  r"**Clipping** discards geometry outside the viewing window before rasterization. **Cohen–Sutherland** assigns every line endpoint a **4-bit TBRL outcode** (`Top, Bottom, Right, Left`; `0000` = inside window). Bitwise logic gives instant decisions:",
  r"$$\text{Trivial Accept: } (C_1 \lor C_2) = 0, \qquad \text{Trivial Reject: } (C_1 \land C_2) \ne 0 \tag{8.9}$$",
  r"If neither holds, clip against one violated edge and repeat. **Liang–Barsky** represents the line parametrically ($x = x_1 + u\Delta x$, $0 \le u \le 1$) and finds the visible parameter interval $[u_1, u_2]$ in **one single pass** — faster than Cohen–Sutherland's iterative clipping. For filled polygons, **Sutherland–Hodgman** clips polygon edges sequentially against all four window boundaries (Left, Right, Bottom, Top).",
 ], diagram="cohen_suth"),
]

EX = [
 ex("2D CCW rotation of a point",
    r"Rotate point $P(4, 2)$ counter-clockwise by $\theta = 90^\circ$ about the origin.",
    [r"Using $x' = x\cos\theta - y\sin\theta$, $y' = x\sin\theta + y\cos\theta$ with $\cos 90^\circ = 0, \sin 90^\circ = 1$:",
     r"$x' = 4(0) - 2(1) = -2$, $y' = 4(1) + 2(0) = 4 \implies P' = (-2, 4)$."],
    r"Quick check: $90^\circ$ CCW always maps $(x, y) \to (-y, x)$."),
 ex("Rotation about an arbitrary pivot",
    r"Rotate $P(5, 2)$ by $90^\circ$ CCW about pivot $(2, 2)$.",
    [r"Step 1 — Translate by $(-2, -2)$: $P_1 = (3, 0)$.",
     r"Step 2 — Rotate $90^\circ$ CCW: $P_2 = (0, 3)$.",
     r"Step 3 — Translate back by $(+2, +2)$: $P' = (2, 5)$."],
    r"Pivot transform = $T(x_p, y_p)\,R(\theta)\,T(-x_p, -y_p)$."),
 ex("Cohen–Sutherland outcode test",
    r"A line has endpoint outcodes $C_1 = \texttt{1001}$ and $C_2 = \texttt{1010}$. Is it trivially accepted, trivially rejected, or clipped?",
    [r"$C_1 \lor C_2 = \texttt{1011} \ne 0$ → not trivially accepted.",
     r"$C_1 \land C_2 = \texttt{1000} \ne 0$ (both endpoints lie strictly above the Top edge!) → **Trivially Rejected**."],
    "A non-zero bitwise AND means both endpoints share a forbidden outside half-plane."),
]

replace(P, "8.5", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Reversing matrix multiplication order for column vectors.** In $M_2 M_1 P$, $M_1$ executes **first**, then $M_2$.",
  r"**Confusing Window (world selection) and Viewport (screen placement).**",
  r"**Mixing up `|` (OR = accept if 0) and `&` (AND = reject if ≠ 0) in Cohen–Sutherland.**",
 ],
 bigPicture=r"Homogeneous $3\times 3$ matrices unify every 2D geometric transform into clean linear algebra, window-to-viewport maps world scenes onto any screen resolution, and clipping algorithms strip away unseen geometry before a single pixel is drawn.",
 keyPoints=[
  r"Homogeneous 2D uses $3\times 3$ matrices; column-vector composition applies rightmost matrix first.",
  r"CCW rotation: $x' = x\cos\theta - y\sin\theta$, $y' = x\sin\theta + y\cos\theta$; pivot = $T(p)R(\theta)T(-p)$.",
  r"Cohen–Sutherland (TBRL): Accept if $C_1|C_2 = 0$; Reject if $C_1\&C_2 \ne 0$; Liang–Barsky clips parametrically in one pass.",
 ])

# ============================ 8.6 Three-dimensional transformation ============================
S = [
 sec("3D homogeneous transformations ($4\times 4$ matrices)", [
  r"Moving to 3D adds the $z$-axis and elevates homogeneous points to $[x,\; y,\; z,\; 1]^T$ acted on by **$4\times 4$ matrices**. Translation places $(t_x, t_y, t_z)$ in the 4th column; Scaling places $(s_x, s_y, s_z)$ on the diagonal. **3D Rotation** requires specifying an axis ($R_z$ rotates $x, y$ keeping $z$ fixed; $R_x$ rotates $y, z$ keeping $x$ fixed; $R_y$ rotates $z, x$ keeping $y$ fixed — watch the cyclic right-hand rule!). **3D Reflections** across coordinate planes flip one diagonal sign: **$XY$ plane** $(1, 1, -1, 1)$, **$YZ$ plane** $(-1, 1, 1, 1)$, **$ZX$ plane** $(1, -1, 1, 1)$.",
 ]),

 sec("3D projections: Parallel (Orthographic & Oblique) vs Perspective", [
  r"Flattening a 3D world onto a 2D monitor requires **projection**:",
  r"**Parallel projection** places the Center of Projection (COP) at infinity so projectors are parallel — **preserving parallel lines and true relative proportions** (ideal for engineering CAD). Subtypes: **Orthographic** (projectors perpendicular to view plane: front/top/side elevations, plus **Isometric** axonometric where all three axes foreshorten equally) and **Oblique** (projectors strike at an angle: **Cavalier** keeps full $1:1$ depth at $45^\circ$, while **Cabinet** halves depth to $1:2$ for a more natural look).",
  r"**Perspective projection** places COP at a finite distance $d$ from the projection plane ($z = d$): parallel lines converge to **vanishing points** (1-, 2-, or 3-point perspective) and distant objects shrink (**foreshortening**), matching human vision:",
  r"$$x_p = x\frac{d}{z}, \qquad y_p = y\frac{d}{z} \tag{8.10}$$",
 ], diagram="proj_3d", table=tab("Parallel vs Perspective Projection", ["Feature", "Parallel Projection", "Perspective Projection"], [
   ["Center of Projection (COP)", r"At infinity ($\infty$)", "Finite distance $d$"],
   ["Parallel lines", "Remain parallel", "Converge at vanishing points"],
   ["Foreshortening (size vs $z$)", "None (true scale)", r"Yes ($\propto 1/z$, realistic)"],
   ["Primary use", "CAD / engineering blueprints", "3D games, cinema, photorealism"],
 ])),

 sec("Visible surface detection (Hidden Surface Removal) and shading", [
  r"Opaque objects near the camera must occlude objects behind them. **Object-space** methods compare geometry directly — **Back-Face Culling** instantly discards any polygon whose outward normal $\mathbf{N}$ points away from the viewer ($\mathbf{N}\cdot\mathbf{V} < 0$), eliminating $\approx 50\%$ of closed-mesh triangles. **Image-space** methods resolve visibility per pixel: the **Z-Buffer (Depth Buffer)** stores a depth array $z_{\text{buf}}[x][y]$ initialized to $\infty$ and updates a pixel whenever $z_{\text{new}} < z_{\text{buf}}[x][y]$ — $O(n)$ in polygons, requires **no polygon sorting**, and handles intersecting surfaces effortlessly (standard in every GPU). **Painter's Algorithm** sorts polygons back-to-front but fails on cyclic overlaps.",
  r"For realistic lighting, the **Phong illumination model** sums Ambient + Diffuse (Lambertian $\mathbf{N}\cdot\mathbf{L}$) + Specular ($(\mathbf{R}\cdot\mathbf{V})^n$) terms. Polygon shading progresses from **Flat** (1 color/face) → **Gouraud** (interpolates vertex colors, fast, misses mid-face specular highlights) → **Phong shading** (interpolates vertex *normals* per pixel, crisp highlights).",
 ]),
]

EX = [
 ex("Perspective projection coordinates",
    r"A camera sits at the origin looking down $+z$ with projection plane at $z = d = 10$. Find the projected 2D coordinates of points $A(6, 4, 20)$ and $B(6, 4, 40)$.",
    [r"For $A(6, 4, 20)$: $x_p = 6\cdot\frac{10}{20} = 3$, $y_p = 4\cdot\frac{10}{20} = 2 \implies (3, 2)$.",
     r"For $B(6, 4, 40)$: $x_p = 6\cdot\frac{10}{40} = 1.5$, $y_p = 4\cdot\frac{10}{40} = 1 \implies (1.5, 1)$."],
    "Doubling depth $z$ halves the projected size — exact perspective foreshortening."),
 ex("Z-Buffer pixel update decision",
    r"At pixel $(100, 120)$, $z_{\text{buf}} = 12.5$ (blue). A green triangle renders at $z = 18.0$, then a red triangle renders at $z = 7.2$. What is the final pixel color and depth?",
    [r"Green ($18.0 > 12.5$): farther than stored surface → discarded.",
     r"Red ($7.2 < 12.5$): closer to viewer → overwrite pixel with **red** and update $z_{\text{buf}}[100][120] = 7.2$."],
    "Z-buffer always keeps the *smallest* depth $z$ (closest to camera) regardless of polygon draw order."),
 ex("Cavalier vs Cabinet oblique depth",
    r"A $10\text{ cm}$ edge perpendicular to the projection plane is drawn in Cavalier vs Cabinet projection. What are its projected lengths?",
    [r"Cavalier ($1:1$ depth scale): **$10\text{ cm}$**.",
     r"Cabinet ($1:2$ depth scale): **$5\text{ cm}$** (avoids the elongated look of Cavalier)."],
    "Cavalier = full depth ($1$); Cabinet = half depth ($0.5$)."),
]

replace(P, "8.6", sections=S, workedExamples=EX,
 commonMistakes=[
  r"**Mixing up Cavalier ($1:1$) and Cabinet ($1:2$) oblique depth ratios.**",
  r"**Confusing Gouraud shading (interpolates vertex *colors*) with Phong shading (interpolates vertex *normals*).**",
  r"**Claiming Z-Buffer needs pre-sorted polygons.** Z-Buffer renders polygons in *any* order (for opaque surfaces).",
 ],
 bigPicture=r"3D graphics extends linear algebra to $4\times 4$ matrices, projects 3D worlds onto 2D screens via parallel or perspective geometry, resolves occlusion in hardware with the Z-buffer, and breathes realism into surfaces with Phong lighting.",
 keyPoints=[
  r"3D homogeneous uses $4\times 4$ matrices on $[x,y,z,1]^T$; reflections flip the orthogonal axis sign.",
  r"Parallel projection preserves parallelism (Cavalier $1:1$, Cabinet $1:2$); Perspective ($x_p = xd/z$) has vanishing points.",
  r"Z-Buffer (image-space, $z_{\text{new}} < z_{\text{buf}}$, no sorting); Back-Face Culling (object-space, $\mathbf{N}\cdot\mathbf{V} < 0$).",
  r"Shading: Flat (per face) < Gouraud (interpolates colors) < Phong (interpolates normals).",
 ])

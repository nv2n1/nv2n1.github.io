---
title: "r.smooth.edgepreserve(1)"
name: "r-smooth-edgepreserve"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-smooth-edgepreserve/"
description: "r.smooth.edgepreserve – Smoothing with anisotropic diffusion"
---

<p><i></i><b>r.smooth.edgepreserve</b> - Smoothing with anisotropic diffusion</p> <h2>KEYWORDS</h2>
<p>raster, smoothing, edge detection, parallel, denoise</p> <h2>SYNOPSIS</h2>
<p>r.smooth.edgepreserve r.smooth.edgepreserve --help r.smooth.edgepreserve [-p] input=name output=name threshold=float lambda=float steps=integer function=string [memory=memory in MB] [nprocs=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-p</b></dt> 
<dd>Preserve details with Tukey</dd> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input raster map</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>threshold</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Gradient magnitude threshold (in map units) <br/> Options: <i>0.000000001-</i> <br/> Default: <i>5</i></dd> 
<dt><b>lambda</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Rate of diffusion <br/> Options: <i>0-1</i> <br/> Default: <i>0.1</i></dd> 
<dt><b>steps</b>=<i>integer</i> <b>[required]</b></dt> 
<dd>Number of diffusion steps <br/> Options: <i>1-</i> <br/> Default: <i>10</i></dd> 
<dt><b>function</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Diffusivity function <br/> Options: <i>exponential, quadratic, tukey</i> <br/> Default: <i>tukey</i></dd> 
<dt><b>memory</b>=<i>memory in MB</i></dt> 
<dd>Maximum memory to be used (in MB) <br/> Cache size for raster rows <br/> Default: <i>300</i></dd> 
<dt><b>nprocs</b>=<i>integer</i></dt> 
<dd>Number of threads for parallel computing <br/> 0: use OpenMP default; &gt;0: use nprocs; &lt;0: use MAX-nprocs <br/> Default: <i>0</i></dd>
</dl><h2>DESCRIPTION</h2>
<p>This module performs adaptive, edge-preserving raster smoothing using anisotropic diffusion. The result is a denoised raster that retains important features, especially edges. Unlike traditional smoothing methods (such as a uniform average filter, like the one available in <i>r.neighbors</i>), this module smooths only areas with similar values and works to preserve sharp transitions between different regions. An example is provided in the picture below: &quot;A&quot; is the original and &quot;B&quot; is the smoothed version.</p>
<p>The module supports three types of diffusivity (conductance) functions:</p> <ul> <li>Exponential</li> <li>Quadratic <i>(both as proposed by Perona &amp; Malik, 1990)</i></li> <li>Tukey’s biweight <i>(as proposed by Black et al., 1998)</i></li>
</ul> <p>The Tukey’s biweight function is more aggressive than the others and tends to produce large, smoothly blended areas. This makes it particularly useful for raster segmentation. If you prefer a gentler effect that preserves smaller features, you can use the <i>-p</i> flag, which switches to a softer variant of the Tukey function — ideal for applications like visualization.</p> <h3>PARAMETERS</h3> <ul> <li><i>threshold</i> Defines how small a difference in raster values should be treated as noise. The unit depends on the raster (e.g., digital numbers, meters, etc.), and should be adjusted individually for each map.</li> <li><i>lambda</i> Controls the smoothing rate.</li>
</ul> <ul> <li>For <i>exponential</i> and <i>quadratic</i> functions, the value is automatically clamped between <i>0</i> and <i>0.25</i> for numeric stability.</li> <li>For <i>Tukey</i>, the full range is used.</li>
</ul> <dl> 
<dt>•</dt> 
<dd><i>steps</i> Specifies the number of smoothing iterations. Higher values result in stronger smoothing. Note that:</dd>
</dl> <ul> <li>Excessive iterations can cause loss of fine detail.</li> <li>Detail preservation improves in this order: <i>quadratic</i> → <i>exponential</i> → <i>Tukey</i> → <i>Tukey</i> with <i>-p</i> flag.</li>
</ul> <h2>NOTES</h2>
<p>Internally calculations are performed in double precision and only at the end converted to the same type as the input map.</p>
<p>The module will try to keep all temporary data in RAM. Thus it is important to set the <i>memory</i> parameter as high as possible. If the map does not fit into RAM, a temporary file will be used instead.</p>
<p>The original Perona &amp; Malik paper uses von Neumann (4-connected) neighbourhood for value calculation, but this module uses Moore (8-connected) neighbourhood. Computed gradients of neighbouring cells are adjusted to equalise distances for diagonals and non-square cells.</p> <h2>EXAMPLES</h2>
<pre># Set computational region to orthophoto map
g.region raster=ortho_2001_t792_1m -p
# Smooth with average in a 3x3 window. Note how all edges have became blurry
# but at the same time streets and roofs are still noisy
r.neighbors input=ortho_2001_t792_1m output=ortho_smoothed_avg \
 size=3 method=average
# Smooth with median in a 3x3 window. Although better than average smoothing,
# thin lines still are lost and noise on streets and roofs is still present.
r.neighbors input=ortho_2001_t792_1m output=ortho_smoothed_med \
 size=3 method=median
# Smooth with quadratic diffusivity function. Note better preservation of
# small details and reduction of noise on streets and roofs.
r.smooth.edgepreserve function=quadratic input=ortho_2001_t792_1m \
 output=ortho_smoothed_qa threshold=15 lambda=0.4 steps=20
# Smooth with exponential diffusivity function. Even better edge delineation
# but at the same time increase of noise in really noisy areas.
r.smooth.edgepreserve function=exponential input=ortho_2001_t792_1m \
 output=ortho_smoothed_ex threshold=15 lambda=0.4 steps=20
# Smooth with aggressive Tukey’s diffusivity function. Better preservation of
# minor details e.g. as road markings but little smoothing in areas with
# fine, well expressed texture.
r.smooth.edgepreserve function=tukey input=ortho_2001_t792_1m \
 output=ortho_smoothed_ta threshold=15 lambda=0.4 steps=20
# Smooth with preserving Tukey’s diffusivity function. Only low noise areas
# have been smoothed.
r.smooth.edgepreserve function=tukey input=ortho_2001_t792_1m \
 output=ortho_smoothed_tp threshold=15 lambda=0.4 steps=20 -p
</pre> <h2>SEE ALSO</h2>
<p>Smooth with statistics: <i>r.neighbours</i> <br/> The Mumford-Shah variational model for image segmentation (an add-on): <i>r.smooth.seg</i></p> <h2>REFERENCES</h2> <ul> <li>Perona P. and Malik J. 1990. Scale-space and edge detection using anisotropic diffusion. <i>IEEE transactions on pattern analysis and machine intelligence</i>, 12(7).</li> <li>Black M.J., Sapiro G., Marimont D.H. and Heeger D. 1998. Robust anisotropic diffusion. <i>IEEE transactions on image processing</i>, 7(3).</li>
</ul> <h2>AUTHORS</h2>
<p>Maris Nartiss, University of Latvia.</p> <h2>SOURCE CODE</h2>
<p>Available at: r.smooth.edgepreserve source code (history)</p>
<p>Latest change: Saturday Oct 25 22:50:58 2025 in commit: ee87f21833475fd40805f58d1702f7d64478a27b</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

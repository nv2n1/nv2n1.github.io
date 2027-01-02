---
title: "teem-puller(1)"
name: "teem-puller"
section: "1"
letter: "t"
url: "/docs/linux/man/1-teem-puller/"
description: "/usr/bin/teem-puller – Command-line interface to the \"pull\" library."
---

<p>/usr/bin/teem-puller – Command-line interface to the &quot;pull&quot; library.</p> <h2>SYNOPSIS</h2>
<pre><code>teem-puller [@file ...] [-int &lt;int&gt;] [-enr &lt;spec&gt;] \fR</code></pre><h2>DESCRIPTION</h2>
<p>/usr/bin/teem-puller: Command-line interface to the &quot;pull&quot; library. Published research using this tool or the &quot;pull&quot; library should cite the paper:</p>
<dl> 
 
<dd>Gordon L. Kindlmann, Ra{\'u}l San Jos{\'e} Est{\'e}par, Stephen M. Smith, Carl-Fredrik Westin. Sampling and Visualizing Creases with Scale-Space Particles. IEEE Trans. on Visualization and Computer Graphics, 15(6):1415-1424 (2009).</dd> 
 
<dd>[-ens &lt;spec&gt;] [-enw &lt;spec&gt;] [-efs &lt;bool&gt;] [-nave &lt;bool&gt;] [-cbst &lt;bool&gt;] \ [-noadd] [-usa &lt;bool&gt;] [-pcet &lt;bool&gt;] [-nobin] [-lti &lt;bool&gt;] \ [-por &lt;bool&gt;] [-npcwza &lt;bool&gt;] [-ubfgl &lt;bool&gt;] [-ratb &lt;bool&gt;] \ [-svec &lt;vec&gt;] [-gssr &lt;rad&gt;] [-v &lt;verbosity&gt;] <b>-vol</b> &lt;vol0 vol1 ...&gt; \ <b>-info</b> &lt;info0 info1 ...&gt; [-k00 &lt;kern00&gt;] [-k11 &lt;kern11&gt;] [-k22 &lt;kern22&gt;] \ [-sscp &lt;path&gt;] [-kssb &lt;kernel&gt;] [-kssr &lt;kernel&gt;] [-nss &lt;# scl smpls&gt;] \ [-np &lt;# points&gt;] [-halton] [-ppv &lt;# pnts/vox&gt;] [-ppvzr &lt;z range&gt;] \ [-jit &lt;jitter&gt;] [-pi &lt;npos&gt;] [-step &lt;step&gt;] [-csm &lt;step&gt;] [-snap &lt;# \ iters&gt;] [-maxi &lt;# iters&gt;] [-stim &lt;# iters&gt;] [-maxci &lt;# iters&gt;] \ [-irad &lt;scale&gt;] [-srad &lt;scale&gt;] [-bws &lt;bin width&gt;] [-alpha &lt;alpha&gt;] \ [-beta &lt;beta&gt;] [-gamma &lt;gamma&gt;] [-theta &lt;theta&gt;] [-wall &lt;k&gt;] [-eip &lt;k&gt;] \ [-ess &lt;scl&gt;] [-oss &lt;scl&gt;] [-edmin &lt;frac&gt;] [-edpcmin &lt;frac&gt;] \ [-fnnm &lt;frac&gt;] [-pcp &lt;period&gt;] [-iad &lt;# iters&gt;] [-icb &lt;# iters&gt;] \ [-ac3c &lt;ac3c&gt;] [-sit &lt;sit&gt;] [-rng &lt;seed&gt;] [-pbm &lt;mod&gt;] [-eiphl &lt;hl&gt;] \ [-nt &lt;# threads&gt;] [-nprob &lt;prob&gt;] [-pprob &lt;prob&gt;] [-addlog &lt;fname&gt;] \ [-o &lt;nout&gt;] [-eob &lt;base&gt;]</dd> 
 
<dd>@file ... = response file(s) containing command-line arguments</dd> 
 
<dd><b>-int</b> &lt;int&gt; = inter-particle energy type (interaction type);</dd> 
 
<dd>default: &quot;justr&quot;</dd> 
 
<dd><b>-enr</b> &lt;spec&gt; = inter-particle energy, radial component (energy</dd> 
 
<dd>specification); default: &quot;cotan&quot;</dd> 
 
<dd><b>-ens</b> &lt;spec&gt; = inter-particle energy, scale component (energy</dd> 
 
<dd>specification); default: &quot;zero&quot;</dd> 
 
<dd><b>-enw</b> &lt;spec&gt; = windowing to create locality with additive</dd> 
 
<dd>scale-space interaction (&quot;-int add&quot;) (energy specification); default: &quot;butter:16,0.8&quot;</dd> 
 
<dd><b>-efs</b> &lt;bool&gt; = whether or not strength contributes to</dd> 
 
<dd>particle-image energy (bool); default: &quot;false&quot;</dd> 
 
<dd><b>-nave</b> &lt;bool&gt; = whether or not to nix points at edge of volume,</dd> 
 
<dd>where gage had to invent values for kernel support (bool); default: &quot;false&quot;</dd> 
 
<dd><b>-cbst</b> &lt;bool&gt; = during initialization, try constraint satisfaction</dd> 
 
<dd>before testing seedThresh (bool); default: &quot;false&quot;</dd> 
 
<dd><b>-noadd</b> = turn off adding during population control</dd> 
 
<dd><b>-usa</b> &lt;bool&gt; = allow volumes to have different shapes (false is</dd> 
 
<dd>safe as different volume sizes are often accidental) (bool); default: &quot;false&quot;</dd> 
 
<dd><b>-pcet</b> &lt;bool&gt; = use neighbor-counting &quot;enough&quot; heuristic to bail out</dd> 
 
<dd>of pop cntl (bool); default: &quot;true&quot;</dd> 
 
<dd><b>-nobin</b> = turn off spatial binning (which prevents</dd> 
 
<dd>multi-threading from being useful), for debugging or speed-up measurement</dd> 
 
<dd><b>-lti</b> &lt;bool&gt; = impose liveThresh on initialization (bool);</dd> 
 
<dd>default: &quot;true&quot;</dd> 
 
<dd><b>-por</b> &lt;bool&gt; = permute points during rebinning (bool);</dd> 
 
<dd>default: &quot;true&quot;</dd>
</dl>
<p><b>-npcwza</b> &lt;bool&gt; = no pop cntl with zero alpha (bool); default: &quot;false&quot;</p>
<p><b>-ubfgl</b> &lt;bool&gt; = use beta for gamma learning (bool); default: &quot;false&quot;</p>
<dl> 
 
<dd><b>-ratb</b> &lt;bool&gt; = be choosy when adding points to bins to avoid</dd> 
 
<dd>overlap (bool); default: &quot;true&quot;</dd> 
 
<dd><b>-svec</b> &lt;vec&gt; = if non-zero (length), vector to use for displaying</dd> 
 
<dd>scale in 3-space (3 doubles); default: &quot;0 0 0&quot;</dd> 
 
<dd><b>-gssr</b> &lt;rad&gt; = if non-zero (length), scaling of scale to</dd> 
 
<dd>cylindrical tensors (double); default: &quot;0.0&quot;</dd>
</dl>
<p><b>-v</b> &lt;verbosity&gt; = verbosity level (int); default: &quot;1&quot;</p>
<dl> 
<dt><b>-vol</b> &lt;vol0 vol1 ...&gt; = input volumes, in format &lt;filename&gt;:&lt;kind&gt;:&lt;volname&gt;</dt> 
<dd>(1 or more meetPullVols)</dd>
</dl>
<p><b>-info</b> &lt;info0 info1 ...&gt; = info definitions, in format</p>
<dl> 
 
<dd>&lt;info&gt;[-c]:&lt;volname&gt;:&lt;item&gt;[:&lt;zero&gt;:&lt;scale&gt;] (1 or more meetPullInfos)</dd>
</dl>
<dl> 
<dt><b>-k00</b> &lt;kern00&gt; = kernel for gageKernel00 (kernel specification);</dt> 
<dd>default: &quot;cubic:1,0&quot;</dd> 
<dt><b>-k11</b> &lt;kern11&gt; = kernel for gageKernel11 (kernel specification);</dt> 
<dd>default: &quot;cubicd:1,0&quot;</dd> 
<dt><b>-k22</b> &lt;kern22&gt; = kernel for gageKernel22 (kernel specification);</dt> 
<dd>default: &quot;cubicdd:1,0&quot;</dd>
<dd><b>-sscp</b> &lt;path&gt; = path (without trailing /) for where to read/write</dd> 
 
<dd>pre-blurred volumes for scale-space (string); default: &quot;./&quot;</dd></dl>
<dl> 
<dt><b>-kssb</b> &lt;kernel&gt; = blurring kernel, to sample scale space (kernel</dt> 
<dd>specification); default: &quot;ds:1,5&quot;</dd> 
<dt><b>-kssr</b> &lt;kernel&gt; = kernel for reconstructing from scale space samples</dt> 
<dd>(kernel specification); default: &quot;hermite&quot;</dd> 
<dt><b>-nss</b> &lt;# scl smpls&gt; = if using &quot;-ppv&quot;, number of samples along scale axis</dt> 
<dd>for each spatial position (unsigned int); default: &quot;1&quot;</dd> 
<dt><b>-np</b> &lt;# points&gt; = number of points to start in system (unsigned int);</dt> 
<dd>default: &quot;1000&quot;</dd>
<dd><b>-halton</b> = use Halton sequence initialization instead of</dd> 
 
<dd>uniform random</dd></dl>
<dl> 
<dt><b>-ppv</b> &lt;# pnts/vox&gt; = number of points per voxel to start in simulation</dt> 
<dd>(need to have a seed thresh vol, overrides &quot;-np&quot;) (unsigned int); default: &quot;0&quot;</dd> 
<dt><b>-ppvzr</b> &lt;z range&gt; = range of Z slices (1st num &lt; 2nd num) to do ppv in,</dt> 
<dd>or, &quot;1 0&quot; for whole volume (2 unsigned ints); default: &quot;1 0&quot;</dd> 
<dt><b>-jit</b> &lt;jitter&gt; = amount of jittering to do with ppv (double);</dt> 
<dd>default: &quot;0&quot;</dd>
<dd><b>-pi</b> &lt;npos&gt; = 4-by-N array of positions to start at (overrides</dd> 
 
<dd>&quot;-np&quot;) (nrrd); default: &quot;&quot;</dd> 
 
<dd><b>-step</b> &lt;step&gt; = initial step size for gradient descent (double);</dd> 
 
<dd>default: &quot;1&quot;</dd> 
 
<dd><b>-csm</b> &lt;step&gt; = convergence criterion for constraint satisfaction</dd> 
 
<dd>(double); default: &quot;0.0001&quot;</dd></dl>
<dl> 
<dt><b>-snap</b> &lt;# iters&gt; = if non-zero, # iters between saved snapshots</dt> 
<dd>(unsigned int); default: &quot;0&quot;</dd> 
<dt><b>-maxi</b> &lt;# iters&gt; = if non-zero, max # iterations to run whole system</dt> 
<dd>(unsigned int); default: &quot;0&quot;</dd> 
<dt><b>-stim</b> &lt;# iters&gt; = if non-zero, max # iterations to allow a particle to</dt> 
<dd>be stuck before nixing (unsigned int); default: &quot;5&quot;</dd> 
<dt><b>-maxci</b> &lt;# iters&gt; = if non-zero, max # iterations for contraint</dt> 
<dd>enforcement (unsigned int); default: &quot;15&quot;</dd> 
<dt><b>-irad</b> &lt;scale&gt; = particle radius in spatial domain (double);</dt> 
<dd>default: &quot;1&quot;</dd> 
<dt><b>-srad</b> &lt;scale&gt; = particle radius in scale domain (double);</dt> 
<dd>default: &quot;1&quot;</dd> 
<dt><b>-bws</b> &lt;bin width&gt; = spatial bin width as multiple of spatial radius</dt> 
<dd>(double); default: &quot;1.001&quot;</dd> 
<dt><b>-alpha</b> &lt;alpha&gt; = blend between particle-image (alpha=0) and</dt> 
<dd>inter-particle (alpha=1) energies (double); default: &quot;0.5&quot;</dd>
<dd><b>-beta</b> &lt;beta&gt; = when using Phi2 energy, blend between pure space</dd> 
 
<dd>repulsion (beta=0) and scale attraction (beta=1) (double); default: &quot;1.0&quot;</dd></dl>
<dl> 
<dt><b>-gamma</b> &lt;gamma&gt; = scaling factor on energy from strength (double);</dt> 
<dd>default: &quot;1.0&quot;</dd> 
<dt><b>-theta</b> &lt;theta&gt; = slope of increasing livethresh wrt scale (double);</dt> 
<dd>default: &quot;0.0&quot;</dd>
<dd><b>-wall</b> &lt;k&gt; = spring constant on walls (double); default: &quot;0.0&quot;</dd> 
 
<dd><b>-eip</b> &lt;k&gt; = amount by which its okay for *per-particle* energy</dd> 
 
<dd>to increase during gradient descent process (double); default: &quot;0.0&quot;</dd> 
 
<dd><b>-ess</b> &lt;scl&gt; = when energy goes up instead of down, scale step size</dd> 
 
<dd>by this (double); default: &quot;0.5&quot;</dd> 
 
<dd><b>-oss</b> &lt;scl&gt; = opportunistic scaling (hopefully up, &gt;1) of step</dd> 
 
<dd>size on every iteration (double); default: &quot;1.0&quot;</dd></dl>
<dl> 
<dt><b>-edmin</b> &lt;frac&gt; = convergence threshold: stop when fractional</dt> 
<dd>improvement (decrease) in energy dips below this (double); default: &quot;0.0001&quot;</dd> 
<dt><b>-edpcmin</b> &lt;frac&gt; = population control is triggered when energy</dt> 
<dd>improvement goes below this threshold (double); default: &quot;0.01&quot;</dd>
<dd><b>-fnnm</b> &lt;frac&gt; = don't nix if this fraction (or more) of neighbors</dd> 
 
<dd>have been nixed (double); default: &quot;0.25&quot;</dd></dl>
<dl> 
<dt><b>-pcp</b> &lt;period&gt; = # iters to wait between attempts at population</dt> 
<dd>control (unsigned int); default: &quot;20&quot;</dd> 
<dt><b>-iad</b> &lt;# iters&gt; = # iters to run descent on tentative new points</dt> 
<dd>during PC (unsigned int); default: &quot;10&quot;</dd> 
<dt><b>-icb</b> &lt;# iters&gt; = periodicity of calling rendering callback (unsigned</dt> 
<dd>int); default: &quot;1&quot;</dd>
<dd><b>-ac3c</b> &lt;ac3c&gt; = allow codimensions 3 constraints (bool);</dd> 
 
<dd>default: &quot;false&quot;</dd> 
 
<dd><b>-sit</b> &lt;sit&gt; = scale is tau (bool); default: &quot;false&quot;</dd> 
 
<dd><b>-rng</b> &lt;seed&gt; = base seed value for RNGs (unsigned int);</dd> 
 
<dd>default: &quot;42&quot;</dd> 
 
<dd><b>-pbm</b> &lt;mod&gt; = progress bin mod (unsigned int); default: &quot;50&quot;</dd> 
 
<dd><b>-eiphl</b> &lt;hl&gt; = half-life of energyIncreasePermute (&quot;-eip&quot;)</dd> 
 
<dd>(unsigned int); default: &quot;0&quot;</dd></dl>
<dl> 
<dt><b>-nt</b> &lt;# threads&gt; = number of threads hoover should use (int);</dt> 
<dd>default: &quot;1&quot;</dd> 
<dt><b>-nprob</b> &lt;prob&gt; = do full neighbor discovery with this probability</dt> 
<dd>(double); default: &quot;1.0&quot;</dd> 
<dt><b>-pprob</b> &lt;prob&gt; = probe local image values with this probability</dt> 
<dd>(double); default: &quot;1.0&quot;</dd> 
<dt><b>-addlog</b> &lt;fname&gt; = name of file in which to log all particle additions</dt> 
<dd>(string); default: &quot;&quot;</dd>
<dd><b>-o</b> &lt;nout&gt; = output volume (string); default: &quot;-&quot;</dd> 
 
<dd><b>-eob</b> &lt;base&gt; = save extra info (besides position), and use this</dd> 
 
<dd>string as the base of the filenames. Not using this means the extra info is not saved. (string); default: &quot;&quot;</dd></dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>Teem</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>Teem</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info Teem</b></dd>
</dl>
<p>should give you access to the complete manual.</p>

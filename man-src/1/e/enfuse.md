---

title: "enfuse(1)"
name: "enfuse"
section: "1"
letter: "e"
url: "/docs/linux/man/1-enfuse/"
description: "enfuse – poor man's HDR"
---

<p>enfuse – poor man's HDR</p> <h2>SYNOPSIS</h2>
<pre><code>enfuse [options] [--output=IMAGE] INPUT...</code></pre><h2>DESCRIPTION</h2>
<p>Fuse INPUT images into a single IMAGE.</p>
<p>INPUT... are image filenames or response filenames. Response filenames start with an &quot;@&quot; character.</p> <h2>OPTIONS</h2> <h3>Common options:</h3>
<dl> 
<dt><b>-l</b>, <b>--levels</b>=<i>LEVELS</i></dt> 
<dd>limit number of blending LEVELS to use (1 to 29); negative number of LEVELS decreases maximum; &quot;auto&quot; restores the default automatic maximization</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>write output to FILE; default: &quot;a.tif&quot;</dd> 
<dt><b>-v</b>, <b>--verbose</b>[=<i>LEVEL</i>]</dt> 
<dd>verbosely report progress; repeat to increase verbosity or directly set to LEVEL</dd> 
<dt><b>--compression</b>=<i>COMPRESSION</i></dt> 
<dd>set compression of output image to COMPRESSION, where COMPRESSION is: &quot;deflate&quot;, &quot;jpeg&quot;, &quot;lzw&quot;, &quot;none&quot;, &quot;packbits&quot;, for TIFF files and 0 to 100, or &quot;jpeg&quot;, &quot;jpeg-arith&quot; for JPEG files, where &quot;jpeg&quot; and &quot;jpeg-arith&quot; accept a compression level</dd>
</dl> <h3>Advanced options:</h3>
<dl> 
<dt><b>--blend-colorspace</b>=<i>COLORSPACE</i></dt> 
<dd>force COLORSPACE for blending operations; Enfuse uses &quot;CIELUV&quot; for images with ICC-profile and &quot;IDENTITY&quot; for those without and also for all floating-point images; other available blend color spaces are &quot;CIELAB&quot; and &quot;CIECAM&quot;</dd> 
<dt><b>-c</b>, <b>--ciecam</b></dt> 
<dd>use CIECAM02 to blend colors; disable with &quot;--no-ciecam&quot;; note that this option will be withdrawn in favor of &quot;--blend-colorspace&quot;</dd> 
<dt><b>-d</b>, <b>--depth</b>=<i>DEPTH</i></dt> 
<dd>set the number of bits per channel of the output image, where DEPTH is &quot;8&quot;, &quot;16&quot;, &quot;32&quot;, &quot;r32&quot;, or &quot;r64&quot;</dd> 
<dt><b>-f</b> WIDTHxHEIGHT[+xXOFFSET+yYOFFSET]</dt> 
<dd>manually set the size and position of the output image; useful for cropped and shifted input TIFF images, such as those produced by Nona</dd> 
<dt><b>-g</b></dt> 
<dd>associated-alpha hack for Gimp (before version 2) and Cinepaint</dd> 
<dt><b>-w</b>, <b>--wrap</b>[=<i>MODE</i>]</dt> 
<dd>wrap around image boundary, where MODE is &quot;none&quot;, &quot;horizontal&quot;, &quot;vertical&quot;, or &quot;both&quot;; default: none; without argument the option selects horizontal wrapping</dd>
</dl> <h3>Fusion options:</h3>
<dl> 
<dt><b>--exposure-weight</b>=<i>WEIGHT</i></dt> 
<dd>weight given to well-exposed pixels (0 &lt;= WEIGHT &lt;= 1); default: 1</dd> 
<dt><b>--saturation-weight</b>=<i>WEIGHT</i></dt> 
<dd>weight given to highly-saturated pixels (0 &lt;= WEIGHT &lt;= 1); default: 0.2</dd> 
<dt><b>--contrast-weight</b>=<i>WEIGHT</i></dt> 
<dd>weight given to pixels in high-contrast neighborhoods (0 &lt;= WEIGHT &lt;= 1); default: 0</dd> 
<dt><b>--entropy-weight</b>=<i>WEIGHT</i></dt> 
<dd>weight given to pixels in high entropy neighborhoods (0 &lt;= WEIGHT &lt;= 1); default: 0</dd> 
<dt><b>--exposure-optimum</b>=<i>OPTIMUM</i></dt> 
<dd>optimum exposure value, usually the maximum of the weighting function (0 &lt;= OPTIMUM &lt;= 1); default: 0.5</dd> 
<dt><b>--exposure-width</b>=<i>WIDTH</i></dt> 
<dd>characteristic width of the weighting function (WIDTH &gt; 0); default: 0.2</dd> 
<dt><b>--soft-mask</b></dt> 
<dd>average over all masks; this is the default</dd> 
<dt><b>--hard-mask</b></dt> 
<dd>force hard blend masks and no averaging on finest scale; this is especially useful for focus stacks with thin and high contrast features, but leads to increased noise</dd>
</dl> <h3>Expert options:</h3>
<dl> 
<dt><b>--save-masks[</b>=<i>SOFT-TEMPLATE[</i>:HARD-TEMPLATE]]</dt> 
<dd>save weight masks in SOFT-TEMPLATE and HARD-TEMPLATE; conversion chars: &quot;%i&quot;: mask index, &quot;%n&quot;: mask number, &quot;%p&quot;: full path, &quot;%d&quot;: dirname, &quot;%b&quot;: basename, &quot;%f&quot;: filename, &quot;%e&quot;: extension; lowercase characters refer to input images uppercase to the output image default: &quot;softmask-%n.tif&quot;:&quot;hardmask-%n.tif&quot;</dd> 
<dt><b>--load-masks[</b>=<i>SOFT-TEMPLATE[</i>:HARD-TEMPLATE]]</dt> 
<dd>skip calculation of weight maps and use the ones in the files matching the templates instead. These can be either hard or soft masks. For template syntax see &quot;--save-masks&quot;; default: &quot;softmask-%n.tif&quot;:&quot;hardmask-%n.tif&quot;</dd> 
<dt><b>--fallback-profile</b>=<i>PROFILE-FILE</i></dt> 
<dd>use the ICC profile from PROFILE-FILE instead of sRGB</dd> 
<dt><b>--layer-selector</b>=<i>ALGORITHM</i></dt> 
<dd>set the layer selector ALGORITHM; default: &quot;all-layers&quot;; available algorithms are: &quot;all-layers&quot;: select all layers in any image; &quot;first-layer&quot;: select only first layer in each (multi-)layer image; &quot;last-layer&quot;: select only last layer in each (multi-)layer image; &quot;largest-layer&quot;: select largest layer in each (multi-)layer image; &quot;no-layer&quot;: do not select any layer from any image;</dd> 
<dt><b>--parameter</b>=<i>KEY1[=VALUE1][</i>:KEY2[=VALUE2][:...]]</dt> 
<dd>set one or more KEY-VALUE pairs</dd>
</dl> <h3>Expert fusion options:</h3>
<dl> 
<dt><b>--exposure-weight-function</b>=<i>WEIGHT-FUNCTION</i></dt> 
<dd>(1st form) select one of the built-in exposure WEIGHT-FUNCTIONs: &quot;gaussian&quot;, &quot;lorentzian&quot;, &quot;half-sine&quot;, &quot;full-sine&quot;, or &quot;bi-square&quot;; default: &quot;gaussian&quot;</dd> 
<dt><b>--exposure-weight-function</b>=<i>SHARED-OBJECT</i>:SYMBOL[:ARGUMENT[:...]]</dt> 
<dd>(2nd form) load user-defined exposure weight function SYMBOL from SHARED-OBJECT and optionally pass ARGUMENTs</dd> 
<dt><b>--exposure-cutoff</b>=<i>LOWERCUTOFF[</i>:UPPERCUTOFF[:LOWERPROJECTOR[:UPPERPROJECTOR]]]</dt> 
<dd>LOWERCUTOFF and UPPERCUTOFF are the values below or above of which pixels are weighted with zero weight in exposure weighting; append &quot;%&quot; signs for relative values; default: 0%:100%:anti-value:value</dd> 
<dt><b>--contrast-window-size</b>=<i>SIZE</i></dt> 
<dd>set window SIZE for local-contrast analysis (SIZE &gt;= 3); default: 5</dd> 
<dt><b>--contrast-edge-scale</b>=<i>EDGESCALE[</i>:LCESCALE[:LCEFACTOR]]</dt> 
<dd>set scale on which to look for edges; positive LCESCALE switches on local contrast enhancement by LCEFACTOR (EDGESCALE, LCESCALE, LCEFACTOR &gt;= 0); append &quot;%&quot; to LCESCALE for values relative to EDGESCALE; append &quot;%&quot; to LCEFACTOR for relative value; default: 0:0:0</dd> 
<dt><b>--contrast-min-curvature</b>=<i>CURVATURE</i></dt> 
<dd>minimum CURVATURE for an edge to qualify; append &quot;%&quot; for relative values; default: 0</dd> 
<dt><b>--gray-projector</b>=<i>PROJECTOR</i></dt> 
<dd>apply gray-scale PROJECTOR in exposure or contrast weighing, where PROJECTOR is one of &quot;anti-value&quot;, &quot;average&quot;, &quot;l-star&quot;, &quot;lightness&quot;, &quot;luminance&quot;, &quot;pl-star&quot;, &quot;value&quot;, or &quot;channel-mixer:RED-WEIGHT:GREEN-WEIGHT:BLUE-WEIGHT&quot;; default: &quot;average&quot;</dd> 
<dt><b>--entropy-window-size</b>=<i>SIZE</i></dt> 
<dd>set window SIZE for local entropy analysis (SIZE &gt;= 3); default: 3</dd> 
<dt><b>--entropy-cutoff</b>=<i>LOWERCUTOFF[</i>:UPPERCUTOFF]</dt> 
<dd>LOWERCUTOFF is the value below of which pixels are treated as black and UPPERCUTOFF is the value above of which pixels are treated as white in the entropy weighting; append &quot;%&quot; signs for relative values; default: 0%:100%</dd>
</dl> <h3>Information options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print this help message and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>--show-globbing-algorithms</b></dt> 
<dd>show all globbing algorithms</dd> 
<dt><b>--show-image-formats</b></dt> 
<dd>show all recognized image formats and their filename extensions</dd> 
<dt><b>--show-signature</b></dt> 
<dd>show who compiled the binary when and on which machine</dd> 
<dt><b>--show-software-components</b></dt> 
<dd>show the software components with which Enfuse was compiled</dd>
</dl>
<p>Enfuse accepts arguments to any option in uppercase as well as in lowercase letters.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>OMP_NUM_THREADS</dt> 
<dd>The OMP_NUM_THREADS environment variable sets the number of threads to use in OpenMP parallel regions. If unset Enfuse uses as many threads as there are CPUs.</dd> 
<dt>OMP_DYNAMIC</dt> 
<dd>The OMP_DYNAMIC environment variable controls dynamic adjustment of the number of threads to use in executing OpenMP parallel regions.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Andrew Mihal, Christoph Spiel and others.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at &lt;https://bugs.launchpad.net/enblend&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2004-2009 Andrew Mihal. <br/> Copyright © 2009-2016 Christoph Spiel.</p>
<p>License GPLv2+: GNU GPL version 2 or later &lt;http://www.gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>

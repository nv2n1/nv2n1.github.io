---

title: "enblend(1)"
name: "enblend"
section: "1"
letter: "e"
url: "/docs/linux/man/1-enblend/"
description: "enblend – combine images using a multiresolution spline"
---

<p>enblend – combine images using a multiresolution spline</p> <h2>SYNOPSIS</h2>
<pre><code>enblend [options] [--output=IMAGE] INPUT...</code></pre><h2>DESCRIPTION</h2>
<p>Blend INPUT images into a single IMAGE.</p>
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
<dd>force COLORSPACE for blending operations; Enblend uses &quot;CIELUV&quot; for images with ICC-profile and &quot;IDENTITY&quot; for those without and also for all floating-point images; other available blend color spaces are &quot;CIELAB&quot; and &quot;CIECAM&quot;</dd> 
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
</dl> <h3>Mask generation options:</h3>
<dl> 
<dt><b>--coarse-mask</b>[=<i>FACTOR</i>] shrink overlap regions by FACTOR to speedup mask</dt> 
<dd>generation; this is the default; if omitted FACTOR defaults to 8</dd> 
<dt><b>--fine-mask</b></dt> 
<dd>generate mask at full image resolution; use e.g. if overlap regions are very narrow</dd> 
<dt><b>--optimize</b></dt> 
<dd>turn on mask optimization; this is the default; disable with &quot;--no-optimize&quot;</dd> 
<dt><b>--save-masks</b>[=<i>TEMPLATE</i>]</dt> 
<dd>save generated masks in TEMPLATE; default: &quot;mask-%n.tif&quot;; conversion chars: &quot;%i&quot;: mask index, &quot;%n&quot;: mask number, &quot;%p&quot;: full path, &quot;%d&quot;: dirname, &quot;%b&quot;: basename, &quot;%f&quot;: filename, &quot;%e&quot;: extension; lowercase characters refer to input images uppercase to the output image</dd> 
<dt><b>--load-masks</b>[=<i>TEMPLATE</i>]</dt> 
<dd>use existing masks in TEMPLATE instead of generating them; same template characters as &quot;--save-masks&quot;; default: &quot;mask-%n.tif&quot;</dd> 
<dt><b>--visualize</b>[=<i>TEMPLATE</i>] save results of optimizer in TEMPLATE; same template</dt> 
<dd>characters as &quot;--save-masks&quot;; default: &quot;vis-%n.tif&quot;</dd>
</dl> <h3>Expert options:</h3>
<dl> 
<dt><b>-a</b>, <b>--pre-assemble</b></dt> 
<dd>pre-assemble non-overlapping images; negate with &quot;--no-pre-assemble&quot;</dd> 
<dt><b>-x</b></dt> 
<dd>checkpoint partial results</dd> 
<dt><b>--fallback-profile</b>=<i>PROFILE-FILE</i></dt> 
<dd>use the ICC profile from PROFILE-FILE instead of sRGB</dd> 
<dt><b>--layer-selector</b>=<i>ALGORITHM</i></dt> 
<dd>set the layer selector ALGORITHM; default: &quot;all-layers&quot;; available algorithms are: &quot;all-layers&quot;: select all layers in any image; &quot;first-layer&quot;: select only first layer in each (multi-)layer image; &quot;last-layer&quot;: select only last layer in each (multi-)layer image; &quot;largest-layer&quot;: select largest layer in each (multi-)layer image; &quot;no-layer&quot;: do not select any layer from any image;</dd> 
<dt><b>--parameter</b>=<i>KEY1[=VALUE1][</i>:KEY2[=VALUE2][:...]]</dt> 
<dd>set one or more KEY-VALUE pairs</dd>
</dl> <h3>Expert mask generation options:</h3>
<dl> 
<dt><b>--primary-seam-generator</b>=<i>ALGORITHM</i></dt> 
<dd>use main seam finder ALGORITHM, where ALGORITHM is &quot;nearest-feature-transform&quot; or &quot;graph-cut&quot;; default: &quot;graph-cut&quot;</dd> 
<dt><b>--image-difference</b>=<i>ALGORITHM[</i>:LUMINANCE-WEIGHT[:CHROMINANCE-WEIGHT]]</dt> 
<dd>use ALGORITHM for calculation of the difference image, where ALGORITHM is &quot;max-hue-luminance&quot; or &quot;delta-e&quot;; LUMINANCE-WEIGHT and CHROMINANCE-WEIGHT define the weights of lightness and color; default: delta-e:1:1</dd> 
<dt><b>--optimizer-weights</b>=<i>DISTANCE-WEIGHT[</i>:MISMATCH-WEIGHT]</dt> 
<dd>set the optimizer's weigths for distance and mismatch; default: 8:1</dd> 
<dt><b>--mask-vectorize</b>=<i>LENGTH</i></dt> 
<dd>set LENGTH of single seam segment; append &quot;%&quot; for relative value; defaults: 4 for coarse masks and 20 for fine masks</dd> 
<dt><b>--anneal</b>=<i>TAU[</i>:DELTAE-MAX[:DELTAE-MIN[:K-MAX]]]</dt> 
<dd>set annealing parameters of optimizer strategy 1; defaults: 0.75:7000:5:32</dd> 
<dt><b>--dijkstra</b>=<i>RADIUS</i></dt> 
<dd>set search RADIUS of optimizer strategy 2; default: 25 pixels</dd>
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
<dd>show the software components with which Enblend was compiled</dd>
</dl>
<p>Enblend accepts arguments to any option in uppercase as well as in lowercase letters.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>OMP_NUM_THREADS</dt> 
<dd>The OMP_NUM_THREADS environment variable sets the number of threads to use in OpenMP parallel regions. If unset Enblend uses as many threads as there are CPUs.</dd> 
<dt>OMP_DYNAMIC</dt> 
<dd>The OMP_DYNAMIC environment variable controls dynamic adjustment of the number of threads to use in executing OpenMP parallel regions.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Andrew Mihal, Christoph Spiel and others.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at &lt;https://bugs.launchpad.net/enblend&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2004-2009 Andrew Mihal. <br/> Copyright © 2009-2016 Christoph Spiel.</p>
<p>License GPLv2+: GNU GPL version 2 or later &lt;http://www.gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>

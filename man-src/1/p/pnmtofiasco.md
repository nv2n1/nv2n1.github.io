---

title: "pnmtofiasco(1)"
name: "pnmtofiasco"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pnmtofiasco/"
description: "pnmtofiasco – Convert PNM file to FIASCO compressed file"
---

<p>pnmtofiasco – Convert PNM file to FIASCO compressed file</p>
 <h2>SYNOPSIS</h2>
<pre><code>pnmtofiasco [option]... [filename]...</code></pre><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>pnmtofiasco</b> compresses the named pbm, pgm, or ppm image files, or Standard Input if no file is named, and produces a FIASCO file on Standard Output.</p>
 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see Common Options ), <b>pnmtofiasco</b> recognizes the following command line options:</p>
<p>All option names may be abbreviated; for example, --optimize may be written --optim or --opt. For most options a one letter short option is provided. Mandatory or optional arguments to long options are mandatory or optional for short options, too. Both short and long options are case sensitive.</p>
 <h3>Basic Options</h3>
<dl> 
<dt><b>--image-name=</b><i>name</i>, <b>-i</b> <i>name</i></dt> 
<dd>Compress the named images, not Standard Input. If <i>name</i> is <b>-</b>, read Standard Input. <i>name</i> has to be either an image filename or a template of the form:  <pre>prefix[start-end{+,-}step]suffix
    </pre> <p>Templates are useful when compressing video streams: e.g., if you specify the template <b>img0[12-01-2].pgm</b>, then <b>pnmtofiasco</b> compresses the images img012.pgm, img010.pgm, ..., img002.pgm.</p> <p>If <i>name</i> is a relative path, <b>pnmtofiasco </b> searches for the image files in the current directory and in the (colon-separated) list of directories given by the environment variable <b>FIASCO_IMAGES</b>.</p>  </dd> 
<dt><b>--output-name=</b><i>name</i>, <b>-o</b> <i>output-file</i></dt> 
<dd>Write FIASCO output to the named file, not to Standard Output. <p>If <i>name</i> is a relative path and the environment variable <b>FIASCO_DATA</b> is a (colon-separated) list of directories, then <b>pnmtofiasco</b> writes the output file to the first (writable) directory of this list. Otherwise, <b>pnmtofiasco</b> write it to the current directory.</p>  </dd> 
<dt><b>--quality=</b><i>N</i>, <b>-q</b> <i>N</i></dt> 
<dd>Set quality of compression to <i>N</i>. Quality is 1 (worst) to 100 (best); default is 20.  </dd> 
<dt><b>--version</b>, <b>-v</b></dt> 
<dd>Print <b>pnmtofiasco</b> version number, then exit.  </dd> 
<dt><b>--verbose </b><i>N</i>, <b>-V</b> <i>N</i></dt> 
<dd>Set level of verbosity to <i>N</i>. Level is 0 (no output at all), 1 (show progress meter), or 2 (show detailed compression statistics); default is 1.  </dd> 
<dt><b>--progress-meter </b><i>N</i>, <b>-B</b> <i>N</i></dt> 
<dd>Set type of progress-meter to <i>N</i>. The following types are available; default is 1:   </dd> 
<dt><b>0</b></dt> 
<dd>no progress meter  </dd> 
<dt><b>1</b></dt> 
<dd>RPM style progress bar using 50 hash marks  </dd> 
<dt><b>2</b></dt> 
<dd>percentage meter    </dd> 
<dt><b>--config=</b><i>name</i>, <b>-f</b> <i>name</i></dt> 
<dd>Load parameter file <i>name </i> to initialize the options of <b>pnmtofiasco</b>. See file <b>system.fiascorc</b> for an example of the syntax. Options of <b>pnmtofiasco</b> are set by any of the following methods (in the specified order):   </dd>
</dl>
<ul> <li>Global resource file <b>/etc/system.fiascorc</b></li> <li>$HOME/.fiascorc</li> <li>command line</li> <li>--config=<i>name</i>   </li>
</ul>
<dl> 
<dt><b>--info</b>, <b>-h</b></dt> 
<dd>Print brief help, then exit.  </dd> 
<dt><b>--help</b>, <b>-H</b></dt> 
<dd>Print detailed help, then exit.    </dd>
</dl> <h3>Options for Advanced Users</h3>
<dl> 
<dt><b>--basis-name=</b><i>name</i>, <b>-b</b> <i>name</i></dt> 
<dd>Preload compression basis <i>name</i> into FIASCO. The basis <i>name</i> provides the initial compression dictionary. Either use one of the files &quot;small.fco&quot;, &quot;medium.fco&quot;, or &quot;large.fco&quot; that come with <b>pnmtofiasco </b> or create a new ASCII basis file.  </dd> 
<dt><b>--optimize=</b><i>N</i>, <b>-z</b> <i>N</i></dt> 
<dd>Set optimization level to <i>N</i>. Level is 0 (fastest) to 3 (slowest). <p>Be warned: The encoding time dramatically increases when <i>N</i>=<b>2</b> or <i>N</i>=<b>3</b> while the compression performance improves only slightly.</p> <p>The default is 0.</p>  </dd> 
<dt><b>--prediction</b>, <b>-P</b></dt> 
<dd>Use additional predictive coding. If this optimization is enabled then the image is compressed in two steps. In the first step, a coarse approximation of the image is computed using large unichrome blocks. Finally, the delta image is computed and the prediction error is approximated using the standard FIASCO algorithm.  </dd> 
<dt><b>--dictionary-size=</b><i>N</i>, <b>-D</b> <i>N</i></dt> 
<dd>Set size of dictionary that is used when coding the luminance band to <i>N</i>; default is 10000, i.e., the dictionary is not restricted.  </dd> 
<dt><b>--chroma-dictionary=</b><i>N</i>, <b>-C</b> <i>N</i></dt> 
<dd>Set size of dictionary that is used when coding chroma bands to <i>N</i>; default is 40.  </dd> 
<dt><b>--chroma-qfactor=</b><i>N</i>, <b>-Q</b> <i>N</i></dt> 
<dd>Reduce the quality of chroma band compression <i>N</i>-times with respect to the user defined quality <i>q</i> of the luminance band compression (<b>--quality</b>=<i>q</i>); default is 2.  </dd> 
<dt><b>--tiling-exponent=</b><i>N</i>, <b>-t</b> <i>N</i></dt> 
<dd>Subdivide the image into 2^<i>N</i> tiles prior coding; default is 4, i.e. the image is subdivided into 16 tiles. The processing order of the individual tiles is defined by the option  </dd> 
<dt><b>--tiling-method=</b><i>name</i>, <b>-T</b> <i>name</i></dt> 
<dd>Order the individual image tiles (the image is subdivided into; see option <b>--tiling-exponent=</b><i>N</i>) by method <i>name</i>; default is <b>desc-variance</b>.   </dd> 
<dt><b>desc-variance</b></dt> 
<dd>Tiles with small variances are processed first.  </dd> 
<dt><b>asc-variance</b></dt> 
<dd>Tiles with large variances are processed first.  </dd> 
<dt><b>desc-spiral</b></dt> 
<dd>Tiles are process in spiral order starting in the middle.  </dd> 
<dt><b>asc-spiral</b></dt> 
<dd>Tiles are process in spiral order starting at the border.    </dd> 
<dt><b>--rpf-mantissa=</b><i>N</i></dt> 
<dd>Use <i>N</i> mantissa bits for quantized coefficients.  </dd> 
<dt><b>--dc-rpf-mantissa=</b><i>N</i></dt> 
<dd>Use <i>N</i> mantissa bits for quantized DC coefficients.  </dd> 
<dt><b>--rpf-range=</b><i>N</i></dt> 
<dd>Coefficients outside the quantization interval [-<i>N</i>,+<i>N</i>] are set to zero.  </dd> 
<dt><b>--dc-rpf-range=</b><i>N</i></dt> 
<dd>DC coefficients outside the quantization interval [-<i>N</i>,+<i>N</i>] are set to zero.     </dd>
</dl> <h3>Additional Options for Video Compression</h3>
<dl> 
<dt><b>--smooth=</b><i>N</i>, <b>-s</b> <i>N</i></dt> 
<dd>Smooth decompressed reference frames along the partitioning borders by the given amount <i>N</i>. <i>N</i> is 0 (no smoothing) to 100; default is 70. This factor is stored in the FIASCO file.  </dd> 
<dt><b>--min-level=</b><i>N</i>, <b>-m</b> <i>N</i></dt> 
<dd>Start prediction (motion compensated prediction or additional prediction) on block level <i>N</i>; default is level 6. I.e., motion compensation is applied to all image blocks of at least 8x8 pixels (binary tree level <i>N</i>=6), 16x8 (<i>N</i>=7), 16x16 (<i>N</i>=8), etc.  </dd> 
<dt><b>--max-level=</b><i>N</i>, <b>-M</b> <i>N</i></dt> 
<dd>Stop prediction (motion compensated prediction or additional prediction) on block level <i>N</i>; default is level 10. I.e., motion compensation is applied to all image blocks of at most 16x16 pixels (<i>N</i>=8), 32x16 (<i>N</i>=9), 32x32 (<i>N</i>=10), etc.  </dd> 
<dt><b>--half-pixel</b>, <b>-2</b></dt> 
<dd>Use half pixel precise motion compensation.  </dd> 
<dt><b>--fps=</b><i>N</i>, <b>-F</b> <i>N</i></dt> 
<dd>Set number of frames per second to <i>N</i>. This value is stored in the FIASCO output file and is used in the decoder <b><a href="/docs/linux/man/1-fiascotopnm/">fiascotopnm</a></b>(1) to control the framerate.  </dd> 
<dt><b>--pattern=</b><i>type</i>, <b>-p</b> <i>type</i></dt> 
<dd>Defines the type of inter frame compression which should be applied to individual frames of a video stream. <i>type</i> is a sequence of characters; default is &quot;IPPPPPPPPP&quot;. Element <b>N</b> defines the type of predicting which should be used for frame <b>N</b>; the frame type pattern is periodically extended. Valid characters are:   </dd> 
<dt><b>I</b></dt> 
<dd>intra frame, i.e., no motion compensated prediction is used at all.  </dd> 
<dt><b>P</b></dt> 
<dd>predicted frame, i.e., a previously encoded frame is used for prediction (forward prediction).  </dd> 
<dt><b>B</b></dt> 
<dd>bidirectional predicted frame, i.e., not only a previously shown frame but also a frame of the future is used for prediction (forward, backward or interpolated prediction).    </dd> 
<dt><b>--cross-B-search</b></dt> 
<dd>Instead of using exhaustive search the &quot;Cross-B-Search&quot; algorithm is used to find the best interpolated prediction of B-frames.  </dd> 
<dt><b>--B-as-past-ref</b></dt> 
<dd>Also use previously encoded B-frames when prediction the current frame. If this option is not set, only I- and P-frames are used to predict the current frame.     </dd>
</dl> <h2>EXAMPLES</h2>
<p>Compress the still image &quot;foo.ppm&quot; to the FIASCO file &quot;foo.wfa&quot; using the default options:</p>

<pre>        pnmtofiasco &lt; foo.ppm &gt;foo.wfa
</pre>
<p>Compress the video frames &quot;foo0*.ppm&quot; to the FIASCO file &quot;video.wfa&quot; using half pixel precise motion compensation at a frame rate of 15 frames per second. Intra frame 1 is used to predict P-frame 4, frames 1 and 4 are used to predict B-frames 2 and 3, and so on. Frame 10 is again an intra-frame.</p>

<pre>        pnmtofiasco -2 -p &quot;IBBPBBPBB&quot; -fps 15 -o video.wfa foo0*.ppm
</pre>
 <h2>FILES</h2>
<dl> 
<dt><b>/etc/system.fiascorc</b></dt> 
<dd>The systemwide initialization file.  </dd> 
<dt>$HOME<b>/.fiascorc</b></dt> 
<dd>The personal initialization file.    </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>FIASCO_IMAGES</b></dt> 
<dd>Search path for image files. Default is &quot;./&quot;.  </dd> 
<dt><b>FIASCO_DATA</b></dt> 
<dd>Search and save path for FIASCO files. Default is &quot;./&quot;.    </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-fiascotopnm/">fiascotopnm</a></b>(1), <b><a href="/docs/linux/man/1-pnmtojpeg/">pnmtojpeg</a></b>(1), <b><a href="/docs/linux/man/1-pnmtojbig/">pnmtojbig</a></b>(1), <b><a href="/docs/linux/man/1-pamtogif/">pamtogif</a></b>(1), <b>pnm</b>(1)</p>
<p>Ullrich Hafner, Juergen Albert, Stefan Frank, and Michael Unger. <b>Weighted Finite Automata for Video Compression</b>, IEEE Journal on Selected Areas In Communications, January 1998</p>
<p>Ullrich Hafner. <b>Low Bit-Rate Image and Video Coding with</b> <b>Weighted Finite Automata</b>, Ph.D. thesis, Mensch &amp; Buch Verlag, ISBN 3-89820-002-7, October 1999.</p>
<p>FIASCO: An Open-Source Fractal Image and Sequence Codec, Linux Journal, January 2001.</p>
 <h2>AUTHOR</h2>
<p>Ullrich Hafner &lt;<i>hafner@bigfoot.de</i>&gt;</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pnmtofiasco.html</b></dd>
</dl>

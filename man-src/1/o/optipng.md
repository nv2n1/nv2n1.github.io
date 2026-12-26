---

title: "optipng(1)"
name: "optipng"
section: "1"
letter: "o"
url: "/docs/linux/man/1-optipng/"
description: "optipng – optimize Portable Network Graphics (PNG) files"
---

<p>optipng – optimize Portable Network Graphics (PNG) files</p> <h2>SYNOPSIS</h2>
<pre><code>optipng [&lt;options...&gt;] [--]
    &lt;files...&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The OptiPNG program shall attempt to <i>optimize</i> PNG files, i.e. to reduce their size to a minimum, without losing semantic information. In addition, this program shall perform a suite of auxiliary functions like integrity checks, metadata recovery and pixmap-to-PNG conversion.</p>
<p>The optimization attempts are not guaranteed to succeed. Valid PNG files that cannot be optimized by this program are normally left intact; their size will not grow. The user may request to override this default behavior.</p> <h2>FILES</h2>
<p>The input files are raster image files encoded either in PNG format (the native format), or in an external format. The currently supported external formats are GIF, BMP, PNM and TIFF.</p>
<p>OptiPNG processes each image file given in the command line as follows:</p>

<p>•If the image is in PNG format:</p><p>It attempts to optimize the given file in-place. If optimization is successful, or if the option <b>-force</b> is enabled, the original file will be replaced by its optimized version. In any case, the original file will be backed up if the option <b>-keep</b> is enabled.</p> 
<p>•If the image is in an external format:</p><p>It creates an optimized PNG version of the given file. The output file name will be constructed using the original file name and the .png extension.</p> <p>Aside from the rules stated above, any existing file is <i>not</i> overwritten, unless the option <b>-clobber</b> is enabled.</p> <h2>OPTIONS</h2> <h3>General options</h3>
<p><b>-?</b>, <b>-h</b>, <b>-help</b></p>
<p>Show a complete summary of options.</p>
<p><b>-backup</b>, <b>-keep</b></p>
<p>Keep a backup of the modified files.</p>
<p><b>-clobber</b></p>
<p>Overwrite the existing output and backup files.</p><p>Under this option, if the option <b>-backup</b> is not enabled, the old backups of the overwritten files will be deleted.</p> <p><b>-dir</b> <i>directory</i></p>
<p>Write the output files to <i>directory</i>.</p>
<p><b>-fix</b></p>
<p>Enable error recovery. This option has no effect on valid input files.</p><p>The program will spend a reasonable amount of effort to recover as much data as possible, without increasing the output file size, but the success cannot be generally guaranteed. The program may even increase the file size, e.g., by reconstructing missing critical data. Under this option, integrity shall take precedence over file size.</p>
<p>When this option is not used, the invalid input files are left unprocessed.</p> <p><b>-force</b></p>
<p>Enforce writing of a new output file.</p><p>This option overrides the program’s decision not to write such file, e.g. when the PNG input is digitally signed (using dSIG), or when the PNG output becomes larger than the PNG input.</p> <p><b>-out</b> <i>file</i></p>
<p>Write output file to <i>file</i>.</p><p>The command line must contain exactly one input file.</p> <p><b>-preserve</b></p>
<p>Preserve file attributes (time stamps, file access rights, etc.) where applicable.</p>
<p><b>-quiet</b>, <b>-silent</b></p>
<p>Run in quiet mode.</p>
<p><b>-simulate</b></p>
<p>Run in simulation mode: perform the trials, but do not create output files.</p>
<p><b>-v</b></p>
<p>Enable the options <b>-verbose</b> and <b>-version</b>.</p>
<p><b>-verbose</b></p>
<p>Run in verbose mode.</p>
<p><b>-version</b></p>
<p>Show the copyright, version and build info.</p>
<p><b>--</b></p>
<p>Stop option switch parsing.</p> <h3>PNG encoding and optimization options</h3>
<p><b>-o</b> <i>level</i></p>
<p>Select the optimization level.</p><p>The optimization level 0 enables a set of optimization operations that require minimal effort. There will be no changes to image attributes like bit depth or color type, and no recompression of existing IDAT datastreams.</p>
<p>The optimization level 1 enables a single IDAT compression trial. The trial chosen is what OptiPNG <i>thinks</i> it might be the most effective.</p>
<p>The optimization levels 2 and higher enable multiple IDAT compression trials; the higher the level, the more trials.</p>
<p>The behavior and the default value of this option may change across different program versions. Use the option <b>-h</b> to see the details pertaining to your specific version.</p> <p><b>-f</b> <i>filters</i></p>
<p>Select the PNG delta filters.</p><p>The <i>filters</i> argument is specified as a rangeset (e.g. <b>-f0-5</b>), and the default <i>filters</i> value depends on the optimization level set by the option <b>-o</b>.</p>
<p>The filter values 0, 1, 2, 3 and 4 indicate static filtering, and correspond to the standard PNG filter codes (<i>None</i>, <i>Left</i>, <i>Up</i>, <i>Average</i> and <i>Paeth</i>, respectively). The filter value 5 indicates adaptive filtering, whose effect is defined by the <b><a href="/docs/linux/man/3-libpng/">libpng</a></b>(3) library used by OptiPNG.</p> <p><b>-full</b></p>
<p>Produce a full report on IDAT. This option might slow down the trials.</p>
<p><b>-i</b> <i>type</i></p>
<p>Select the interlace type (0-1).</p><p>If the interlace type 0 is selected, the output image shall be non-interlaced (i.e. progressive-scanned). If the interlace type 1 is selected, the output image shall be interlaced using the <i>Adam7</i> method.</p>
<p>By default, the output shall have the same interlace type as the input.</p> <p><b>-nb</b></p>
<p>Do not apply bit depth reduction.</p>
<p><b>-nc</b></p>
<p>Do not apply color type reduction.</p>
<p><b>-np</b></p>
<p>Do not apply palette reduction.</p>
<p><b>-nx</b></p>
<p>Do not apply any lossless image reduction: enable the options <b>-nb</b>, <b>-nc</b> and <b>-np</b>.</p>
<p><b>-nz</b></p>
<p>Do not recode IDAT datastreams.</p><p>The IDAT optimization operations that do not require recoding (e.g. IDAT chunk concatenation) are still performed.</p>
<p>This option has effect on PNG input files only.</p> <p><b>-zc</b> <i>levels</i></p>
<p>Select the zlib compression levels used in IDAT compression.</p><p>The <i>levels</i> argument is specified as a rangeset (e.g. <b>-zc6-9</b>), and the default <i>levels</i> value depends on the optimization level set by the option <b>-o</b>.</p>
<p>The effect of this option is defined by the <b><a href="/docs/linux/man/3-zlib/">zlib</a></b>(3) library used by OptiPNG.</p> <p><b>-zm</b> <i>levels</i></p>
<p>Select the zlib memory levels used in IDAT compression.</p><p>The <i>levels</i> argument is specified as a rangeset (e.g. <b>-zm8-9</b>), and the default <i>levels</i> value depends on the optimization level set by the option <b>-o</b>.</p>
<p>The effect of this option is defined by the <b><a href="/docs/linux/man/3-zlib/">zlib</a></b>(3) library used by OptiPNG.</p> <p><b>-zs</b> <i>strategies</i></p>
<p>Select the zlib compression strategies used in IDAT compression.</p><p>The <i>strategies</i> argument is specified as a rangeset (e.g. <b>-zs0-3</b>), and the default <i>strategies</i> value depends on the optimization level set by the option <b>-o</b>.</p>
<p>The effect of this option is defined by the <b><a href="/docs/linux/man/3-zlib/">zlib</a></b>(3) library used by OptiPNG.</p> <p><b>-zw</b> <i>size</i></p>
<p>Select the zlib window size (32k,16k,8k,4k,2k,1k,512,256) used in IDAT compression.</p><p>The <i>size</i> argument can be specified either in bytes (e.g. 16384) or kilobytes (e.g. 16k). The default <i>size</i> value is set to the lowest window size that yields an IDAT output as big as if yielded by the value 32768.</p>
<p>The effect of this option is defined by the <b><a href="/docs/linux/man/3-zlib/">zlib</a></b>(3) library used by OptiPNG.</p> <h3>Editing options</h3>
<p><b>-snip</b></p>
<p>Cut one image out of multi-image, animation or video files.</p><p>Depending on the input format, this may be either the first or the most relevant (e.g. the largest) image.</p> <p><b>-strip</b> <i>objects</i></p>
<p>Strip metadata objects from a PNG file.</p><p>PNG metadata is the information stored in any ancillary chunk except tRNS. (tRNS represents the alpha channel, which, even if ignored in rendering, is still a proper image channel in the RGBA color space.)</p>
<p>The only option currently supported is <b>-strip all</b>.</p> <h3>Notes</h3>
<p>Options may come in any order (except for <b>--</b>), before, after, or alternating with file names. Option names are case-insensitive and may be abbreviated to their shortest unique prefix.</p>
<p>Some options may have arguments that follow the option name, separated by whitespace or the equal sign (<i></i><b>=</b>). If the option argument is a number or a rangeset, the separator may be omitted. For example:</p>
 <pre>optipng -out newfile.png  &lt;=&gt;  optipng -out=newfile.png
optipng -o3  &lt;=&gt;  optipng -o 3  &lt;=&gt;  optipng -o=3
optipng -f0,3-5  &lt;=&gt;  optipng -f 0,3-5  &lt;=&gt;  optipng -f=0,3-5</pre> <p>Rangeset arguments are cumulative. For example:</p>
 <pre>optipng -f0 -f3-5  &lt;=&gt;  optipng -f0,3-5
optipng -zs0 -zs1 -zs2,3  &lt;=&gt;  optipng -zs0-3</pre> <h2>EXTENDED DESCRIPTION</h2>
<p>The PNG optimization algorithm consists of the following steps:</p>

<p>1.Reduce the bit depth, the color type and the color palette of the image. This step may reduce the size of the uncompressed image, which, indirectly, may reduce the size of the compressed image (i.e. the size of the output PNG file).</p>

<p>2.Run a suite of compression methods and strategies and select the compression parameters that yield the smallest output file.</p>

<p>3.Store all IDAT contents into a single chunk, eliminating the overhead incurred by repeated IDAT headers and CRCs.</p>

<p>4.Set the zlib window size inside IDAT to a minimum that does not affect the compression ratio, reducing the memory requirements of PNG decoders.</p>
<p>Not all of the above steps need to be executed. The behavior depends on the actual input files and user options.</p>
<p>Step 1 may be customized via the no-reduce options <b>-nb</b>, <b>-nc</b>, <b>-np</b> and <b>-nx</b>. Step 2 may be customized via the <b>-o</b> option, and may be fine-tuned via the options <b>-zc</b>, <b>-zm</b>, <b>-zs</b> and <b>-zw</b>. Step 3 is always executed. Step 4 is executed only if a new IDAT is being created, and may be fine-tuned via the option <b>-zw</b>.</p>
<p>Extremely exhaustive searches are not generally expected to yield significant improvements in compression ratio, and are recommended to advanced users only.</p> <h2>EXAMPLES</h2> <pre>optipng file.png      # default speed
optipng -o5 file.png  # slow
optipng -o7 file.png  # very slow</pre> <h2>BUGS</h2>
<p>Lossless image reductions are not completely implemented. (This does <i>not</i> affect the integrity of the output files.) Here are the missing pieces:</p>

<p>•The color palette reductions are implemented only partially.</p>

<p>•The bit depth reductions below 8, for grayscale images, are not implemented yet.</p>
<p>Encoding of images whose total IDAT size exceeds 2GB is not currently supported.</p>
<p>TIFF support is limited to uncompressed, PNG-compatible (grayscale, RGB and RGBA) images.</p>
<p>Metadata is not imported from the external image formats.</p>
<p>There is no support for pipes, streams, extended file attributes or access control lists.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-png/">png</a></b>(5), <b><a href="/docs/linux/man/3-libpng/">libpng</a></b>(3), <b><a href="/docs/linux/man/3-zlib/">zlib</a></b>(3), <b>pngcrush</b>(1), <b>pngrewrite</b>(1).</p> <h2>STANDARDS</h2>
<p>The files produced by OptiPNG are compliant with the most recent PNG standard (&quot;PNG Second Edition&quot;), as well as the most recent PNG draft standard (&quot;PNG Third Edition&quot;).</p>

<p>•<i>Portable Network Graphics (PNG) Specification, Second Edition</i>.
<br/>
W3C Recommendation 10 November 2003; ISO/IEC IS 15948:2003 (E).
<br/>
https://www.w3.org/TR/2003/REC-PNG-20031110/</p>

<p>•<i>Portable Network Graphics (PNG) Specification, Third Edition</i>.
<br/>
W3C Proposed Recommendation 15 May 2025.
<br/>
https://www.w3.org/TR/2025/PR-png-3-20250515/</p> <h2>AUTHORS</h2>
<p>OptiPNG is written and maintained by Cosmin Truta.</p>
<p>This manual page was originally written by Nelson A. de Oliveira for the Debian Project. It was later updated by Cosmin Truta, and is now part of the OptiPNG distribution.</p>

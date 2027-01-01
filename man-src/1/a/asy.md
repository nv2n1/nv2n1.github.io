---

title: "asy(1)"
name: "asy"
section: "1"
letter: "a"
url: "/docs/linux/man/1-asy/"
description: "asy – Asymptote: a script-based vector graphics language"
---

<p>asy – Asymptote: a script-based vector graphics language</p> <h2>SYNOPSIS</h2>
<pre><code>asy [options] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>Asymptote</b> is a powerful descriptive vector graphics language for technical drawings, inspired by MetaPost but with an improved C++-like syntax. Asymptote provides for figures the same high-quality level of typesetting that LaTeX does for scientific text.</p> <h2>OPTIONS</h2>
<p>If no arguments are given, Asymptote runs in interactive mode.</p>
<p>If &quot;-&quot; is given as the file argument, Asymptote reads from standard input.</p>
<p>A summary of options is included below. The effect of most options can be negated by prepending <b>no</b> to the option name. Default values for most options may also be entered in the file <b>.asy/config.asy</b> in the user's home directory using the long form:</p>
<p> <br/> import settings; <br/> batchView=true;</p>
<p>For a complete description, see the Info files.</p>
<dl> 
<dt><b>-GPUblockSize n</b></dt> 
<dd>Compute shader block size [8].</dd> 
<dt><b>-GPUcompress</b></dt> 
<dd>Compress GPU transparent fragment counts [false].</dd> 
<dt><b>-GPUindexing</b></dt> 
<dd>Compute indexing partial sums on GPU [true].</dd> 
<dt><b>-GPUinterlock</b></dt> 
<dd>Use fragment shader interlock [true].</dd> 
<dt><b>-GPUlocalSize n</b></dt> 
<dd>Compute shader local size [256].</dd> 
<dt><b>-V,-View</b></dt> 
<dd>View output; command-line only.</dd> 
<dt><b>-absolute</b></dt> 
<dd>Use absolute WebGL dimensions [false].</dd> 
<dt><b>-a,-align C|B|T|Z</b></dt> 
<dd>Center, Bottom, Top, or Zero page alignment [C].</dd> 
<dt><b>-aligndir pair</b></dt> 
<dd>Directional page alignment (overrides align) [(0,0)]. -animating [false]</dd> 
<dt><b>-antialias n</b></dt> 
<dd>Antialiasing width for rasterized output [2].</dd> 
<dt><b>-auto3D</b></dt> 
<dd>Automatically activate 3D scene [true].</dd> 
<dt><b>-autobillboard</b></dt> 
<dd>3D labels always face viewer by default [true].</dd> 
<dt><b>-autoimport str</b></dt> 
<dd>Module to automatically import.</dd> 
<dt><b>-autoplain</b></dt> 
<dd>Enable automatic importing of plain [true].</dd> 
<dt><b>-autoplay</b></dt> 
<dd>Autoplay 3D WebGL animations [true].</dd> 
<dt><b>-autorotate</b></dt> 
<dd>Enable automatic PDF page rotation [false].</dd> 
<dt><b>-axes3</b></dt> 
<dd>Show 3D axes in PDF output [true].</dd> 
<dt><b>-batchMask</b></dt> 
<dd>Mask fpu exceptions in batch mode [false].</dd> 
<dt><b>-batchView</b></dt> 
<dd>View output in batch mode [false].</dd> 
<dt><b>-bw</b></dt> 
<dd>Convert all colors to black and white false.</dd> 
<dt><b>-cd directory</b></dt> 
<dd>Set current directory; command-line only.</dd> 
<dt><b>-cmyk</b></dt> 
<dd>Convert rgb colors to cmyk false.</dd> 
<dt><b>-c,-command str</b></dt> 
<dd>Command to autoexecute.</dd> 
<dt><b>-compact</b></dt> 
<dd>Conserve memory at the expense of speed false.</dd> 
<dt><b>-compress</b></dt> 
<dd>Compress images in PDF output [true]. -convertOptions str []</dd> 
<dt><b>-d,-debug</b></dt> 
<dd>Enable debugging messages and traceback false.</dd> 
<dt><b>-devicepixelratio n</b></dt> 
<dd>Ratio of physical to logical pixels [1].</dd> 
<dt><b>-digits n</b></dt> 
<dd>Default output file precision [7].</dd> 
<dt><b>-divisor n</b></dt> 
<dd>Garbage collect using purge(divisor=n) [2]. -dvipsOptions str []</dd> 
<dt><b>-dvisvgmMultipleFiles</b></dt> 
<dd>dvisvgm supports multiple files [true]. -dvisvgmOptions str [--optimize]</dd> 
<dt><b>-embed</b></dt> 
<dd>Embed rendered preview image [true].</dd> 
<dt><b>-e,-environment</b></dt> 
<dd>Show summary of environment settings; command-line only.</dd> 
<dt><b>-exitonEOF</b></dt> 
<dd>Exit interactive mode on EOF [true].</dd> 
<dt><b>-fitscreen</b></dt> 
<dd>Fit rendered image to screen [true].</dd> 
<dt><b>-framerate frames/s</b></dt> 
<dd>Animation speed [30]. -glOptions str []</dd> 
<dt><b>-globalread</b></dt> 
<dd>Allow read from other directory true.</dd> 
<dt><b>-globalwrite</b></dt> 
<dd>Allow write to other directory false.</dd> 
<dt><b>-gray</b></dt> 
<dd>Convert all colors to grayscale false. -gsOptions str []</dd> 
<dt><b>-h,-help</b></dt> 
<dd>Show summary of options; command-line only.</dd> 
<dt><b>-historylines n</b></dt> 
<dd>Retain n lines of history [1000]. -htmlviewerOptions str -hyperrefOptions str [setpagesize=false,unicode,pdfborder=0 0 0]</dd> 
<dt><b>-ibl</b></dt> 
<dd>Enable environment map image-based lighting [false].</dd> 
<dt><b>-iconify</b></dt> 
<dd>Iconify rendering window [false].</dd> 
<dt><b>-image str</b></dt> 
<dd>Environment image name [snowyField].</dd> 
<dt><b>-imageDir str</b></dt> 
<dd>Environment image library directory [ibl].</dd> 
<dt><b>-imageURL str</b></dt> 
<dd>Environment image library URL [https://vectorgraphics.gitlab.io/asymptote/ibl].</dd> 
<dt><b>-inlineimage</b></dt> 
<dd>Generate inline embedded image [false].</dd> 
<dt><b>-inlinetex</b></dt> 
<dd>Generate inline TeX code [false].</dd> 
<dt><b>-inpipe n</b></dt> 
<dd>Input pipe [-1].</dd> 
<dt><b>-interactiveMask</b></dt> 
<dd>Mask fpu exceptions in interactive mode [true].</dd> 
<dt><b>-interactiveView</b></dt> 
<dd>View output in interactive mode [true].</dd> 
<dt><b>-interactiveWrite</b></dt> 
<dd>Write expressions entered at the prompt to stdout [true]. -interrupt [false]</dd> 
<dt><b>-k,-keep</b></dt> 
<dd>Keep intermediate files [false].</dd> 
<dt><b>-keepaux</b></dt> 
<dd>Keep intermediate LaTeX .aux files [false].</dd> 
<dt><b>-keys</b></dt> 
<dd>Generate WebGL keys false.</dd> 
<dt><b>-level n</b></dt> 
<dd>Postscript level [3].</dd> 
<dt><b>-l,-listvariables</b></dt> 
<dd>List available global functions and variables [false].</dd> 
<dt><b>-localhistory</b></dt> 
<dd>Use a local interactive history file [false].</dd> 
<dt><b>-loop</b></dt> 
<dd>Loop 3D animations [false].</dd> 
<dt><b>-lossy</b></dt> 
<dd>Use single precision for V3D reals [false].</dd> 
<dt><b>-lsp</b></dt> 
<dd>Interactive mode for the Language Server Protocol [false].</dd> 
<dt><b>-m,-mask</b></dt> 
<dd>Mask fpu exceptions; command-line only.</dd> 
<dt><b>-maxtile pair</b></dt> 
<dd>Maximum rendering tile size [(1024,768)].</dd> 
<dt><b>-maxviewport pair</b></dt> 
<dd>Maximum viewport size [(0,0)].</dd> 
<dt><b>-multiline</b></dt> 
<dd>Input code over multiple lines at the prompt [false].</dd> 
<dt><b>-multipleView</b></dt> 
<dd>View output from multiple batch-mode files [false].</dd> 
<dt><b>-multisample n</b></dt> 
<dd>Multisampling width for screen images [4].</dd> 
<dt><b>-offline</b></dt> 
<dd>Produce offline html files [false].</dd> 
<dt><b>-O,-offset pair</b></dt> 
<dd>PostScript offset [(0,0)].</dd> 
<dt><b>-f,-outformat format</b></dt> 
<dd>Convert each output file to specified format.</dd> 
<dt><b>-o,-outname name</b></dt> 
<dd>Alternative output directory/file prefix.</dd> 
<dt><b>-outpipe n</b></dt> 
<dd>Output pipe [-1].</dd> 
<dt><b>-paperheight bp</b></dt> 
<dd>Default page height [0].</dd> 
<dt><b>-paperwidth bp</b></dt> 
<dd>Default page width [0].</dd> 
<dt><b>-p,-parseonly</b></dt> 
<dd>Parse file [false].</dd> 
<dt><b>-pdfreload</b></dt> 
<dd>Automatically reload document in pdfviewer [false]. -pdfreloadOptions str []</dd> 
<dt><b>-pdfreloaddelay usec</b></dt> 
<dd>Delay before attempting initial pdf reload [750000]. -pdfviewerOptions str []</dd> 
<dt><b>-position pair</b></dt> 
<dd>Initial 3D rendering screen position [(0,0)].</dd> 
<dt><b>-prc</b></dt> 
<dd>Embed 3D PRC graphics in PDF output [false].</dd> 
<dt><b>-prerender resolution</b></dt> 
<dd>Prerender V3D objects (0 implies vector output) [0].</dd> 
<dt><b>-prompt str</b></dt> 
<dd>Prompt [&gt; ].</dd> 
<dt><b>-prompt2 str</b></dt> 
<dd>Continuation prompt for multiline input [..]. -psviewerOptions str []</dd> 
<dt><b>-q,-quiet</b></dt> 
<dd>Suppress welcome text and noninteractive stdout [false].</dd> 
<dt><b>-render n</b></dt> 
<dd>Render 3D graphics using n pixels per bp (-1=auto) [-1].</dd> 
<dt><b>-resizestep step</b></dt> 
<dd>Resize step [1.2].</dd> 
<dt><b>-reverse</b></dt> 
<dd>reverse 3D animations [false].</dd> 
<dt><b>-rgb</b></dt> 
<dd>Convert cmyk colors to rgb false.</dd> 
<dt><b>-safe</b></dt> 
<dd>Disable system call true.</dd> 
<dt><b>-scroll n</b></dt> 
<dd>Scroll standard output n lines at a time [0].</dd> 
<dt><b>-shiftHoldDistance n</b></dt> 
<dd>WebGL touch screen distance limit for shift mode [20].</dd> 
<dt><b>-shiftWaitTime ms</b></dt> 
<dd>WebGL touch screen shift mode delay [200].</dd> 
<dt><b>-spinstep deg/s</b></dt> 
<dd>Spin speed [60].</dd> 
<dt><b>-svgemulation</b></dt> 
<dd>Emulate unimplemented SVG shading [true].</dd> 
<dt><b>-tabcompletion</b></dt> 
<dd>Interactive prompt auto-completion [true].</dd> 
<dt><b>-tex engine</b></dt> 
<dd>latex|pdflatex|xelatex|lualatex|tex|pdftex|luatex|context|none [latex].</dd> 
<dt><b>-thick</b></dt> 
<dd>Render thick 3D lines [true].</dd> 
<dt><b>-thin</b></dt> 
<dd>Render thin 3D lines [true].</dd> 
<dt><b>-threads</b></dt> 
<dd>Use POSIX threads for 3D rendering [true].</dd> 
<dt><b>-toolbar</b></dt> 
<dd>Show 3D toolbar in PDF output [true].</dd> 
<dt><b>-s,-translate</b></dt> 
<dd>Show translated virtual machine code [false].</dd> 
<dt><b>-twice</b></dt> 
<dd>Run LaTeX twice (to resolve references) [false].</dd> 
<dt><b>-twosided</b></dt> 
<dd>Use two-sided 3D lighting model for rendering [true].</dd> 
<dt><b>-u,-user str</b></dt> 
<dd>General purpose user string.</dd> 
<dt><b>-v3d</b></dt> 
<dd>Embed 3D V3D graphics in PDF output [false].</dd> 
<dt><b>-v,-verbose</b></dt> 
<dd>Increase verbosity level (can specify multiple times) 0.</dd> 
<dt><b>-version</b></dt> 
<dd>Show version; command-line only.</dd> 
<dt><b>-vibrateTime ms</b></dt> 
<dd>WebGL shift mode vibrate duration [25].</dd> 
<dt><b>-viewportmargin pair</b></dt> 
<dd>Horizontal and vertical 3D viewport margin [(0.5,0.5)].</dd> 
<dt><b>-wait</b></dt> 
<dd>Wait for child processes to finish before exiting [false].</dd> 
<dt><b>-warn str</b></dt> 
<dd>Enable warning; command-line only.</dd> 
<dt><b>-webgl2</b></dt> 
<dd>Use webgl2 if available [false].</dd> 
<dt><b>-where</b></dt> 
<dd>Show where listed variables are declared [false].</dd> 
<dt><b>-wsl</b></dt> 
<dd>Run asy under the Windows Subsystem for Linux [false].</dd> 
<dt><b>-xasy</b></dt> 
<dd>Interactive mode for xasy false.</dd> 
<dt><b>-zoomPinchCap limit</b></dt> 
<dd>WebGL maximum zoom pinch [100].</dd> 
<dt><b>-zoomPinchFactor n</b></dt> 
<dd>WebGL zoom pinch sensitivity [10]. -zoomThreshold threshold</dd> 
<dt><b>-zoomfactor factor</b></dt> 
<dd>Zoom step factor [1.05].</dd> 
<dt><b>-zoomstep step</b></dt> 
<dd>Mouse motion zoom step [0.1].  </dd>
</dl> <h2>SEE ALSO</h2>
<p>Asymptote is documented fully in the asymptote Info page. The manual can also be accessed in interactive mode with the &quot;help&quot; command.</p>
 <h2>AUTHOR</h2>
<p>Asymptote was written by Andy Hammerlindl, John Bowman, and Tom Prince.</p>
<p>This manual page was written by Hubert Chan for the Debian project (but may be used by others).</p>

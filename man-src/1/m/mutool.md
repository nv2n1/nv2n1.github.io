---

title: "mutool(1)"
name: "mutool"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mutool/"
description: "mutool – all purpose tool for dealing with PDF files"
---

<p>mutool – all purpose tool for dealing with PDF files</p>
 <h2>SYNOPSIS</h2>
<pre><code>mutool &lt;sub-command&gt; [options]</code></pre><h2>VERSION</h2>
<p>mutool -v</p>
<p>Shows the MuPDF version used to build mutool.</p>
 <h2>DESCRIPTION</h2>
<p>mutool is a tool based on MuPDF for dealing with document files in various manners. There are several sub commands available, as described below.</p>
 <h2>DRAW</h2>
<p>mutool draw [options] file [pages]</p>
<p>The draw command will render a document to image files, convert to another vector format, or extract the text content.</p>
<p>The supported input document formats are: pdf, xps, cbz, and epub.</p>
<p>The supported output image formats are: pbm, pgm, ppm, pam, png, pwg, pcl and ps. The supported output vector formats are: svg, pdf, and debug trace (as xml). The supported output text formats are: plain text, html, and structured text (as xml).</p>
<dl> 
<dt><b>-p password</b></dt> 
<dd>Use the specified password if the file is encrypted.</dd> 
<dt><b>-o output</b></dt> 
<dd>The output format is inferred from the output filename. Embed %d in the name to indicate the page number (for example: &quot;page%d.png&quot;). Printf modifiers are supported, for example &quot;%03d&quot;. If no output is specified, the output will go to stdout.</dd> 
<dt><b>-F format</b></dt> 
<dd>Enforce a specific output format. Only necessary when outputting to stdout since normally the output filename is used to infer the output format.</dd> 
<dt><b>-q</b></dt> 
<dd>Be quiet, do not print progress messages.</dd> 
<dt><b>-R angle</b></dt> 
<dd>Rotate clockwise by given number of degrees.</dd> 
<dt><b>-r resolution</b></dt> 
<dd>Render the page at the specified resolution. The default resolution is 72 dpi.</dd> 
<dt><b>-w width</b></dt> 
<dd>Render the page at the specified width (or, if the -r flag is used, render with a maximum width).</dd> 
<dt><b>-h height</b></dt> 
<dd>Render the page at the specified height (or, if the -r flag is used, render with a maximum height).</dd> 
<dt><b>-f</b></dt> 
<dd>Fit exactly; ignore the aspect ratio when matching specified width/heights.</dd> 
<dt><b>-b box</b></dt> 
<dd>Use name page box (`MediaBox`, `CropBox`, `BleedBox`, `TrimBox`, or `ArtBox`), see :ref:`defined boxes&lt;mutool_trim_defined_boxes&gt;`.</dd> 
<dt><b>-B bandheight</b></dt> 
<dd>Render in banded mode with each band no taller than the given height. This uses less memory during rendering. Only compatible with pam, pgm, ppm, pnm and png output formats. Banded rendering and md5 checksumming may not be used at the same time.</dd> 
<dt><b>-T threads</b></dt> 
<dd>Number of threads to use for rendering (banded mode only).</dd> 
<dt><b>-W width</b></dt> 
<dd>Page width in points for EPUB layout.</dd> 
<dt><b>-H height</b></dt> 
<dd>Page height in points for EPUB layout.</dd> 
<dt><b>-S size</b></dt> 
<dd>Font size in points for EPUB layout.</dd> 
<dt><b>-U filename</b></dt> 
<dd>User CSS stylesheet for EPUB layout.</dd> 
<dt><b>-X</b></dt> 
<dd>Disable document styles for EPUB layout.</dd> 
<dt><b>-a</b></dt> 
<dd>Disable usage of accelerator file.</dd> 
<dt><b>-c colorspace</b></dt> 
<dd>Render in the specified colorspace. Supported colorspaces are: <b>mono</b>, <b>gray</b>, <b>grayalpha</b>, <b>rgb</b>, <b>rgbalpha</b>, <b>cmyk</b>, <b>cmykalpha</b>. Some abbreviations are allowed: <b>m</b>, <b>g</b>, <b>ga</b>, <b>rgba</b>, <b>cmyka</b>. The default is chosen based on the output format.</dd> 
<dt><b>-e filename</b></dt> 
<dd>Proof ICC profile filename to use for rendering.</dd> 
<dt><b>-G gamma</b></dt> 
<dd>Apply gamma correction. Some typical values are 0.7 or 1.4 to thin or darken text rendering.</dd> 
<dt><b>-I</b></dt> 
<dd>Invert colors.</dd> 
<dt><b>-s [mft5]</b></dt> 
<dd>Show various bits of information: <b>m</b> for glyph cache and total memory usage, <b>f</b> for page features such as whether the page is grayscale or color, <b>t</b> for per page rendering times as well statistics, and <b>5</b> for md5 checksums of rendered images that can be used to check if rendering has changed.</dd> 
<dt><b>-A bits</b></dt> 
<dd>Specify how many bits of anti-aliasing to use. The default is 8.</dd> 
<dt><b>-A bits/bits</b></dt> 
<dd>Specify how many bits of anti-aliasing to use. The default is 8. Bits for graphics is before the slash, bits for text after the slash.</dd> 
<dt><b>-l width</b></dt> 
<dd>Minimum stroked line width (in pixels).</dd> 
<dt><b>-K</b></dt> 
<dd>Do not draw text.</dd> 
<dt><b>-KK</b></dt> 
<dd>Only draw text.</dd> 
<dt><b>-D</b></dt> 
<dd>Disable use of display lists. May cause slowdowns, but should reduce the amount of memory used.</dd> 
<dt><b>-i</b></dt> 
<dd>Ignore errors.</dd> 
<dt><b>-m limit</b></dt> 
<dd>Limit memory usage in bytes.</dd> 
<dt><b>-L</b></dt> 
<dd>Low memory mode (avoid caching objects by clearing cache after each page).</dd> 
<dt><b>-P</b></dt> 
<dd>Run interpretation and rendering at the same time.</dd> 
<dt><b>-N</b></dt> 
<dd>Disable ICC workflow.</dd> 
<dt><b>-O overprint</b></dt> 
<dd>Control spot/overprint rendering: <b>0</b> for no spot rendering, <b>1</b> for Overprint simulation (default), or <b>2</b> for full spot rendering.</dd> 
<dt><b>-t language</b></dt> 
<dd>Specify language/script for OCR (default: eng)</dd> 
<dt><b>-d ocr-file-path</b></dt> 
<dd>Specify path for OCR files (default: rely on <b>TESSDATA_PREFIX</b> environment variable.</dd> 
<dt><b>-k correction</b></dt> 
<dd>Set the skew correction, either one of <b>auto</b>, <b>0</b> for increase size, <b>1</b> for maintain size, or <b>2</b> for decrease size.</dd> 
<dt><b>-k correction,angle</b></dt> 
<dd>Set the skew correction as well as the angle.</dd> 
<dt><b>-y l</b></dt> 
<dd>Print the layer configs to stderr.</dd> 
<dt><b>-y layer-number</b></dt> 
<dd>Select layer config (by number from <b>-y l</b>).</dd> 
<dt><b>-y layer-number,item1,item2,...</b></dt> 
<dd>Select layer config (by number from <b>-y l</b>) and toggle the listed items.</dd> 
<dt><b>-Y</b></dt> 
<dd>Print the individual layers to stderr.</dd> 
<dt><b>-z layer-number</b></dt> 
<dd>Hide individual layer.</dd> 
<dt><b>-Z layer-number</b></dt> 
<dd>Show individual layer.  </dd> 
<dt><b>pages</b></dt> 
<dd>Comma separated list of page numbers and ranges (for example: 1,5,10-15,20-N), where the character N denotes the last page. If no pages are specified, then all pages will be rendered.  </dd>
</dl> <h2>CLEAN</h2>
<p>mutool clean [options] input.pdf [output.pdf] [pages]</p>
<p>The clean command pretty prints and rewrites the syntax of a PDF file. It can be used to repair broken files, expand compressed streams, filter out a range of pages, etc.</p>
<p>If no output file is specified, it will write the cleaned PDF to &quot;out.pdf&quot; in the current directory.</p>
<dl> 
<dt><b>-p password</b></dt> 
<dd>Use the specified password if the file is encrypted.</dd> 
<dt><b>-g</b></dt> 
<dd>Garbage collect objects that have no references from other objects. Give the option twice to also renumber all objects and compact the cross reference table. Give it three times to also merge and reuse duplicate objects. Give it four times to also merge and reuse duplicate streams.</dd> 
<dt><b>-s</b></dt> 
<dd>Rewrite content streams.</dd> 
<dt><b>-l</b></dt> 
<dd>Linearize output. No longer supported! Used to ccreate a &quot;Web Optimized&quot; output file.</dd> 
<dt><b>-D</b></dt> 
<dd>Save file without encryption.</dd> 
<dt><b>-E method</b></dt> 
<dd>Save file with desired encryption method, one of: <b>rc4-40</b> <b>rc4-128</b> <b>aes-128</b>, or <b>aes-256</b>.</dd> 
<dt><b>-O password</b></dt> 
<dd>Owner password used when encrypting output file. This is required to edit the output file.</dd> 
<dt><b>-U password</b></dt> 
<dd>User password used when encrypting output file. This is required to view the output file.</dd> 
<dt><b>-P permissions</b></dt> 
<dd>Permissions used when encrypting output file. These are the permissions that apply when the output file is viewed.</dd> 
<dt><b>-a</b></dt> 
<dd>ASCII Hex encode binary streams. Use in conjunction with -d and -i or -f to ensure that although the images and/or fonts are compressed, the resulting file can still be viewed and edited with a text editor.</dd> 
<dt><b>-d</b></dt> 
<dd>Decompress streams. This will make the output file larger, but provides easy access for reading and editing the contents with a text editor.</dd> 
<dt><b>-z</b></dt> 
<dd>Deflate uncompressed streams. If combined with -d, any decompressed streams will be recompressed. If combined with -a, the streams will also be hex encoded after compression.</dd> 
<dt><b>-e effort</b></dt> 
<dd>Configure how much effort is spent compressing the output file. 0 is default amount, otherwise a percentage of the maximum effort, 1 for minimum and 100 for maximum effort.</dd> 
<dt><b>-f</b></dt> 
<dd>Toggle decompression of font streams. Use in conjunction with -d to leave fonts compressed.</dd> 
<dt><b>-i</b></dt> 
<dd>Toggle decompression of image streams. Use in conjunction with -d to leave images compressed.</dd> 
<dt><b>-c</b></dt> 
<dd>Pretty-print graphics commands in content streams.</dd> 
<dt><b>-s</b></dt> 
<dd>Sanitize graphics commands in content streams, this means, for example, removing invalid or redundant commands.</dd> 
<dt><b>-t</b></dt> 
<dd>Use compact PDF object syntax. This saves space.</dd> 
<dt><b>-tt</b></dt> 
<dd>Use indented PDF object syntax. This is more human-readable.</dd> 
<dt><b>-L</b></dt> 
<dd>Print comments containing labels showing how each object can be reached from the Root.</dd> 
<dt><b>-A</b></dt> 
<dd>Create appearance streams for annotations that are missing appearance streams.</dd> 
<dt><b>-AA</b></dt> 
<dd>Recreate appearance streams for all annotations.</dd> 
<dt><b>-m</b></dt> 
<dd>Preserve metadata.</dd> 
<dt><b>-S</b></dt> 
<dd>Subset fonts if possible. (EXPERIMENTAL!)</dd> 
<dt><b>-Z</b></dt> 
<dd>Use object streams cross reference streams for extra compressoin.</dd> 
<dt><b>--(<b>color</b>,<b>gray</b>,<b>bitonal</b>)<b>-</b>(,<b>lossy-</b>,<b>lossless-</b>)<b>image-subsample-method method</b></b></dt> 
<dd>Set the subsampling method (<b>average</b>, or <b>bicubic</b>) for the desired image types, for example color-lossy and bitonal-loessless.</dd> 
<dt><b>--(<b>color</b>,<b>gray</b>,<b>bitonal</b>)<b>-</b>(,<b>lossy-</b>,<b>lossless-</b>)<b>image-subsample-dpi dpi</b></b></dt> 
<dd>Set the resolution at which to subsample.</dd> 
<dt><b>--(<b>color</b>,<b>gray</b>,<b>bitonal</b>)<b>-</b>(,<b>lossy-</b>,<b>lossless-</b>)<b>image-recompress-method quality</b></b></dt> 
<dd>Set the recompression quality to either of <b>never</b>, <b>same</b>, <b>lossless</b>, <b>jpeg</b>, <b>j2k</b>, <b>fax</b>, or <b>jbig2</b>.</dd> 
<dt><b>--structure=(<b>keep</b>|<b>drop</b>)</b></dt> 
<dd>Keep or drop the structure tree.</dd> 
<dt><b>pages</b></dt> 
<dd>Comma separated list of page numbers and ranges (for example: 1,5,10-15,20-N), where the character N denotes the last page. If no pages are specified, then all pages will be included.  </dd>
</dl> <h2>EXTRACT</h2>
<p>mutool extract [options] file.pdf [object numbers]</p>
<p>The extract command can be used to extract images and font files from a PDF. If no object numbers are given on the command line, all images and fonts will be extracted.</p>
<dl> 
<dt><b>-p password</b></dt> 
<dd>Use the specified password if the file is encrypted.</dd> 
<dt><b>-r</b></dt> 
<dd>Convert images to RGB when extracting them.</dd> 
<dt><b>-a</b></dt> 
<dd>Embed SMasks as alpha channel..</dd> 
<dt><b>-N</b></dt> 
<dd>Do not use ICC color conversions.  </dd>
</dl> <h2>INFO</h2>
<p>mutool info [options] file.pdf [pages]</p>
<p>The info command lists the resources used on each page in a PDF file. The default is to list all resource types, but if one or more flags are given, only the flagged types will be shown.</p>
<dl> 
<dt><b>-p password</b></dt> 
<dd>Use the specified password if the file is encrypted.</dd> 
<dt><b>-F</b></dt> 
<dd>List fonts.</dd> 
<dt><b>-I</b></dt> 
<dd>List images.</dd> 
<dt><b>-M</b></dt> 
<dd>List page dimensions.</dd> 
<dt><b>-S</b></dt> 
<dd>List shadings.</dd> 
<dt><b>-P</b></dt> 
<dd>List patterns.</dd> 
<dt><b>-X</b></dt> 
<dd>List form and postscript XObjects.</dd> 
<dt><b>-Z</b></dt> 
<dd>List ZUGFeRD info.</dd> 
<dt><b>pages</b></dt> 
<dd>Comma separated list of page numbers and ranges (for example: 1,5,10-15,20-N), where the character N denotes the last page. If no pages are specified, then all pages will be included.  </dd>
</dl> <h2>CREATE</h2>
<p>mutool create [-o output.pdf] [options] page1.txt [page2.txt ...]</p>
<p>The create command creates a new PDF file with the contents created from one or more input files containing graphics commands.</p>
<dl> 
<dt><b>-o output</b></dt> 
<dd>If no output file is specified, it will write the created PDF to &quot;out.pdf&quot; in the current directory.</dd> 
<dt><b>page.txt</b></dt> 
<dd>A page is created for each input file, with the contents of the file copied into the content stream. Special comments in the input files are parsed to define the page dimensions and font and image resources:</dd>
</dl>
<p>%%MediaBox 0 0 500 800 <br/> %%Rotate 90 <br/> %%Font Tm Times-Roman <br/> %%Font Fn0 path/to/font/file.ttf <br/> %%Image Im0 path/to/image.png</p>
<dl> 
<dt><b>-O options</b></dt> 
<dd>Comma separated list of format specific output options, see <i>OUTPUT OPTIONS</i> below.  </dd>
</dl> <h2>PAGES</h2>
<p>mutool pages [options] input.pdf [pages ...]</p>
<p>The pages command dumps information about the size and orientation of pages within the document.</p>
<dl> 
<dt><b>-p password</b></dt> 
<dd>Use the specified password if the file is encrypted.</dd> 
<dt><b>pages</b></dt> 
<dd>Comma separated list of page numbers and ranges (for example: 1,5,10-15,20-N), where the character N denotes the last page. If no pages are specified, then all pages will be included.  </dd>
</dl> <h2>POSTER</h2>
<p>mutool poster [options] input.pdf [output.pdf]</p>
<p>The poster command splits each page into tiles, and puts each tile on a page of its own. It's useful for printing a large page onto smaller pieces of paper that can then be glued together to create a large poster.</p>
<dl> 
<dt><b>-p password</b></dt> 
<dd>Use the specified password if the file is encrypted.</dd> 
<dt><b>-m margin</b></dt> 
<dd>Margin (overlap) between pages in points or percent.</dd> 
<dt><b>-x factor</b></dt> 
<dd>Split the page into this many horizontal pieces.</dd> 
<dt><b>-y factor</b></dt> 
<dd>Split the page into this many vertical pieces.</dd> 
<dt><b>-r</b></dt> 
<dd>Splits hoirzontally from right to left (default splits from left to right).</dd>
</dl>
<p>The output will have x times y number of pages for each input page.</p>
 <h2>SHOW</h2>
<p>mutool show [options] file.pdf [object numbers ...]</p>
<p>The show command will print the specified objects and streams to stdout. Streams are decoded and non-printable characters are represented with a period by default.</p>
<dl> 
<dt><b>-p password</b></dt> 
<dd>Use the specified password if the file is encrypted.</dd> 
<dt><b>-o file</b></dt> 
<dd>Write output to file instead of stdout.</dd> 
<dt><b>-b</b></dt> 
<dd>Print streams as binary data and omit the object header.</dd> 
<dt><b>-e</b></dt> 
<dd>Print streams in their original encoded (or compressed) form.</dd> 
<dt><b>-g</b></dt> 
<dd>Print each object on a single line, suitable for grep.</dd> 
<dt><b>-r</b></dt> 
<dd>Force repair before showing any objects.</dd>
</dl>
<p>Specify objects by number, or use one of the following special names:</p>
<dl> 
<dt><b>'xref'</b></dt> 
<dd>Print the cross reference table.</dd> 
<dt><b>'trailer'</b></dt> 
<dd>Print the trailer dictionary.</dd> 
<dt><b>'encrypt'</b></dt> 
<dd>Print the encryption dictionary.</dd> 
<dt><b>'pagetree'</b></dt> 
<dd>List the object numbers for every page.</dd> 
<dt><b>'grep'</b></dt> 
<dd>Print all the objects in the file in a compact one-line format suitable for piping to grep.</dd> 
<dt><b>'outline'</b></dt> 
<dd>Print the outline (table of contents).  </dd>
</dl> <h2>RUN</h2>
<p>mutool run script.js [arguments]</p>
<p>Executes a Javascript program which has access to most of the features of the MuPDF library. The command supports ECMAScript 5 syntax in strict mode. All of the MuPDF constructors and function live in the global object, and the command line arguments are accessible from the global argv object.</p>
<p>If invoke without any arguments, it will drop you into an interactive REPL (read-eval-print-loop). On the interactive prompt, if you prefix a line with an equal character it will automatically print the results of the line.</p>
<p>See the MuPDF documentation for details about the Javascript interfaces.</p>
 <h2>CONVERT</h2>
<p>mutool convert [options] file [pages]</p>
<p>The convert command is used to convert a file from one format to another.</p>
<dl> 
<dt><b>-p password</b></dt> 
<dd>Use the specified password if the file is encrypted.</dd> 
<dt><b>-b box</b></dt> 
<dd>Use name page box (`MediaBox`, `CropBox`, `BleedBox`, `TrimBox`, or `ArtBox`), see :ref:`defined boxes&lt;mutool_trim_defined_boxes&gt;`.</dd> 
<dt><b>-A bits</b></dt> 
<dd>Specify how many bits of anti-aliasing to use. The default is 8.</dd> 
<dt><b>-W width</b></dt> 
<dd>Page width in points for EPUB layout.</dd> 
<dt><b>-H height</b></dt> 
<dd>Page height in points for EPUB layout.</dd> 
<dt><b>-S size</b></dt> 
<dd>Font size in points for EPUB layout.</dd> 
<dt><b>-U filename</b></dt> 
<dd>User CSS stylesheet for EPUB layout.</dd> 
<dt><b>-o output</b></dt> 
<dd>The output format is inferred from the output filename. Embed %d in the name to indicate the page number (for example: &quot;page%d.png&quot;). Printf modifiers are supported, for example &quot;%03d&quot;. If no output is specified, the output will go to stdout.</dd> 
<dt><b>-F format</b></dt> 
<dd>Enforce a specific output format. Only necessary when outputting to stdout since normally the output filename is used to infer the output format.</dd> 
<dt><b>-O options</b></dt> 
<dd>Comma separated list of format specific output options, see <i>OUTPUT OPTIONS</i> below.  </dd>
</dl> <h2>MERGE</h2>
<p>mutool merge [options] file1 [pages] file2 [pages] ...</p>
<p>The merge command is used to pick out pages from two or more files and merge them in order into a new PDF output file.</p>
<dl> 
<dt><b>-o output</b></dt> 
<dd>The output filename.</dd> 
<dt><b>-O options</b></dt> 
<dd>Comma separated list of format specific output options, see <i>OUTPUT OPTIONS</i> below.  </dd>
</dl> <h2>BAKE</h2>
<p>mutool bake [options] input.pdf [output.pdf]</p>
<p>Normally annotations and form field widgets are separate content streams that get drawn on top of the page contents. This command bakes annotations and/or widgets into the page contents, making them inseparable. After baking in annotations and widgets they are just visual representaitons of what the original annotation/widget looked like, their properties can no longer be edited since they no longer exist as proper annotation/widgets.</p>
<dl> 
<dt><b>-A</b></dt> 
<dd>Do not bake in annotations.</dd> 
<dt><b>-F</b></dt> 
<dd>Do not bake in form field widgets.</dd> 
<dt><b>-O options</b></dt> 
<dd>A comma separated list of PDF options. See <i>OUTPUT OPTIONS</i> below.  </dd>
</dl> <h2>RECOLOR</h2>
<p>mutool recolor [options] input.pdf</p>
<p>Change the color space used in a PDF to a desired one. This command can, for example, change a color PDF to be grayscale.</p>
<dl> 
<dt><b>-c colorspace</b></dt> 
<dd>Desired output colorspace, choose one of <b>gray</b> (default), <b>rgb</b>, or <b>cmyk</b>.</dd> 
<dt><b>-r</b></dt> 
<dd>Remove any output intents.</dd> 
<dt><b>-o filename</b></dt> 
<dd>The output filename.  </dd>
</dl> <h2>TRACE</h2>
<p>mutool trace [options] file1 [pages] file2 [pages] ...</p>
<p>Prints a trace of device calls needed to render the desired pages from the given document.</p>
<dl> 
<dt><b>-p password</b></dt> 
<dd>Use the specified password if the file is encrypted.</dd> 
<dt><b>-W width</b></dt> 
<dd>Page width in points for EPUB layout.</dd> 
<dt><b>-H height</b></dt> 
<dd>Page height in points for EPUB layout.</dd> 
<dt><b>-S size</b></dt> 
<dd>Font size in points for EPUB layout.</dd> 
<dt><b>-U filename</b></dt> 
<dd>User CSS stylesheet for EPUB layout.</dd> 
<dt><b>-X</b></dt> 
<dd>Disable document styles for EPUB layout.</dd> 
<dt><b>-d</b></dt> 
<dd>Enable use of display lists. <b>pages</b> Comma separated list of page numbers and ranges (for example: 1,5,10-15,20-N), where the character N denotes the last page. If no pages are specified, then all pages will be rendered.  </dd>
</dl> <h2>TRIM</h2>
<p>mutool trim [options] input.pdf</p>
<p>Makes a modified version of a PDF with content that falls inside (or outside) of the given box removed.</p>
<dl> 
<dt><b>-b box</b></dt> 
<dd>Which box to trim to, either one of: <b>MediaBox</b> (default) <b>CropBox</b> <b>BleedBox</b> <b>TrimBox</b>, or <b>ArtBox</b>.</dd> 
<dt><b>-f</b></dt> 
<dd>Fallback to mediabox if specified box not available.</dd> 
<dt><b>-m all</b></dt> 
<dd>Add same margins to all sides of the box, where <b>all</b> is positive for inwards, negative for outwards.</dd> 
<dt><b>-m vertical,horizontal</b></dt> 
<dd>Add specific margins for vertical and horizontal sides of the box, where <b>vertical</b> and <b>horizonal</b> are positive for inwards, negative for outwards.</dd> 
<dt><b>-m top,right,bottom,left</b></dt> 
<dd>Add specific margins for top, right, bottom and left sides of the box, where <b>top</b>, <b>right</b>, <b>bottom</b>, and <b>left</b> each are positive for inwards, negative for outwards.</dd> 
<dt><b>-e</b></dt> 
<dd>Exclude contents of box rather than include them.</dd> 
<dt><b>-o filename</b></dt> 
<dd>The output filename.  </dd>
</dl> <h2>SIGN</h2>
<p>mutool sign [options] input.pdf [signature object number]</p>
<p>Reads a PDF file and prints infromation about each signature field object. With suitable options all or specified signatures can be verified, cleared or signed.</p>
<dl> 
<dt><b>-p password</b></dt> 
<dd>Use the specified password if the file is encrypted.</dd> 
<dt><b>-v</b></dt> 
<dd>Verify all signatures, or only the specified signature.</dd> 
<dt><b>-c</b></dt> 
<dd>Clear all signatures, or only the specified signature.</dd> 
<dt><b>-s certificate-filename</b></dt> 
<dd>Read a certificate from the given filename and use it to sign all, or just the specified signature.</dd> 
<dt><b>-P certificate-password</b></dt> 
<dd>Use the specified password when opening the certificate.</dd> 
<dt><b>-o filename</b></dt> 
<dd>The output filename. <b>signature object numbers</b> A list of PDF object number for signatures to verify/clear/sign. If no such object numbers are given, all signatures will be processed.  </dd>
</dl> <h2>AUDIT</h2>
<p>mutool audit [options] file1.pdf file2.pdf ...</p>
<p>Outputs a report of operator and space usage for each given PDF file.</p>
<dl> 
<dt><b>-o filename</b></dt> 
<dd>The output filename for the report.  </dd>
</dl> <h2>OUTPUT OPTIONS</h2>
<p>Configuring output is done by a comma separated list of output options.</p>

<dl> 
<dt><b>Raster format options</b></dt> 
<dd>These apply to output formats: cbz, png, pnm, pgm, ppm, pam, pbm, pkm.</dd>
<dd><b>rotate=N</b> <br/> Rotate rendered pagess N degrees counterclockwise.</dd> 
 
<dd><b>resoution=N</b> <br/> Set both X and Y resolution in pixels per inch.</dd> 
 
<dd><b>x-resolution=N</b> <br/> Set X resolution of rendred pages in pixels per inch.</dd> 
 
<dd><b>y-resolution=N</b> <br/> Set Y resolution of rendred pages in pixels per inch.</dd> 
 
<dd><b>width=N</b> <br/> Render pages to fit N pixels wide (ignore resolution option).</dd> 
 
<dd><b>height=N</b> <br/> Render pages to fit N pixels tall (ignore resolution option).</dd> 
 
<dd><b>colorspace=(<b>gray</b>|<b>rgb</b>|<b>cmyk</b>)</b> <br/> Render pages using the specified colorspace.</dd> 
 
<dd><b>alpha</b> Render pages with alpha channel and transparent background.</dd> 
 
<dd><b>graphics=(<b>aaN</b>|<b>cop</b>|<b>app</b>)</b> <br/> <b>text=(<b>aaN</b>|<b>cop</b>|<b>app</b>)</b> <br/> Set the rasterizer to use for graphics or text respectively: <br/> <b>aaN</b> <br/> Antialias with N bits (0 to 8). <br/> <b>cop</b> <br/> Center of pixel. <br/> <b>app</b> <br/> Any part of pixel.</dd></dl>
<dl> 
<dt><b>PDF options</b></dt> 

<dd><b>decompress</b> <br/> Decompress all streams (except compress-fonts/images).</dd> 
 
<dd><b>compress=(<b>yes</b>|<b>flate</b>|<b>brotli</b>)</b> <br/> Compress all streams, if no value is given, or the value is <b>yes</b> the default is to use flate.</dd> 
 
<dd><b>compress-fonts</b> <br/> Compress object stream for embedded fonts.</dd> 
 
<dd><b>compress-images</b> <br/> Compress object streams for images.</dd> 
 
<dd><b>compress-effort=(<b>0</b>|<b>PERCENTAGE</b>)</b> <br/> Effort spent compressing, 0 is default, otherwise percentage of max effort.</dd> 
 
<dd><b>ascii</b> <br/> Encode object streams using ASCII hex encoding.</dd> 
 
<dd><b>pretty</b> <br/> Pretty-print objects with indentation.</dd> 
 
<dd><b>labels</b> <br/> Print object labels.</dd> 
 
<dd><b>linearize</b> <br/> Optimize document for progressive loading in viewers ( no longer supported!).</dd> 
 
<dd><b>clean</b> <br/> Pretty-print graphics commands in content streams.</dd> 
 
<dd><b>sanitize</b> <br/> Clean up graphics command in content streams.</dd> 
 
<dd><b>garbage</b> <br/> Garbage collect unused objects.</dd> 
 
<dd><b>garbage=compact</b> <br/> Garbage collect unused object, and compact cross reference table.</dd> 
 
<dd><b>garbage=deduplicate</b> <br/> Garbage collect unused objects, compact cross reference table, and recombine duplicate objects.</dd> 
 
<dd><b>incremental</b> <br/> Write changes as incremental update.</dd> 
 
<dd><b>objstms</b> <br/> Use object streams and cross reference streams.</dd> 
 
<dd><b>appearance=(<b>yes</b>|<b>all</b>)</b> <br/> Synthesize just missing, or all, annotation/widget apperance streams.</dd> 
 
<dd><b>continue-on-error</b> <br/> Continue saving the document even if there is an error.</dd> 
 
<dd><b>decrypt</b> <br/> Write unencrypted document.</dd> 
 
<dd><b>encrypt=(<b>none</b>|<b>keep</b>|<b>rc4-40</b>|<b>rc4-128</b>|<b>aes-128</b>|<b>aes-256</b>)</b> <br/> Write encrypted document using specified encryption method.</dd> 
 
<dd><b>permissions=NUMBER</b> <br/> Document permissions to grant when encrypting.</dd> 
 
<dd><b>user-password=PASSWORD</b> <br/> Password required to read document.</dd> 
 
<dd><b>owner-password=PASSWORD</b> <br/> Password required to edit document.</dd> 
 
<dd><b>regenerate-id=no</b> <br/> Regenerate document id (default yes).</dd></dl>
<dl> 
<dt><b>Text format options</b></dt> 
<dd>These apply to formats: html, xhtml, text stext.</dd>
<dd><b>preserve-images</b> <br/> Keep imagess in output.</dd> 
 
<dd><b>preserve-ligatures</b> <br/> Do not expand ligature into constituent characters.</dd> 
 
<dd><b>preserve-spans</b> <br/> Do not merge spans on the same line.</dd> 
 
<dd><b>preserve-whitespace</b> <br/> Do not convert all whitespace into space characters.</dd> 
 
<dd><b>inhibit-spaces</b> <br/> Do not add spaces between gaps in the text.</dd> 
 
<dd><b>paragraph-break</b> <br/> Break blocks at paragraph boundaries.</dd> 
 
<dd><b>dehyphenate</b> <br/> Attempts to join up hyphenated words.</dd> 
 
<dd><b>ignore-actualtext</b> <br/> Do not apply ActualText replacements.</dd> 
 
<dd><b>use-cid-for-unknown-unicode</b> <br/> Use character code if unicode mapping fails.</dd> 
 
<dd><b>use-gid-for-unknown-unicode</b> <br/> Use glyph index if unicode mapping fails.</dd> 
 
<dd><b>accurate-bboxes</b> <br/> Calculate bboxes from the outlines.</dd> 
 
<dd><b>accurate-ascenders</b> <br/> Calculate ascender/descender from font glyphs.</dd> 
 
<dd><b>accurate-side-bearings</b> <br/> Expand character bboxes to completely include width of glyphs.</dd> 
 
<dd><b>collect-styles</b> <br/> Attempt to detect text features (fake bold, strikeout, underlined, etc.)</dd> 
 
<dd><b>clip</b> <br/> Do not include text that is completely clipped.</dd> 
 
<dd><b>clip-rect=x0:y0:x1:y1</b> <br/> Specify clipping rectangle within which to collect content.</dd> 
 
<dd><b>structured</b> <br/> Collect structure markup.</dd> 
 
<dd><b>vectors</b> <br/> Include vector bboxes in output.</dd> 
 
<dd><b>segment</b> <br/> Attempt to segment the page.</dd> 
 
<dd><b>table-hunt</b> <br/> Hunt for tables within a (segmented) page.</dd></dl>
<dl> 
<dt><b>PCL options</b></dt> 

<dd><b>colorspace=(<b>mono</b>|<b>rgb</b>)</b> <br/> Render 1-bit black and white or a full color page.</dd> 
 
<dd><b>preset=(<b>generic</b>|<b>ljet4</b>|<b>dj500</b>|<b>fs600</b>|<b>lj</b>|<b>lj2</b>|<b>lj3</b>|<b>lj4</b>|<b>lj4pl</b>|<b>lj4d</b>|<b>lp2563b</b>|<b>oce9050</b>)</b> <br/> Render 1-bit black and white or a full color page.</dd> 
 
<dd><b>spacing=(<b>0</b>|<b>1</b>|<b>2</b>|<b>3</b>)</b> <br/> Set vertical spacing to none, PCL 3 (&lt;ESC&gt;*p+&lt;n&gt;Y), PCL 5 (&lt;ESC&gt;*b&lt;n&gt;Y), or PCL 6 (&lt;ESC&gt;*b&lt;n&gt;Y and clear seed row).</dd> 
 
<dd><b>mode2</b> <br/> Enable mode 2 graphics compression.</dd> 
 
<dd><b>mode3</b> <br/> Enable mode 3 graphics compression.</dd> 
 
<dd><b>eog_reset</b> <br/> End of graphics (&lt;ESC&gt;+rB) resets all parameters.</dd> 
 
<dd><b>has_duplex</b> <br/> Duplex supported (&lt;ESC&gt;&amp;l&lt;duplex&gt;S).</dd> 
 
<dd><b>has_papersize</b> <br/> Papersize setting supported (&lt;ESC&gt;&amp;l&lt;sizecode&gt;A).</dd> 
 
<dd><b>has_copies</b> <br/> Number of copies supported (&lt;ESC&gt;&amp;l&lt;copies&gt;X).</dd> 
 
<dd><b>is_ljet4pjl</b> <br/> Disable/enable HP 4PJL model-specific output.</dd> 
 
<dd><b>is_oce9050</b> <br/> Disable/enable Oce 9050 models-specific output.</dd></dl>
<dl> 
<dt><b>PCLm options</b></dt> 

<dd><b>compression=(<b>none</b>|<b>flate</b>)</b> <br/> No compression (default), or enable flate compression.</dd> 
 
<dd><b>strip-height=N</b> <br/> Strip height (default 16).</dd></dl>
<dl> 
<dt><b>PWG options</b></dt> 

<dd><b>media_class=&lt;string&gt;</b> <br/> Set the media_class field.</dd> 
 
<dd><b>media_color=&lt;string&gt;</b> <br/> Set the media_color field.</dd> 
 
<dd><b>media_type=&lt;string&gt;</b> <br/> Set the media_type field.</dd> 
 
<dd><b>output_type=&lt;string&gt;</b> <br/> Set the output_type field.</dd> 
 
<dd><b>rendering_intent=&lt;string&gt;</b> <br/> Set the rendering_intent field.</dd> 
 
<dd><b>page_size_name=&lt;string&gt;</b> <br/> Set the page_size_name field.</dd> 
 
<dd><b>advance_distance=&lt;int&gt;</b> <br/> Set the advance_distance field.</dd> 
 
<dd><b>advance_media=&lt;int&gt;</b> <br/> Set the advance_media field.</dd> 
 
<dd><b>collate=&lt;int&gt;</b> <br/> Set the collate field.</dd> 
 
<dd><b>cut_media=&lt;int&gt;</b> <br/> Set the cut_media field.</dd> 
 
<dd><b>duplex=&lt;int&gt;</b> <br/> Set the duplex field.</dd> 
 
<dd><b>insert_sheet=&lt;int&gt;</b> <br/> Set the insert_sheet field.</dd> 
 
<dd><b>jog=&lt;int&gt;</b> <br/> Set the jog field.</dd> 
 
<dd><b>leading_edge=&lt;int&gt;</b> <br/> Set the leading_edge field.</dd> 
 
<dd><b>manual_feed=&lt;int&gt;</b> <br/> Set the manual_feed field.</dd> 
 
<dd><b>media_position=&lt;int&gt;</b> <br/> Set the media_position field.</dd> 
 
<dd><b>media_weight=&lt;int&gt;</b> <br/> Set the media_weight field.</dd> 
 
<dd><b>mirror_print=&lt;int&gt;</b> <br/> Set the mirror_print field.</dd> 
 
<dd><b>negative_print=&lt;int&gt;</b> <br/> Set the negative_print field.</dd> 
 
<dd><b>num_copies=&lt;int&gt;</b> <br/> Set the num_copies field.</dd> 
 
<dd><b>orientation=&lt;int&gt;</b> <br/> Set the orientation field.</dd> 
 
<dd><b>output_face_up=&lt;int&gt;</b> <br/> Set the output_face_up field.</dd> 
 
<dd><b>page_size_x=&lt;int&gt;</b> <br/> Set the page_size_x field.</dd> 
 
<dd><b>page_size_y=&lt;int&gt;</b> <br/> Set the page_size_y field.</dd> 
 
<dd><b>separations=&lt;int&gt;</b> <br/> Set the separations field.</dd> 
 
<dd><b>tray_switch=&lt;int&gt;</b> <br/> Set the tray_switch field.</dd> 
 
<dd><b>tumble=&lt;int&gt;</b> <br/> Set the tumble field.</dd> 
 
<dd><b>media_type_num=&lt;int&gt;</b> <br/> Set the media_type_num field.</dd> 
 
<dd><b>compression=&lt;int&gt;</b> <br/> Set the compression field.</dd> 
 
<dd><b>row_count=&lt;int&gt;</b> <br/> Set the row_count field.</dd> 
 
<dd><b>row_feed=&lt;int&gt;</b> <br/> Set the row_feed field.</dd> 
 
<dd><b>row_step=&lt;int&gt;</b> <br/> Set the row_step field.</dd></dl>
<dl> 
<dt><b>SVG options</b></dt> 

<dd><b>text=text</b> <br/> Emit text as &lt;text&gt; elements (inaccurate fonts).</dd> 
 
<dd><b>text=path</b> <br/> Emit text as &lt;path&gt; elements (accurate fonts).</dd> 
 
<dd><b>no-reuse-images</b> <br/> Do not reuse image using &lt;symbol&gt; definitions.</dd></dl> <h2>EXIT STATUS</h2>
<p>The exit status is 0 upon successful execution and non-zero upon error.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mupdf/">mupdf</a></b>(1),</p>
 <h2>AUTHOR</h2>
<p>MuPDF is Copyright 2004-2025 Artifex Software, Inc.</p>

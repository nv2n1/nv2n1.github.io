---

title: "a2ping(1)"
name: "a2ping"
section: "1"
letter: "a"
url: "/docs/linux/man/1-a2ping/"
description: "a2ping.pl – convert between PS, EPS and PDF and other page description formats"
---

<p>a2ping.pl -- convert between PS, EPS and PDF and other page description formats</p> <h2>SYNOPSIS</h2>
<pre><code>a2ping.pl [--]help
a2ping.pl [--]doc
a2ping.pl [options] &lt;inputfile&gt; [[outformat:] outputfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>a2ping</b> is a UNIX command line utility written in Perl that converts many raster image and vector graphics formats to EPS or PDF and other page description formats. Accepted input file formats are: PS (PostScript), EPS, PDF, PNG, JPEG, TIFF, PNM, BMP, GIF, LBM, XPM, PCX, TGA. Accepted output formats are: EPS, PCL5, PDF, PDF1, PBM, PGM, PPM, PS, markedEPS, markedPS, PNG, XWD, BMP, TIFF, JPEG, GIF, XPM. <b>a2ping</b> delegates the low-level work to Ghostscript (GS), <b>pdftops</b> and <b>sam2p</b>. <b>a2ping</b> fixes many glitches during the EPS to EPS conversion, so its output is often more compatible and better embeddable than its input.</p>
<p>Without the &quot;--below&quot; option, it is guarenteed to start at the 0,0 coordinate. &quot;--below&quot;, &quot;--hires&quot; and &quot;-v&quot; are recommended options.</p>
<p>The page size is set exactly corresponding to the BoundingBox. This means that when Ghostscript renders it, the result needs no cropping, and the PDF MediaBox is correct.</p>
<p>If the bounding box is not right, of course, you have problems. If you feed crap in, you get crap. But you can supply the <b>--bboxfrom=compute-gs</b> option to make GS recompute the bounding box.</p>
<p>The name of the input file doesn't matter -- <b>a2ping</b> detects the file format based on the first few bytes of the file. The name of the output file matters if <i>outformat</i> is missing from the command line: then the extension of the output file determines the FileFormat (<i>outformat</i>).</p> <h2>EXTERNAL PROGRAMS</h2>
<p>The internal file format of <b>a2ping.pl</b> is PS/EPS. Everything read is first converted to PS or EPS, then processed by <b>a2ping.pl</b>, then converted to the output format.</p>
<p>To analyse the bounding box and other properties of non-EPS PS files (and EPS files with option <b>--bboxfrom</b> other than <b>=guess</b>), GS is used. Converting PS to EPS involves this analysis.</p>
<p>To write PDF files, GS is used.</p>
<p>To read PDF files, <b>pdftops</b> from the <b>xpdf</b> package is used.</p>
<p>Sampled input formats are PNG, JPEG, TIFF, PNM, BMP, GIF, LBM, XPM, PCX and TGA. To read sampled input formats, <b>sam2p</b> is used. <b>sam2p</b> is a raster image converter written in C++ by the author of <b>a2ping.pl</b>.</p>
<p>Extra output formats are PNG, XWD, BMP, TIFF, JPEG, GIF and XPM. To write extra output formats, <b>sam2p</b> and GS are used.</p>
<p>PNM output formats are PGM, PGM and PPM. To write PNM output formats, GS is used.</p> <h2>OPTIONS</h2> <h3>General Options</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a summary of the usage</dd> 
<dt><b>--doc</b></dt> 
<dd>Show the man page</dd> 
<dt><b>-v</b>, <b>--(no)verbose</b></dt> 
<dd>Show progress and debug messages (default: no)</dd>
</dl> <h3>Options for the Bounding box</h3>
<dl> 
<dt><b>--(no)hires</b></dt> 
<dd>Use HiResBoundingBox in the input file, if present (default: yes)</dd> 
<dt><b>--(no)exact</b></dt> 
<dd>Use ExactBoundingBox in the input file, if present (default: no)</dd> 
<dt><b>--(no)keepoldmediabox</b></dt> 
<dd>keep only old, [0 0]-based MediaBox in PDF (default: no)</dd> 
<dt><b>--bboxfrom=</b><i>adsc|compute-gs|guess|pagesize</i></dt> 
<dd>Method for determining the BoundingBox (default: guess)</dd> 
<dt><b>--(no)below</b></dt> 
<dd>Allow page content below and left of the origin (default: no)</dd>
</dl> <h3>Options for graphics and fonts</h3>
<dl> 
<dt><b>--(no)compress</b></dt> 
<dd>use compression (default: best)</dd> 
<dt><b>--(no)antialias</b></dt> 
<dd>render shades at outlines. Possible values: (=<i>scale3yes</i> =<i>no</i> =<i>yes</i>) (default: scale3no)</dd> 
<dt><b>--(no)lossy</b></dt> 
<dd>allow lossy image filters (EPS-&gt;PDF) (default: yes)</dd> 
<dt><b>--papersize=</b><i>unchanged|force-unknown|600bpx5cm</i></dt> 
<dd>(default: default) (bp)</dd> 
<dt><b>--threshold=</b></dt> 
<dd>min color for 1 in 8-&gt;1 bit conv (default: 128)</dd>
</dl> <h3>Options for debugging and changing internals</h3>
<dl> 
<dt><b>--(no)tmpunlink</b></dt> 
<dd>Unlink temporary files (default: yes). Use <b>--notmpunklink</b> if you want to inspect intermediate files.</dd> 
<dt><b>--gs-cmd=</b><i>path</i></dt> 
<dd>path to Ghostscript program (default: gs or gswin32c)</dd> 
<dt><b>--gs-ccmd=</b><i>path</i></dt> 
<dd>path to Ghostscript for BoundingBox calculation (default: gs or gswin32c)</dd> 
<dt><b>--gsextra=</b><i>GS_ARGS</i></dt> 
<dd>Pass extra arguments to gs</dd> 
<dt><b>--extra=</b></dt> 
<dd>Pass extra arguments to external program (i.e pdftops)</dd>
</dl> <h2>TIPS AND TRICKS</h2>
<ul> <li>If your EPS contains a wrong bounding box, you can fix it by running &quot;a2ping.pl -v --bboxfrom=compute-gs thefile.eps --&quot;</li> <li>You can specify <b>-</b> as <i>inputfile</i> to get stdin and as <i>outputfile</i> to get stdout. This works even for PDF files (which must be seekable), because <b>a2ping</b> copies them to a temporary file automatically.</li> <li>If <i>inputfile</i> and <i>outputfile</i> are the same, <b>a2ping</b> copies the <i>inputfile</i> to a temporary location first. However, this usage is recommended only if there is a backup of the file to be restored in case <b>a2ping</b> doesn't produce the desired result.</li> <li>If you specify <b>--</b> as <i>outputfile</i>, it will be the same as <i>inputfile</i>.</li> <li><b>a2ping</b> respects <b>--Duplex</b> for FileFormat PCL5, even though GS doesn't.</li> <li>If you have an incompatible PS that GS can read but your printer cannot print, just run &quot;a2ping.pl foo.ps PDF: - | a2ping.pl - PS: foo.ps&quot;</li> <li>If you have a PS coming from Win32 (often with extension &quot;.prn&quot;), run it through <b>a2ping</b>. It will remove the resolution changes and the progress text printed to the terminal (which confuses <b><a href="/docs/linux/man/1-gv/">gv</a></b>(1) and makes some filters in the print queue emit incorrect output).</li> <li><b>a2ping</b> does antialiasing (<b>--antialias=scale3no</b>) of glyphs and curves when emitting a sampled image (FileFormats such as PGM and PPM). This improves readability of the glyphs. <b>=yes</b> instructs GS to do internal antialiasing, but it usually doesn't improve much. <b>=scale3no</b> turns off GS internal antialiasing, but makes it render everything 3x3 as big, and then scales it back down. <b>=scale3no</b> turns on both 3x3 scaling and GS internal antialiasing, which results in thicker lines and worse quality in general.</li> <li>When creating a PBM file, antialiasing usually doesn't improve the quality, so it is switched off by default. But if you set <b>--antialias=scale3no</b> or <b>--antialias=scale3yes</b>, GS will render a PGM file, and the value of <b>--threshold</b> determines the minimum intensity for white in the final PBM.</li> <li>If you need a bigger sampled output file, specify a larger <b>--Resolution</b>. The default is <b>--Resolution=72</b>. If your sampled output file is going to be really big, you should specify <b>--AntiAlias=yes</b> instead of the default <b>--AntiAlias=scale3no</b> to speed up conversion.</li> <li>To make sure fonts are included in a PDF file generated from eps, use <b>--gsextra='-dEmbedAllFonts=true -dPDFSETTINGS=/printer'</b>.</li>
</ul> <h2>MISC</h2>
<ul> <li>Doesn't depend on the filename or extension of the input file.</li> <li>Conversion from EPS to PDF: fixes glitches etc., calls gs -sDEVICE=pdfwrite</li> <li>Conversion from EPS to EPS: fixes various glitches, moves (llx,lly) to (0,0), removes binary junk from the beginning of the EPS etc.</li> <li>Conversion from PDF to PDF: keeps the file intact</li> <li>Conversion from PDF to EPS: calls pdftops -eps (of the xpdf package)</li> <li>Conversion from PS to EPS: keeps 1st page only, removes setpagedevice etc.</li>
</ul> <h2>AUTHORS</h2>
<p>The author of <b>a2ping</b> is Peter Szabo &lt;<i>pts@fazekas.hu</i>&gt;.</p>
<p><b>a2ping</b> is inspired by and historically based on the <b>epstopdf</b> Perl script modified by Thomas Esser, Sept. 1998, but his modifications have been removed from <b>a2ping</b>, and also <b>a2ping</b> and <b>epstopdf</b> do not share common code anymore. <b>epstopdf</b> is written by Sebastian Rahtz, for Elsevier Science. <b>epstopdf</b> contained extra tricks from Hans Hagen's texutil.</p>
<p><b>a2ping</b> contains contributions from several people, see the file <i>HISTORY.txt</i> for details. Thank you all for contributing!</p>

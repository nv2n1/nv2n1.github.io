---
title: "TIFFSetDirectory(3)"
name: "tiffsetdirectory"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffsetdirectory/"
description: "TIFFSetDirectory – set the current directory for an open TIFF file"
---

<p>TIFFSetDirectory – set the current directory for an open TIFF file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>int TIFFSetDirectory(TIFF *tif, tdir_t dirnum)</b></dt> 

</dl><dl> 
<dt><b>int TIFFSetSubDirectory(TIFF *tif, uint64_t diroff)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>TIFFSetDirectory()</b> changes the current directory and reads its contents with <b>TIFFReadDirectory()</b>. The parameter <i>dirnum</i> specifies the subfile/directory as an integer number, with the first directory numbered zero. <b>TIFFSetDirectory()</b> only works with main-IFD chains because always starts with the first main-IFD and thus is able to reset the SubIFD reading chain to the main-IFD chain.</p>
<p><b>TIFFSetSubDirectory()</b> acts like <b>TIFFSetDirectory()</b>, except the directory is specified as a file offset instead of an index; this is required for accessing subdirectories linked through a <b>SubIFD</b> tag. (see MultiPage SubIFD)</p>
<p>Directory query functions <b>TIFFCurrentDirectory()</b>, <b>TIFFCurrentDirOffset()</b>, <b>TIFFLastDirectory()</b> and <b>TIFFNumberOfDirectories()</b> retrieve information about directories in an open TIFF file. Be aware that until a directory is not written to file AND read back, the query functions won't retrieve the correct information!</p> <h2>RETURN VALUES</h2>
<p>On successful return 1 is returned. Otherwise, 0 is returned if <i>dirnum</i> or <i>diroff</i> specifies a non-existent directory, or if an error was encountered while reading the directory's contents.</p> <h2>DIAGNOSTICS</h2>
<p>All error messages are directed to the <b>TIFFErrorExtR()</b> routine.</p>
<p><b>&quot;%s: Error fetching directory count&quot;</b>:</p> <p>An error was encountered while reading the &quot;directory count&quot; field.</p><p><b>&quot;%s: Error fetching directory link&quot;</b>:</p> <p>An error was encountered while reading the &quot;link value&quot; that points to the next directory in a file.</p><h2>SEE ALSO</h2>
<p>TIFFquery (3tiff), TIFFOpen (3tiff), TIFFCreateDirectory (3tiff), TIFFCustomDirectory (3tiff), TIFFWriteDirectory (3tiff), TIFFReadDirectory (3tiff), Multi Page / Multi Image TIFF, libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>

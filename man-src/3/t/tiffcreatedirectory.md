---
title: "TIFFCreateDirectory(3)"
name: "tiffcreatedirectory"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffcreatedirectory/"
description: "TIFFCreateDirectory – routines to create a directory and retrieve information about directories"
---

<p>TIFFCreateDirectory – routines to create a directory and retrieve information about directories</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>int TIFFCreateDirectory(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>int TIFFFreeDirectory(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>int TIFFUnlinkDirectory(TIFF *tif, tdir_t dirn)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>The following routines create or release a directory.</p>
<p><b>TIFFCreateDirectory()</b> setup for a directory in a open TIFF file. The newly created directory will not exist on the file till <b>TIFFWriteDirectory()</b>, <b>TIFFCheckpointDirectory()</b>, <b>TIFFFlush()</b> or <b>TIFFClose()</b> is called. <b>TIFFWriteDirectory()</b> also creates a new directory, frees the <b>*tif</b> structure and sets up a new one.</p>
<p><b>TIFFFreeDirectory()</b> releases allocated storage associated with a directory, especially custom-fields. However, the main part of the directory is not touched. Routine <b>TIFFCleanup()</b> calls <b>TIFFFreeDirectory()</b> to release the directory part of the <i>tif</i> structure.</p>
<p><b>TIFFUnlinkDirectory()</b> unlink the specified directory from the directory chain. The parameter <i>dirn</i> specifies the subfile/directory as an integer number, with the first directory numbered one (1). This is different to <b>TIFFSetDirectory()</b> or <b>TIFFCurrentDirectory()</b> where the first directory starts with zero (0).</p>
<p>Directory query functions <b>TIFFCurrentDirectory()</b>, <b>TIFFCurrentDirOffset()</b>, <b>TIFFLastDirectory()</b> and <b>TIFFNumberOfDirectories()</b> retrieve information about directories in an open TIFF file. Be aware that until a directory is not written to file AND read back, the query functions won't retrieve the correct information!</p> <h2>NOTES</h2>
<p>Be aware:</p> <ul> <li>that until a directory is not written to file AND read back, the query functions won't retrieve the correct information!</li> <li>that the newly created directory will not exist on the file till <b>TIFFWriteDirectory()</b>, <b>TIFFCheckpointDirectory()</b>, <b>TIFFFlush()</b> or <b>TIFFClose()</b> has been called.</li> <li>that <b>TIFFCreateDirectory()</b> and <b>TIFFWriteDirectory()</b> create a new directory, free the <b>*tif</b> structure and set up a new one.</li> <li>that unlike <b>TIFFWriteDirectory()</b>, <b>TIFFCheckpointDirectory()</b> does not free up the directory data structures in memory.</li>
</ul><p>After <b>libtiff</b> version 4.6.0 <b>TIFFCreateDirectory()</b> also releases the directory part of the <i>tif</i> structure by calling <b>TIFFFreeDirectory()</b>, which should have been called by the user application before creating a new directory.</p> <h2>DIAGNOSTICS</h2>
<p>All error messages are directed to the <b>TIFFErrorExtR()</b> routine. Likewise, warning messages are directed to the <b>TIFFWarningExtR()</b> routine.</p> <h2>SEE ALSO</h2>
<p>libtiff (3tiff), TIFFCustomDirectory (3tiff), TIFFquery (3tiff), TIFFSetDirectory (3tiff), TIFFWriteDirectory (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>

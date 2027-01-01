---
title: "TIFFWriteDirectory(3)"
name: "tiffwritedirectory"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffwritedirectory/"
description: "TIFFWriteDirectory – write the current directory in an open TIFF file"
---

<p>TIFFWriteDirectory – write the current directory in an open TIFF file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>int TIFFWriteDirectory(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>int TIFFRewriteDirectory(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>int TIFFCheckpointDirectory(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>void TIFFSetWriteOffset(TIFF *tif, toff_t off)</b></dt> 

</dl><dl> 
<dt><b>int TIFFWriteCheck(TIFF *tif, int tiles, const char *module)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>TIFFWriteDirectory()</b> will write the contents of the current directory (IFD) to the file and setup to create a new directory (IFD) using <b>TIFFCreateDirectory()</b>. Applications only need to call <b>TIFFWriteDirectory()</b> when writing multiple subfiles (images) to a single TIFF file. This is called &quot;multi-page TIFF&quot; or &quot;multi-image TIFF&quot; (see Multi Page / Multi Image TIFF). <b>TIFFWriteDirectory()</b> is automatically called by <b>TIFFClose()</b> and <b>TIFFFlush()</b> to write a modified directory if the file is open for writing.</p>
<p>The <b>TIFFRewriteDirectory()</b> function operates similarly to <b>TIFFWriteDirectory()</b>, but can be called with directories previously read or written that already have an established location in the file. It will rewrite the directory, but instead of placing it at its old location (as <b>TIFFWriteDirectory()</b> would, if the size of the directory has not grown) it will place them at the end of the file, correcting the pointer from the preceding directory or file header to point to it's new location. This is particularly important in cases where the size of the directory and pointed to data has grown, so it won't fit in the space available at the old location.</p>
<p>The <b>TIFFCheckpointDirectory()</b> writes the current state of the tiff directory into the file to make what is currently in the file readable. Unlike <b>TIFFWriteDirectory()</b>, <b>TIFFCheckpointDirectory()</b> does not free up the directory data structures in memory, so they can be updated (as strips/tiles are written) and written again. Reading such a partial file you will at worst get a tiff read error for the first strip/tile encountered that is incomplete, but you will at least get all the valid data in the file before that. When the file is complete, just use <b>TIFFWriteDirectory()</b> as usual to finish it off cleanly.</p>
<p>The <b>TIFFSetWriteOffset()</b> sets the current write offset for image data (i.e.pixels). The offset for writing the directory (IFD) data is not affected. This should only be used to set the offset to a known previous location (very carefully), or to 0 so that the next write gets appended to the end of the file.</p>
<p>The <b>TIFFWriteCheck()</b> verify file is writable and that the directory information is setup properly. In doing the latter we also &quot;freeze&quot; the state of the directory so that important information is not changed.</p> <h2>RETURN VALUES</h2>
<p>1 is returned when the contents are successfully written to the file. Otherwise, 0 is returned if an error was encountered when writing the directory contents.</p> <h2>DIAGNOSTICS</h2>
<p>All error messages are directed to the <b>TIFFErrorExtR()</b> routine.</p>
<p><b>&quot;Error post-encoding before directory write&quot;</b>:</p> <p>Before writing the contents of the current directory, any pending data are flushed. This message indicates that an error occurred while doing this.</p><p><b>&quot;Error flushing data before directory write&quot;</b>:</p> <p>Before writing the contents of the current directory, any pending data are flushed. This message indicates that an error occurred while doing this.</p><p><b>&quot;Cannot write directory, out of space&quot;</b>:</p> <p>There was not enough space to allocate a temporary area for the directory that was to be written.</p><p><b>&quot;Error writing directory count&quot;</b>:</p> <p>A write error occurred when writing the count of fields in the directory.</p><p><b>&quot;Error writing directory contents&quot;</b>:</p> <p>A write error occurred when writing the directory fields.</p><p><b>&quot;Error writing directory link&quot;</b>:</p> <p>A write error occurred when writing the link to the next directory.</p><p><b>Error writing data for field &quot;%s&quot;</b>:</p> <p>A write error occurred when writing indirect data for the specified field.</p><p><b>&quot;Error writing TIFF header&quot;</b>:</p> <p>A write error occurred when re-writing header at the front of the file.</p><p><b>&quot;Error fetching directory count&quot;</b>:</p> <p>A read error occurred when fetching the directory count field for a previous directory. This can occur when setting up a link to the directory that is being written.</p><p><b>&quot;Error fetching directory link&quot;</b>:</p> <p>A read error occurred when fetching the directory link field for a previous directory. This can occur when setting up a link to the directory that is being written.</p><h2>SEE ALSO</h2>
<p>TIFFquery (3tiff), TIFFOpen (3tiff), TIFFCreateDirectory (3tiff), TIFFCustomDirectory (3tiff), TIFFSetDirectory (3tiff), TIFFReadDirectory (3tiff), TIFFError (3tiff), Multi Page / Multi Image TIFF, libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>

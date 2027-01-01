---
title: "TIFFquery(3)"
name: "tiffquery"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffquery/"
description: "TIFFquery – query routines"
---

<p>TIFFquery – query routines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>tdir_t TIFFCurrentDirectory(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>uint64_t TIFFCurrentDirOffset(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>int TIFFLastDirectory(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>tdir_t TIFFNumberOfDirectories(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>uint32_t TIFFCurrentRow(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>uint32_t TIFFCurrentStrip(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>uint32_t TIFFCurrentTile(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>int TIFFFileno(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>char *TIFFFileName(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>int TIFFGetMode(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>int TIFFIsTiled(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>int TIFFIsBigEndian(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>int TIFFIsBigTIFF(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>int TIFFIsByteSwapped(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>int TIFFIsMSB2LSB(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>int TIFFIsUpSampled(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>const char *TIFFGetVersion(void)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>The following query routines return status information about the directory structure of an open TIFF file.</p>
<p><b>TIFFCurrentDirectory()</b> returns the index of the current Image File Directory (IFD). Directories are numbered starting at 0. This number is suitable for use with the <b>TIFFSetDirectory()</b> routine. There are IFDs in the file and an &quot;active&quot; IFD in memory, from which fields are &quot;set&quot; and &quot;get&quot;. The index of the current directory returned is:</p> <dl> 
<dt>a.</dt> 
<dd>65535 (non-existing directory) if there is no IFD in the file after opening, or the state is unknown, or the last read (i.e. TIFFFetchDirectory()) failed, or a custom directory was written.</dd> 
<dt>b.</dt> 
<dd>IFD index of last IFD written in the file. In this case the active IFD is a new (empty) one and the current directory offset from TIFFCurrentDirOffset() is zero. If writing fails, the IFD index is not changed.</dd> 
<dt>c.</dt> 
<dd>IFD index of IFD read from file into memory (=active IFD), even if IFD is corrupt and TIFFReadDirectory() returns 0. Then the current directory offset is the offset of the IFD in the file.</dd> 
<dt>d.</dt> 
<dd>IFD index „0“, whenever a custom directory or an unchained SubIFD was read.</dd>
</dl><p><b>TIFFCurrentDirOffset()</b> returns the file offset of the current directory (instead of an index). The file offset is suitable for use with the <b>TIFFSetSubDirectory()</b> routine. This is required for accessing subdirectories linked through a <b>SubIFD</b> tag. See also SubIFD access.</p>
<p><b>TIFFLastDirectory()</b> returns a non-zero value if the current directory is the last directory in the file; otherwise zero is returned. A new (empty) directory in the memory (after <b>TIFFWriteDirectory()</b> or <b>TIFFCreateDirectory()</b>) also counts as the last directory, even if it has not yet been written to a file.</p>
<p><b>TIFFNumberOfDirectories()</b> returns the number of directories in a file. Be aware that just created directories, which are not &quot;written&quot; to file do not count.</p>
<p><b>Note:</b></p> <p>Be aware that the return value of the above directory query functions is not valid until the directory is &quot;written&quot; to file AND read back e.g. <b>TIFFSetDirectory()</b> or <b>TIFFReadDirectory()</b>.</p><p>The following query routines return information about an open TIFF file and its image data.</p>
<p><b>TIFFCurrentRow()</b>, <b>TIFFCurrentStrip()</b>, and <b>TIFFCurrentTile()</b> return the current row, strip, and tile, respectively, that is being read or written. These values are updated each time a read or write is done.</p>
<p><b>TIFFFileno()</b> returns the underlying file descriptor used to access the TIFF image in the filesystem.</p>
<p><b>TIFFFileName()</b> returns the pathname argument passed to <b>TIFFOpen()</b> or <b>TIFFFdOpen()</b>.</p>
<p><b>TIFFGetMode()</b> returns the mode with which the underlying file was opened. On UNIX systems, this is the value passed to the <b>open()</b> (2) system call.</p>
<p><b>TIFFIsTiled()</b> returns a non-zero value if the image data has a tiled organization. Zero is returned if the image data is organized in strips.</p>
<p><b>TIFFIsBigEndian()</b> returns a non-zero value if the file is BigEndian and zero if the file is LittleEndian.</p>
<p><b>TIFFIsBigTIFF()</b> returns a non-zero value if the file is in BigTIFF style.</p>
<p><b>TIFFIsByteSwapped()</b> returns a non-zero value if the image data was in a different byte-order than the host machine. Zero is returned if the TIFF file and local host byte-orders are the same. Note that <b>TIFFReadTile()</b>, <b>TIFFReadEncodedStrip()</b> and <b>TIFFReadScanline()</b> functions already normally perform byte swapping to local host order if needed.</p>
<p><b>TIFFIsMSB2LSB()</b> returns a non-zero value if the image data is being returned with bit 0 as the most significant bit.</p>
<p><b>TIFFIsUpSampled()</b> returns a non-zero value if image data returned through the read interface routines is being up-sampled. This can be useful to applications that want to calculate I/O buffer sizes to reflect this usage (though the usual strip and tile size routines already do this).</p>
<p><b>TIFFGetVersion()</b> returns an <b>ASCII</b> string that has a version stamp for the TIFF library software.</p> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>libtiff (3tiff), TIFFOpen (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>

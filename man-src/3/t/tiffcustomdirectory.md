---
title: "TIFFCustomDirectory(3)"
name: "tiffcustomdirectory"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffcustomdirectory/"
description: "TIFFCustomDirectory – routines to create a custom directory"
---

<p>TIFFCustomDirectory – routines to create a custom directory</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>int TIFFCreateCustomDirectory(TIFF *tif, const TIFFFieldArray *infoarray)</b></dt> 

</dl><dl> 
<dt><b>int TIFFCreateEXIFDirectory(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>int TIFFCreateGPSDirectory(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>int TIFFWriteCustomDirectory(TIFF *tif, uint64 *pdiroff)</b></dt> 

</dl><dl> 
<dt><b>int TIFFReadCustomDirectory(TIFF *tif, toff_t diroff, const TIFFFieldArray *infoarray)</b></dt> 

</dl><dl> 
<dt><b>int TIFFReadEXIFDirectory(TIFF *tif, toff_t diroff)</b></dt> 

</dl><dl> 
<dt><b>int TIFFReadGPSDirectory(TIFF *tif, toff_t diroff)</b></dt> 

</dl><dl> 
<dt><b>const TIFFFieldArray *_TIFFGetExifFields(void)</b></dt> 

</dl><dl> 
<dt><b>const TIFFFieldArray *_TIFFGetGpsFields(void)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>The following routines create a custom directory and retrieve information about directories in an open TIFF file.</p>
<p><b>TIFFCreateCustomDirectory()</b>, <b>TIFFCreateEXIFDirectory()</b>, <b>TIFFCreateGPSDirectory()</b> will setup a custom directory or one of the predefined EXIF or GPS directories and set the context of the TIFF-handle <b>tif</b> to that custom directory for functions like <b>TIFFSetField()</b>.</p>
<p><b>TIFFWriteCustomDirectory()</b> will write the contents of the current custom directory to the file and return the offset to that directory in <b>pdiroff</b>. That offset has to be written to the main-IFD:</p> 
<pre> /* Go back to the first directory, and add the EXIFIFD pointer. */
TIFFSetDirectory(tif, 0);
TIFFSetField(tif, TIFFTAG_EXIFIFD, pdiroff);
</pre>
<p><b>TIFFReadCustomDirectory()</b> will read the custom directory from the arbitrary offset into the <b>infoarray</b> and sets the context of the TIFF-handle <b>tif</b> to that custom directory for functions like <b>TIFFReadField()</b>. The <b>TIFFFieldArray</b> <b>infoarray</b> has to be according the layout of the custom directory. For the predefined EXIF and GPS directories, the relevant <b>TIFFFieldArray</b> definitions are hidden within the functions <b>TIFFReadEXIFDirectory()</b> and <b>TIFFReadGPSDirectory()</b> The code is very similar to <b>TIFFReadDirectory()</b>. The offset to the custom directory diroff has to be read from the relative TIFF tag first.</p>
<p><b>_TIFFGetExifFields()</b> and <b>_TIFFGetGpsFields()</b> will return a pointer to the <b>libtiff</b> internal definition list of the EXIF and GPS tags, respectively.</p> <h2>NOTES</h2>
<p>Be aware</p> <ul> <li>that until a directory is not written to file AND read back, the query functions won't retrieve the correct information!</li> <li>that the newly created directory will not exist on the file till <b>TIFFWriteDirectory()</b>, <b>TIFFCheckpointDirectory()</b>, <b>TIFFFlush()</b> or <b>TIFFClose()</b> has been called.</li> <li>that <b>TIFFCreateDirectory()</b> and <b>TIFFWriteDirectory()</b> create a new directory, free the <b>*tif</b> structure and set up a new one.</li> <li>that unlike <b>TIFFWriteDirectory()</b>, <b>TIFFCheckpointDirectory()</b> does not free up the directory data structures in memory.</li> <li>that LibTiff does not support custom directory chains (NextIFD pointing to another IFD). NextIFD of custom directories is always set to zero and should be zero when reading.</li>
</ul><p>Unfortunately to create or read custom directories with predefined fields it is necessary to include the private tif_dir.h. However, for EXIF and GPS directories, which have a predefined schema within <b>libtiff</b>, this is not necessary. There are some test programmes that briefly demonstrate the creation and reading of EXIF, GPS and custom directories. See test/custom_dir.c and test/custom_dir_EXIF_231.c</p>
<p>After <b>libtiff</b> version 4.6.0 <b>TIFFCreateCustomDirectory()</b>, <b>TIFFCreateEXIFDirectory()</b> and <b>TIFFCreateGPSDirectory()</b> also releases the directory part of the <i>tif</i> structure by calling <b>TIFFFreeDirectory()</b>, which should have been called by the user application before creating a new directory.</p> <h2>HINTS AND DETAILED INSTRUCTIONS</h2>
<p>Writing TIFF files with more than one directory (IFD) is not easy because some side effects need to be known.</p>
<p>The main point here is that there can only be one <b>tif</b> structure in the main memory for a file, which can only hold the tags of one directory at a time. It is useless to work with two different tiffOut1, tiffOut2 pointers, because there is only ONE TIFF object (TIFF directory) within the <b>libtiff</b>. If you want to address a second directory in the file, the tags of the current directory must first be saved in the file, otherwise they will be lost (overwritten or mixed). Then the <b>tif</b> structure in the main memory must be tidied up, otherwise the old tags will beincluded in the new directory. This can be done either by creating a new, empty <b>tif</b> structure or by reading in an directory previously saved in the file.</p>
<p>A sequence to handle a second (or third) TIFF directory - in this case the GPS IFD - is as follows:</p> <dl> 
<dt>1.</dt> 
<dd>Create TIFF file</dd> 
<dt>2.</dt> 
<dd>Complete the &quot;normal&quot; metadata</dd> 
<dt>3.</dt> 
<dd>Set the tag for the custom directory with a “dummy” value in order to get the tag reserved. The final value will be inserted lateron. This prevents the main directory from being written to the file again at an additional area, leaving the first memory area unused:</dd>
</dl>
<pre>TIFFSetField(tiffOut, TIFFTAG_GPSIFD, dir_offset);
</pre>
<dl> 
<dt>4.</dt> 
<dd>Save current TIFF-directory to file. Otherwise, it will be lost. Remember also the number of the current directory:</dd>
</dl>
<pre>TIFFWriteDirectory(tiffOut);
dirNum = TIFFCurrentDirectory(tiffOut);
</pre>
<dl> 
<dt>5.</dt> 
<dd>Create the second TIFF-directory (e.g. custom directory) and set its fields. The TIFFFieldArray infoarray has to be specified beforehand somewhere in your private include files. An example is given for the EXIF directory in tif_dirinfo.c</dd>
</dl>
<pre>TIFFCreateCustomDirectory(tiffOut, infoarray);        /* for a real custom directory */
/* or alternatively, use GPS or EXIF with pre-defined TIFFFieldArray IFD field structure */
TIFFCreateGPSDirectory(tiffOut);
TIFFSetField(tiffOut, GPSTAG_VERSIONID, gpsVersion);  /* set fields of the custom directory */
</pre>
<p>Be aware that every <b>TIFFCreateDirectory()</b> or <b>TIFFWriteDirectory()</b> apparently frees the <b>*tif</b> structure and sets up a new one!</p> <dl> 
<dt>6.</dt> 
<dd>Write custom directory to file. The offset to that directory in the file is returned in <b>dir_offset</b>.</dd>
</dl>
<pre>TIFFWriteCustomDirectory(tiffOut, &amp;dir_offset);
</pre>
<dl> 
<dt>7.</dt> 
<dd>Reload the first directory (i.e. the original TIFF directory). Apparently, this reads the data back from file.</dd>
</dl>
<pre>TIFFSetDirectory(tiffOut, dirNum);
</pre>
<dl> 
<dt>8.</dt> 
<dd>Set the correct offset value of the custom directory IFD tag and save that changes to file.</dd>
</dl>
<pre>TIFFSetField(tiffOut, TIFFTAG_GPSIFD, dir_offset);
TIFFWriteDirectory(tiffOut);
</pre>
<h2>RETURN VALUES</h2>
<p>1 is returned when the contents are successfully written to the file. Otherwise, 0 is returned if an error was encountered when writing the directory contents.</p> <h2>DIAGNOSTICS</h2>
<p>All error messages are directed to the <b>TIFFErrorExtR()</b> routine. Likewise, warning messages are directed to the <b>TIFFWarningExtR()</b> routine.</p> <h2>SEE ALSO</h2>
<p>libtiff (3tiff), TIFFCreateDirectory (3tiff), TIFFquery (3tiff), TIFFSetDirectory (3tiff), TIFFWriteDirectory (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>

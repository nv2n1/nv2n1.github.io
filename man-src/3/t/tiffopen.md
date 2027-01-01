---
title: "TIFFOpen(3)"
name: "tiffopen"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffopen/"
description: "TIFFOpen – open a TIFF file for reading or writing"
---

<p>TIFFOpen – open a TIFF file for reading or writing</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>TIFF *TIFFOpen(const char *filename, const char *mode)</b></dt> 

</dl><dl> 
<dt><b>TIFF *TIFFOpenW(const wchar_t *name, const char *mode)</b></dt> 

</dl><dl> 
<dt><b>TIFF *TIFFFdOpen(const int fd, const char *filename, const char *mode)</b></dt> 

</dl><dl> 
<dt><b>TIFF *TIFFOpenExt(const char *filename, const char *mode, TIFFOpenOptions *opts)</b></dt> 

</dl><dl> 
<dt><b>TIFF *TIFFOpenWExt(const wchar_t *name, const char *mode, TIFFOpenOptions *opts)</b></dt> 

</dl><dl> 
<dt><b>TIFF *TIFFFdOpenExt(const int fd, const char *filename, const char *mode, TIFFOpenOptions *opts)</b></dt> 

</dl><dl> 
<dt><b>const char *TIFFSetFileName(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>int TIFFSetFileno(TIFF *tif, int fd)</b></dt> 

</dl><dl> 
<dt><b>int TIFFSetMode(TIFF *tif, int mode)</b></dt> 

</dl><dl> 
<dt><b>typedef tmsize_t (*TIFFReadWriteProc)(thandle_t, void*, tmsize_t)</b></dt> 

</dl><dl> 
<dt><b>typedef toff_t (*TIFFSeekProc)(thandle_t, toff_t, int)</b></dt> 

</dl><dl> 
<dt><b>typedef int (*TIFFCloseProc)(thandle_t)</b></dt> 

</dl><dl> 
<dt><b>typedef toff_t (*TIFFSizeProc)(thandle_t)</b></dt> 

</dl><dl> 
<dt><b>typedef int (*TIFFMapFileProc)(thandle_t, void **base, toff_t *size)</b></dt> 

</dl><dl> 
<dt><b>typedef void (*TIFFUnmapFileProc)(thandle_t, void *base, toff_t size)</b></dt> 

</dl><dl> 
<dt><b>TIFF *TIFFClientOpen(const char *filename, const char *mode, thandle_t clientdata, TIFFReadWriteProc readproc, TIFFReadWriteProc writeproc, TIFFSeekProc seekproc, TIFFCloseProc closeproc, TIFFSizeProc sizeproc, TIFFMapFileProc mapproc, TIFFUnmapFileProc unmapproc)</b></dt> 

</dl><dl> 
<dt><b>TIFF *TIFFClientOpenExt(const char *filename, const char *mode, thandle_t clientdata, TIFFReadWriteProc readproc, TIFFReadWriteProc writeproc, TIFFSeekProc seekproc, TIFFCloseProc closeproc, TIFFSizeProc sizeproc, TIFFMapFileProc mapproc, TIFFUnmapFileProc unmapproc, TIFFOpenOptions *opts)</b></dt> 

</dl><dl> 
<dt><b>thandle_t TIFFClientdata(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>thandle_t TIFFSetClientdata(TIFF *tif, thandle_t newvalue)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>TIFFOpen()</b> opens a TIFF file whose name is <i>filename</i> and returns a handle to be used in subsequent calls to routines in <b>libtiff</b>. If the open operation fails, then <b>NULL</b> (0) is returned. The <i>mode</i> parameter specifies if the file is to be opened for reading (<b>r</b>) or (<b>r+</b>), writing (<b>w</b>), or appending (<b>a</b>) and, optionally, whether to override certain default aspects of library operation (see below Options).</p>
<p>The <i>mode</i> (<b>r</b>) opens only an <b>existing</b> file for reading and (<b>r+</b>) for reading and writing. When a file is opened for appending, existing data will not be touched; instead new data will be written as additional subfiles. If an existing file is opened for writing, all previous data is overwritten.</p>
<p>If a file is opened for reading, the first TIFF directory in the file is automatically read. If a file is opened for writing or appending, a default directory is automatically created for writing subsequent data. This directory has all the default values specified in TIFF Revision 6.0:</p> <ul> <li><b>BitsPerSample</b> = 1,</li> <li><b>ThreshHolding</b> = &quot;bilevel art scan&quot;</li> <li><b>FillOrder</b> = 1 (most significant bit of each data byte is filled first)</li> <li><b>Orientation</b> = 1 (the 0th row represents the visual top of the image, and the 0th column represents the visual left hand side),</li> <li><b>SamplesPerPixel</b> = 1,</li> <li><b>RowsPerStrip</b> = ∞,</li> <li><b>ResolutionUnit</b> = 2 (inches), and</li> <li><b>Compression</b> = 1 (no compression).</li>
</ul><p>To alter these values, or to define values for additional fields, <b>TIFFSetField()</b> must be used.</p>
<p><b>TIFFOpenW()</b> opens a TIFF file with a Unicode filename, for read/writing.</p>
<p><b>TIFFFdOpen()</b> is like <b>TIFFOpen()</b> except that it opens a TIFF file given an open file descriptor <i>fd</i>. The file's name and mode must reflect that of the open descriptor. Even for write-only mode, <b>libtiff</b> needs read permissions because some of its functions need to read back the partially written TIFF file. The object associated with the file descriptor <b>must support random access</b>. In order to close a TIFF file opened with <b>TIFFFdOpen()</b> first <b>TIFFCleanup()</b> should be called to free the internal TIFF structure without closing the file handle and afterwards the file should be closed using its file descriptor <i>fd</i>.</p>
<p><b>TIFFOpenExt()</b> (added in libtiff 4.5) is like <b>TIFFOpen()</b>, but options, such as re-entrant error and warning handlers and a limit in byte that libtiff internal memory allocation functions are allowed to request per call may be passed with the <i>opts</i> argument. The <i>opts</i> argument may be NULL. Refer to TIFFOpenOptions for allocating and filling the <i>opts</i> argument parameters. The allocated memory for <b>TIFFOpenOptions</b> can be released straight after successful execution of the related &quot;TIFFOpenExt&quot; functions.</p>
<p><b>TIFFOpenWExt()</b> (added in libtiff 4.5) is like <b>TIFFOpenExt()</b>, but opens a TIFF file with a Unicode filename.</p>
<p><b>TIFFFdOpenExt()</b> (added in libtiff 4.5) is like <b>TIFFFdOpen()</b>, but options argument <i>opts</i> like for <b>TIFFOpenExt()</b> can be passed.</p>
<p><b>TIFFSetFileName()</b> sets the file name in the tif-structure and returns the old file name.</p>
<p><b>TIFFSetFileno()</b> overwrites a copy of the open file's I/O descriptor, that was saved when the TIFF file was first opened, and returns the previous value. See note below.</p>
<p><b>TIFFSetMode()</b> sets the <b>libtiff</b> open mode in the tif-structure and returns the old mode.</p>
<p><b>TIFFClientOpen()</b> is like <b>TIFFOpen()</b> except that the caller supplies a collection of functions that the library will use to do UNIX-like I/O operations. The <i>readproc</i> and <i>writeproc</i> functions are called to read and write data at the current file position. <i>seekproc</i> is called to change the current file position à la <b>lseek()</b> (2). <i>closeproc</i> is invoked to release any resources associated with an open file. <i>sizeproc</i> is invoked to obtain the size in bytes of a file. <i>mapproc</i> and <i>unmapproc</i> are called to map and unmap a file's contents in memory; c.f. <b>mmap()</b> (2) and <b>munmap()</b> (2). The <i>clientdata</i> parameter is an opaque &quot;handle&quot; passed to the client-specified routines passed as parameters to <b>TIFFClientOpen()</b>.</p>
<p><b>Note:</b></p> <p>In contrast to the return values of <b>mmap()</b> (2) and <b>munmap()</b> (2), the return values of <i>mapproc</i> and <i>unmapproc</i> must be: TRUE for success and FALSE to indicate an error. <b>libtiff</b> built in functions <b>_tiffMapProc()</b> and <b>_tiffUnmapProc()</b> can be found in tif_unix.c as well as in tif_win32.c.</p><p><b>TIFFClientOpenExt()</b> (added in libtiff 4.5) is like <b>TIFFClientOpen()</b>, but options argument <i>opts</i> like for <b>TIFFOpenExt()</b> can be passed.</p>
<p><b>TIFFClientdata()</b> returns open file's clientdata handle, which is the real open file's I/O descriptor used by <b>libtiff</b>. Note: Within tif_unix.c this handle is converted into an integer file descriptor.</p>
<p><b>TIFFSetClientdata()</b> sets open file's clientdata, and return previous value. The clientdata is used as open file's I/O descriptor within <b>libtiff</b>.</p>
<p><b>Note:</b></p> <p><i>clientdata</i> is used as file descriptor or handle of the opened TIFF file within <i>libtif</i>, whereas the file descriptor <i>fd</i> (changeable by <b>TIFFSetFileno()</b>) is only set once to the value of <i>clientdata</i> converted to an integer (in tif_win32.c as well as in tif_unix.c). When updating the file's clientdata with <b>TIFFSetClientdata()</b>, the <i>fd</i> value is <b>not</b> updated.</p><h2>OPTIONS</h2>
<p>The open mode parameter can include the following flags in addition to the <b>r</b>, <b>r+</b>, <b>w</b>, and <b>a</b> flags. Note however that option flags must follow the read-write-append specification.</p>
<p>Note 2: Also for <b>w</b> the file will be opened with <i>read access</i> rights because <b>libtiff</b> needs to read back the partially written TIFF file for some of its functions.</p>
<p><b>l</b>:</p> <p>When creating a new file force information be written with Little-Endian byte order (but see below). By default the library will create new files using the native CPU byte order.</p><p><b>b</b>:</p> <p>When creating a new file force information be written with Big-Endian byte order (but see below). By default the library will create new files using the native CPU byte order.</p><p><b>L</b>:</p> <p>Force image data that is read or written to be treated with bits filled from Least Significant Bit (LSB) to Most Significant Bit (MSB). Note that this is the opposite to the way the library has worked from its inception.</p><p><b>B</b>:</p> <p>Force image data that is read or written to be treated with bits filled from Most Significant Bit (MSB) to Least Significant Bit (LSB); this is the default.</p><p><b>H</b>:</p> <p>Force image data that is read or written to be treated with bits filled in the same order as the native CPU.</p><p><b>M</b>:</p> <p>Enable the use of memory-mapped files for images opened read-only. If the underlying system does not support memory-mapped files or if the specific image being opened cannot be memory-mapped then the library will fallback to using the normal system interface for reading information. By default the library will attempt to use memory-mapped files.</p><p><b>m</b>:</p> <p>Disable the use of memory-mapped files.</p><p><b>C</b>:</p> <p>Enable the use of &quot;strip chopping&quot; when reading images that are comprised of a single strip or tile of uncompressed data. Strip chopping is a mechanism by which the library will automatically convert the single-strip image to multiple strips, each of which has about 8 Kilobytes of data. This facility can be useful in reducing the amount of memory used to read an image because the library normally reads each strip in its entirety. Strip chopping does however alter the apparent contents of the image because when an image is divided into multiple strips it looks as though the underlying file contains multiple separate strips. Finally, note that default handling of strip chopping is a compile-time configuration parameter. The default behaviour, for backwards compatibility, is to enable strip chopping.</p><p><b>c</b>:</p> <p>Disable the use of strip chopping when reading images.</p><p><b>h</b>:</p> <p>Read TIFF header only, do not load the first image directory. That could be useful in case of the broken first directory. We can open the file and proceed to the other directories.</p><p><b>4</b>:</p> <p>ClassicTIFF for creating a file (default)</p><p><b>8</b>:</p> <p>BigTIFF for creating a file.</p><p><b>D</b>:</p> <p>Enable use of deferred strip/tile offset/bytecount array loading. They will be loaded the first time they are accessed to. This loading will be done in its entirety unless the O flag is also specified.</p><p><b>O</b>:</p> <p>On-demand loading of values of the strip/tile offset/bytecount arrays, limited to the requested strip/tile, instead of whole array loading (implies <b>D</b>)</p><h2>BYTE ORDER</h2>
<p>The TIFF specification (<b>all versions</b>) states that compliant readers &quot;must be capable of reading images written in either byte order&quot; . Nonetheless some software that claims to support the reading of TIFF images is incapable of reading images in anything but the native CPU byte order on which the software was written. (Especially notorious are applications written to run on Intel-based machines.) By default the library will create new files with the native byte-order of the CPU on which the application is run. This ensures optimal performance and is portable to any application that conforms to the TIFF specification. To force the library to use a specific byte-order when creating a new file the <b>b</b> and <b>l</b> option flags may be included in the call to open a file; for example, <b>wb</b> or <b>wl</b>.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion <b>TIFFOpen()</b>, <b>TIFFFdOpen()</b>, and <b>TIFFClientOpen()</b> return a TIFF pointer. Otherwise, <b>NULL</b> is returned.</p> <h2>DIAGNOSTICS</h2>
<p>All error messages are directed to the <b>TIFFErrorExtR()</b> routine. Likewise, warning messages are directed to the <b>TIFFWarningExtR()</b> routine.</p>
<p><b>&quot;%s&quot;: Bad mode</b>:</p> <p>The specified <i>mode</i> parameter was not one of <b>r</b> (read), <b>w</b> (write), or <b>a</b> (append).</p><p><b>&quot;%s: Cannot open&quot;</b>:</p> <p><b>TIFFOpen()</b> was unable to open the specified filename for read/writing.</p><p><b>&quot;Cannot read TIFF header&quot;</b>:</p> <p>An error occurred while attempting to read the header information.</p><p><b>&quot;Error writing TIFF header&quot;</b>:</p> <p>An error occurred while writing the default header information for a new file.</p><p><b>&quot;Not a TIFF file, bad magic number %d (0x%x)&quot;</b>:</p> <p>The magic number in the header was not (hex) 0x4d4d or (hex) 0x4949.</p><p><b>&quot;Not a TIFF file, bad version number %d (0x%x)&quot;</b>:</p> <p>The version field in the header was not 42 (decimal).</p><p><b>&quot;Cannot append to file that has opposite byte ordering&quot;</b>:</p> <p>A file with a byte ordering opposite to the native byte ordering of the current machine was opened for appending (<b>a</b>). This is a limitation of the library.</p><h2>SEE ALSO</h2>
<p>libtiff (3tiff), TIFFClose (3tiff), TIFFStrileQuery (3tiff), TIFFOpenOptions</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>

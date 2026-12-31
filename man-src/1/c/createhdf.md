---

title: "createhdf(1)"
name: "createhdf"
section: "1"
letter: "c"
url: "/docs/linux/man/1-createhdf/"
description: "createhdf – Create a blank IDE hard disk image in .hdf format"
---

<p>1</p><h2>NAME</h2>
<p>createhdf – Create a blank IDE hard disk image in .hdf format</p> <h2>SYNOPSIS</h2>
<pre><code>createhdf [ -c ] [ -s ] [-v version] cylinders heads sectors file</code></pre><h2>DESCRIPTION</h2>
<p>createhdf creates a blank image of an IDE hard disk in .hdf format for use with Sinclair ZX Spectrum emulators.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-c</i></dt> 
<dd>specifies that the .hdf image should be created in `compact' mode, where only the low byte of every word is stored in the image. This is useful for saving space if the hard disk image is for use with an interface which accesses only the low byte of every word.</dd> 
<dt><i>-s</i></dt> 
<dd>specifies that the .hdf image should <b>not</b> be created as a sparse file. Normally, <i>createhdf</i> will attempt to create the hard disk image as a `sparse file', where the operating system knows that the file consists mostly of zero bytes and fills those in without using any space in the file. This option disables this. (There's nothing `magic' about this: if data is written to the file, it will take up space just like any other data; it's only empty space which is synthesised by the operating system).</dd> 
<dt><i>-v version</i></dt> 
<dd>specifies the version of .hdf image to be created. Valid values are `<i>1.0</i>' for a version 1.0 file and `<i>1.1</i>' for a version 1.1 file. Defaults to creating version 1.1 files.</dd> 
<dt><i>-h</i>, <i>--help</i></dt> 
<dd>give brief usage help, listing available options.</dd> 
<dt><i>-V</i>, <i>--version</i></dt> 
<dd>output version information.</dd> 
<dt><i>cylinders</i></dt> 
<dd>specifies the number of cylinders in the image.</dd> 
<dt><i>heads</i></dt> 
<dd>specifies the number of heads in the image.</dd> 
<dt><i>sectors</i></dt> 
<dd>specifies the number of sectors in the image.</dd> 
<dt><i>file</i></dt> 
<dd>specifies the file to which the image should be written.</dd>
</dl> <h2>BUGS</h2>
<p>None known.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-fuse/">fuse</a></i>(1), <i><a href="/docs/linux/man/1-fuse-utils/">fuse-utils</a></i>(1), <i><a href="/docs/linux/man/3-libspectrum/">libspectrum</a></i>(3)</p>
<p>The .hdf format specification, at <br/> <i>http://www.zxshed.co.uk/sinclairfaq/index.php5?title=HDF_format</i>.</p>
<p>The comp.sys.sinclair Spectrum FAQ, at <br/> <i>http://www.worldofspectrum.org/faq/index.html</i>.</p> <h2>AUTHOR</h2>
<p>Philip Kendall (philip-fuse@shadowmagic.org.uk).</p>

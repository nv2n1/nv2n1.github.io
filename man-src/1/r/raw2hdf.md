---

title: "raw2hdf(1)"
name: "raw2hdf"
section: "1"
letter: "r"
url: "/docs/linux/man/1-raw2hdf/"
description: "raw2hdf – Create an .hdf hard disk image from a raw data file"
---

<p>raw2hdf – Create an .hdf hard disk image from a raw data file</p> <h2>SYNOPSIS</h2>
<pre><code>raw2hdf [OPTION] rawfile hdffile</code></pre><h2>DESCRIPTION</h2>
<p>raw2hdf converts a binary dump of a hard disk's data into an IDE disk image in .hdf format for use with Sinclair ZX Spectrum emulators.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-v <i>version</i></dt> 
<dd>specifies the version of .hdf image to be created. Valid values are `<i>1.0</i>' for a version 1.0 file and `<i>1.1</i>' for a version 1.1 file. Defaults to creating version 1.1 files.</dd> 
<dt><i>-h</i>, <i>--help</i></dt> 
<dd>give brief usage help, listing available options.</dd> 
<dt><i>-V</i>, <i>--version</i></dt> 
<dd>output version information.</dd> 
<dt><i>rawfile</i></dt> 
<dd>specifies a raw data file (or block device corresponding to an actual disk) to be converted.</dd> 
<dt><i>hdffile</i></dt> 
<dd>specifies the .hdf file to create.</dd>
</dl> <h2>NOTES</h2>
<p>Since raw2hdf has no knowledge of the geometry of the disk from which the original image was taken (indeed, the input file need not originate from a real IDE disk at all), there is no guarantee that the information contained in the .hdf file header accurately represents the original disk. However, it will attempt to construct a header that is consistent with the size of the image, to produce an .hdf file which is functionally equivalent.</p> <h2>BUGS</h2>
<p>None known.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-fuse/">fuse</a></i>(1), <i><a href="/docs/linux/man/1-fuse-utils/">fuse-utils</a></i>(1), <i><a href="/docs/linux/man/3-libspectrum/">libspectrum</a></i>(3)</p>
<p>The .hdf format specification, at <br/> <i>http://www.zxshed.co.uk/sinclairfaq/index.php5?title=HDF_format</i>.</p>
<p>The comp.sys.sinclair Spectrum FAQ, at <br/> <i>http://www.worldofspectrum.org/faq/index.html</i>.</p> <h2>AUTHOR</h2>
<p>Matthew Westcott (matthew@west.co.tt).</p>

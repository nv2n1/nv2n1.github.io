---
title: "tiff(3)"
name: "tiff"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiff/"
description: "tiff – TIFF reading, writing, and querying and manipulation of meta data"
---

<p>tiff – TIFF reading, writing, and querying and manipulation of meta data</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require tiff ?0.2.3?</p><p>::tiff::isTIFF file</p><p>::tiff::byteOrder file</p><p>::tiff::numImages file</p><p>::tiff::dimensions file ?image?</p><p>::tiff::imageInfo file ?image?</p><p>::tiff::entries file ?image?</p><p>::tiff::getEntry file entry ?image?</p><p>::tiff::addEntry file entry ?image?</p><p>::tiff::deleteEntry file entry ?image?</p><p>::tiff::getImage file ?image?</p><p>::tiff::writeImage image file ?entry?</p><p>::tiff::nametotag names</p><p>::tiff::tagtoname tags</p><p>::tiff::debug file</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides commands to query, modify, read, and write TIFF images. TIFF stands for <i>Tagged Image File Format</i> and is a standard for lossless storage of photographical images and associated metadata. It is specified at <i>http://partners.adobe.com/public/developer/tiff/index.html</i>.</p>
<p>Multiple images may be stored in a single TIFF file. The ?image? options to the functions in this package are for accessing images other than the first. Data in a TIFF image is stored as a series of tags having a numerical value, which are represented in either a 4 digit hexadecimal format or a string name. For a reference on defined tags and their meanings see <i>http://www.awaresystems.be/imaging/tiff/tifftags.html</i></p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::tiff::isTIFF</b> <i>file</i></dt> 
<dd>Returns a boolean value indicating if <i>file</i> is a TIFF image.</dd> 
<dt><b>::tiff::byteOrder</b> <i>file</i></dt> 
<dd>Returns either <b>big</b> or <b>little</b>. Throws an error if <i>file</i> is not a TIFF image.</dd> 
<dt><b>::tiff::numImages</b> <i>file</i></dt> 
<dd>Returns the number of images in <i>file</i>. Throws an error if <i>file</i> is not a TIFF image.</dd> 
<dt><b>::tiff::dimensions</b> <i>file</i> ?image?</dt> 
<dd>Returns the dimensions of image number ?image? in <i>file</i> as a list of the horizontal and vertical pixel count. Throws an error if <i>file</i> is not a TIFF image.</dd> 
<dt><b>::tiff::imageInfo</b> <i>file</i> ?image?</dt> 
<dd>Returns a dictionary with keys <b>ImageWidth</b>, <b>ImageLength</b>, <b>BitsPerSample</b>, <b>Compression</b>, <b>PhotometricInterpretation</b>, <b>ImageDescription</b>, <b>Orientation</b>, <b>XResolution</b>, <b>YResolution</b>, <b>ResolutionUnit</b>, <b>DateTime</b>, <b>Artist</b>, and <b>HostComputer</b>. The values are the associated properties of the TIFF ?image? in <i>file</i>. Values may be empty if the associated tag is not present in the file.</dd>
</dl> <pre>    puts [::tiff::imageInfo photo.tif]
    ImageWidth 686 ImageLength 1024 BitsPerSample {8 8 8} Compression 1
    PhotometricInterpretation 2 ImageDescription {} Orientation 1
    XResolution 170.667 YResolution 170.667 ResolutionUnit 2 DateTime {2005:12:28 19:44:45}
    Artist {} HostComputer {}
</pre> <dl> 
 
<dd>There is nothing special about these tags, this is simply a convience procedure which calls <b>getEntry</b> with common entries. Throws an error if <i>file</i> is not a TIFF image.</dd>
</dl>
<dl> 
<dt><b>::tiff::entries</b> <i>file</i> ?image?</dt> 
<dd>Returns a list of all entries in the given <i>file</i> and ?image? in hexadecimal format. Throws an error if <i>file</i> is not a TIFF image.</dd> 
<dt><b>::tiff::getEntry</b> <i>file</i> <i>entry</i> ?image?</dt> 
<dd>Returns the value of <i>entry</i> from image ?image? in the TIFF <i>file</i>. <i>entry</i> may be a list of multiple entries. If an entry does not exist, an empty string is returned</dd>
</dl> <pre>    set data [::tiff::getEntry photo.tif {0131 0132}]
    puts &quot;file was written at [lindex $data 0] with software [lindex $data 1]&quot;
</pre> <dl> 
 
<dd>Throws an error if <i>file</i> is not a TIFF image.</dd>
</dl>
<dl> 
<dt><b>::tiff::addEntry</b> <i>file</i> <i>entry</i> ?image?</dt> 
<dd>Adds the specified entries to the image named by ?image? (default 0), or optionally <b>all</b>. <i>entry</i> must be a list where each element is a list of tag, type, and value. If a tag already exists, it is overwritten.</dd>
</dl> <pre>    ::tiff::addEntry photo.tif {{010e 2 &quot;an example photo&quot;} {013b 2 &quot;Aaron F&quot;}}
</pre> <dl> 
 
<dd>The data types are defined as follows</dd>
</dl> <dl> 
<dt><b>1</b></dt> 
<dd>BYTE (8 bit unsigned integer)</dd> 
<dt><b>2</b></dt> 
<dd>ASCII</dd> 
<dt><b>3</b></dt> 
<dd>SHORT (16 bit unsigned integer)</dd> 
<dt><b>4</b></dt> 
<dd>LONG (32 bit unsigned integer)</dd> 
<dt><b>5</b></dt> 
<dd>RATIONAL</dd> 
<dt><b>6</b></dt> 
<dd>SBYTE (8 bit signed byte)</dd> 
<dt><b>7</b></dt> 
<dd>UNDEFINED (uninterpreted binary data)</dd> 
<dt><b>8</b></dt> 
<dd>SSHORT (signed 16 bit integer)</dd> 
<dt><b>9</b></dt> 
<dd>SLONG (signed 32 bit integer)</dd> 
<dt><b>10</b></dt> 
<dd>SRATIONAL</dd> 
<dt><b>11</b></dt> 
<dd>FLOAT (32 bit floating point number)</dd> 
<dt><b>12</b></dt> 
<dd>DOUBLE (64 bit floating point number)</dd>
<dd>Throws an error if <i>file</i> is not a TIFF image.</dd></dl>
<dl> 
<dt><b>::tiff::deleteEntry</b> <i>file</i> <i>entry</i> ?image?</dt> 
<dd>Deletes the specified entries from the image named by ?image? (default 0), or optionally <b>all</b>. Throws an error if <i>file</i> is not a TIFF image.</dd> 
<dt><b>::tiff::getImage</b> <i>file</i> ?image?</dt> 
<dd>Returns the name of a Tk image containing the image at index ?image? from <i>file</i> Throws an error if <i>file</i> is not a TIFF image, or if image is an unsupported format. Supported formats are uncompressed 24 bit RGB and uncompressed 8 bit palette.</dd> 
<dt><b>::tiff::writeImage</b> <i>image</i> <i>file</i> ?entry?</dt> 
<dd>Writes the contents of the Tk image <i>image</i> to a tiff file <i>file</i>. Files are written in the 24 bit uncompressed format, with big endian byte order. Additional entries to be added to the image may be specified, in the same format as <b>tiff::addEntry</b></dd> 
<dt><b>::tiff::nametotag</b> <i>names</i></dt> 
<dd>Returns a list with <i>names</i> translated from string to 4 digit format. 4 digit names in the input are passed through unchanged. Strings without a defined tag name will throw an error.</dd> 
<dt><b>::tiff::tagtoname</b> <i>tags</i></dt> 
<dd>Returns a list with <i>tags</i> translated from 4 digit to string format. If a tag does not have a defined name it is passed through unchanged.</dd> 
<dt><b>::tiff::debug</b> <i>file</i></dt> 
<dd>Prints everything we know about the given file in a nice format.</dd>
</dl> <h2>VARIABLES</h2>
<p>The mapping of 4 digit tag names to string names uses the array ::tiff::tiff_tags. The reverse mapping uses the array ::tiff::tiff_sgat.</p> <h2>LIMITATIONS</h2>
<dl> 
<dt>[1]</dt> 
<dd>Cannot write exif ifd</dd> 
<dt>[2]</dt> 
<dd>Reading limited to uncompressed 8 bit rgb and 8 bit palletized images</dd> 
<dt>[3]</dt> 
<dd>Writing limited to uncompressed 8 bit rgb</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>tiff</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>image, tif, tiff</p> <h2>CATEGORY</h2>
<p>File formats</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2005-2006, Aaron Faupell &lt;afaupell@users.sourceforge.net&gt;
</pre>

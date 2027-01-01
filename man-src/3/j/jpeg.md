---
title: "jpeg(3)"
name: "jpeg"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jpeg/"
description: "jpeg – JPEG querying and manipulation of meta data"
---

<p>jpeg – JPEG querying and manipulation of meta data</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require jpeg ?0.7?</p><p>::jpeg::isJPEG file</p><p>::jpeg::imageInfo file</p><p>::jpeg::dimensions file</p><p>::jpeg::getThumbnail file</p><p>::jpeg::getExif file ?section?</p><p>::jpeg::getExifFromChannel channel ?section?</p><p>::jpeg::formatExif keys</p><p>::jpeg::exifKeys</p><p>::jpeg::removeExif file</p><p>::jpeg::stripJPEG file</p><p>::jpeg::getComments file</p><p>::jpeg::addComment file text...</p><p>::jpeg::removeComments file</p><p>::jpeg::replaceComment file text</p><p>::jpeg::debug file</p><p>::jpeg::markers channel</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides commands to query and modify JPEG images. JPEG stands for <i>Joint Photography Experts Group</i> and is a standard for the lossy compression of photographical images. It is specified at <i>LINK_HERE</i>.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::jpeg::isJPEG</b> <i>file</i></dt> 
<dd>Returns a boolean value indicating if <i>file</i> is a JPEG image.</dd> 
<dt><b>::jpeg::imageInfo</b> <i>file</i></dt> 
<dd>Returns a dictionary with keys <b>version</b>, <b>units</b>, <b>xdensity</b>, <b>ydensity</b>, <b>xthumb</b>, and <b>ythumb</b>. The values are the associated properties of the JPEG image in <i>file</i>. Throws an error if <i>file</i> is not a JPEG image.</dd> 
<dt><b>::jpeg::dimensions</b> <i>file</i></dt> 
<dd>Returns the dimensions of the JPEG <i>file</i> as a list of the horizontal and vertical pixel count. Throws an error if <i>file</i> is not a JPEG image.</dd> 
<dt><b>::jpeg::getThumbnail</b> <i>file</i></dt> 
<dd>This procedure will return the binary thumbnail image data, if a JPEG thumbnail is included in <i>file</i>, and the empty string otherwise. Note that it is possible to include thumbnails in formats other than JPEG although that is not common. The command finds thumbnails that are encoded in either the JFXX or EXIF segments of the JPEG information. If both are present the EXIF thumbnail will take precedence. Throws an error if <i>file</i> is not a JPEG image.</dd>
</dl> <pre>    set fh [open thumbnail.jpg w+]
    fconfigure $fh -translation binary -encoding binary
    puts -nonewline $fh [::jpeg::getThumbnail photo.jpg]
    close $fh
</pre> <dl> 
<dt><b>::jpeg::getExif</b> <i>file</i> ?<i>section</i>?</dt> 
<dd><i>section</i> must be one of <b>main</b> or <b>thumbnail</b>. The default is <b>main</b>. Returns a dictionary containing the EXIF information for the specified section. For example:  </dd>
</dl> <pre>    set exif {
	Make     Canon
	Model    {Canon DIGITAL IXUS}
	DateTime {2001:06:09 15:17:32}
    }
</pre> <dl> 
 
<dd>Throws an error if <i>file</i> is not a JPEG image.</dd>
</dl>
<dl> 
<dt><b>::jpeg::getExifFromChannel</b> <i>channel</i> ?<i>section</i>?</dt> 
<dd>This command is as per <b>::jpeg::getExif</b> except that it uses a previously opened channel. <i>channel</i> should be a seekable channel and <i>section</i> is as described in the documentation of <b>::jpeg::getExif</b>. <p><i>Note</i>: The jpeg parser expects that the start of the channel is the start of the image data. If working with an image embedded in a container file format it may be necessary to read the jpeg data into a temporary container: either a temporary file or a memory channel.</p> <p><i>Attention</i>: It is the resonsibility of the caller to close the channel after its use.</p> </dd> 
<dt><b>::jpeg::formatExif</b> <i>keys</i></dt> 
<dd>Takes a list of key-value pairs as returned by <b>getExif</b> and formats many of the values into a more human readable form. As few as one key-value may be passed in, the entire exif is not required.</dd>
</dl> <pre>    foreach {key val} [::jpeg::formatExif [::jpeg::getExif photo.jpg]] {
        puts &quot;$key: $val&quot;
    }
</pre>  <pre>    array set exif [::jpeg::getExif photo.jpg]
    puts &quot;max f-stop: [::jpeg::formatExif [list MaxAperture $exif(MaxAperture)]]
</pre> <dl> 
<dt><b>::jpeg::exifKeys</b></dt> 
<dd>Returns a list of the EXIF keys which are currently understood. There may be keys present in <b>getExif</b> data that are not understood. Those keys will appear in a 4 digit hexadecimal format.</dd> 
<dt><b>::jpeg::removeExif</b> <i>file</i></dt> 
<dd>Removes the Exif data segment from the specified file and replaces it with a standard JFIF segment. Throws an error if <i>file</i> is not a JPEG image.</dd> 
<dt><b>::jpeg::stripJPEG</b> <i>file</i></dt> 
<dd>Removes all metadata from the JPEG file leaving only the image. This includes comments, EXIF segments, JFXX segments, and application specific segments. Throws an error if <i>file</i> is not a JPEG image.</dd> 
<dt><b>::jpeg::getComments</b> <i>file</i></dt> 
<dd>Returns a list containing all the JPEG comments found in the <i>file</i>. Throws an error if <i>file</i> is not a valid JPEG image.</dd> 
<dt><b>::jpeg::addComment</b> <i>file</i> <i>text</i>...</dt> 
<dd>Adds one or more plain <i>text</i> comments to the JPEG image in <i>file</i>. Throws an error if <i>file</i> is not a valid JPEG image.</dd> 
<dt><b>::jpeg::removeComments</b> <i>file</i></dt> 
<dd>Removes all comments from the file specified. Throws an error if <i>file</i> is not a valid JPEG image.</dd> 
<dt><b>::jpeg::replaceComment</b> <i>file</i> <i>text</i></dt> 
<dd>Replaces the first comment in the file with the new <i>text</i>. This is merely a shortcut for <b>::jpeg::removeComments</b> and <b>::jpeg::addComment</b> Throws an error if <i>file</i> is not a valid JPEG image.</dd> 
<dt><b>::jpeg::debug</b> <i>file</i></dt> 
<dd>Prints everything we know about the given file in a nice format.</dd> 
<dt><b>::jpeg::markers</b> <i>channel</i></dt> 
<dd>This is an internal helper command, we document it for use by advanced users of the package. The argument <i>channel</i> is an open file handle positioned at the start of the first marker (usually 2 bytes). The command returns a list with one element for each JFIF marker found in the file. Each element consists of a list of the marker name, its offset in the file, and its length. The offset points to the beginning of the sections data, not the marker itself. The length is the length of the data from the offset listed to the start of the next marker.</dd>
</dl> <h2>LIMITATIONS</h2>
<p>can only work with files cant write exif data gps exif data not parsed makernote data not yet implemented</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>jpeg</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>comment, exif, image, jfif, jpeg, thumbnail</p> <h2>CATEGORY</h2>
<p>File formats</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2004-2005, Code: Aaron Faupell &lt;afaupell@users.sourceforge.net&gt;
Copyright (c) 2007, Code:  Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
Copyright (c) 2004-2009, Doc:  Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
Copyright (c) 2011, Code: Pat Thoyts &lt;patthoyts@users.sourceforge.net&gt;
</pre>

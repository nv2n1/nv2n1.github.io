---
title: "png(3)"
name: "png"
section: "3"
letter: "p"
url: "/docs/linux/man/3-png/"
description: "png – PNG querying and manipulation of meta data"
---

<p>png – PNG querying and manipulation of meta data</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require crc32</p><p>package require png ?0.4.1?</p><p>::png::validate file</p><p>::png::isPNG file</p><p>::png::imageInfo file</p><p>::png::getTimestamp file</p><p>::png::setTimestamp file time</p><p>::png::getComments file</p><p>::png::removeComments file</p><p>::png::addComment file keyword text</p><p>::png::addComment file keyword lang keyword2 text</p><p>::png::getPixelDimension file</p><p>::png::image file</p><p>::png::write file data</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides commands to query and modify PNG images. PNG stands for <i>Portable Network Graphics</i> and is specified at <i>http://www.libpng.org/pub/png/spec/1.2</i>.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::png::validate</b> <i>file</i></dt> 
<dd>Returns a value indicating if <i>file</i> is a valid PNG file. The file is checked for PNG signature, each chunks checksum is verified, existence of a data chunk is verified, first chunk is checked for header, last chunk is checked for ending. Things <i>not</i> checked for are: validity of values within a chunk, multiple header chunks, noncontiguous data chunks, end chunk before actual eof. This procedure can take lots of time. <p>Possible return values:</p> </dd>
</dl> <dl> 
<dt>OK</dt> 
<dd>File is a valid PNG file.</dd> 
<dt>SIG</dt> 
<dd>no/broken PNG signature.</dd> 
<dt>BADLEN</dt> 
<dd>corrupt chunk length.</dd> 
<dt>EOF</dt> 
<dd>premature end of file.</dd> 
<dt>NOHDR</dt> 
<dd>missing header chunk.</dd> 
<dt>CKSUM</dt> 
<dd>crc mismatch.</dd> 
<dt>NODATA</dt> 
<dd>missing data chunk(s).</dd> 
<dt>NOEND</dt> 
<dd>missing end marker.</dd>
</dl> <dl> 
<dt><b>::png::isPNG</b> <i>file</i></dt> 
<dd>Returns a boolean value indicating if the file <i>file</i> starts with a PNG signature. This is a much faster and less intensive check than <b>::png::validate</b> as it does not check if the PNG data is valid.</dd> 
<dt><b>::png::imageInfo</b> <i>file</i></dt> 
<dd>Returns a dictionary with keys <b>width</b>, <b>height</b>, <b>depth</b>, <b>color</b>, <b>compression</b>, <b>filter</b>, and <b>interlace</b>. The values are the associated properties of the PNG image in <i>file</i>. Throws an error if file is not a PNG image, or if the checksum of the header is invalid. For information on interpreting the values for the returned properties see <i>http://www.libpng.org/pub/png/spec/1.2/PNG-Chunks.html</i>.</dd> 
<dt><b>::png::getTimestamp</b> <i>file</i></dt> 
<dd>Returns the epoch time if a timestamp chunk is found in the PNG image contained in the <i>file</i>, otherwise returns the empty string. Does not attempt to verify the checksum of the timestamp chunk. Throws an error if the <i>file</i> is not a valid PNG image.</dd> 
<dt><b>::png::setTimestamp</b> <i>file</i> <i>time</i></dt> 
<dd>Writes a new timestamp to the <i>file</i>, either replacing the old timestamp, or adding one just before the data chunks if there was no previous timestamp. <i>time</i> is the new time in the gmt epoch format. Throws an error if <i>file</i> is not a valid PNG image.</dd> 
<dt><b>::png::getComments</b> <i>file</i></dt> 
<dd>Currently supports only uncompressed comments. Does not attempt to verify the checksums of the comment chunks. Returns a list where each element is a comment. Each comment is itself a list. The list for a plain text comment consists of 2 elements: the human readable keyword, and the text data. A unicode (international) comment consists of 4 elements: the human readable keyword, the language identifier, the translated keyword, and the unicode text data. Throws an error if <i>file</i> is not a valid PNG image.</dd> 
<dt><b>::png::removeComments</b> <i>file</i></dt> 
<dd>Removes all comments from the PNG image in <i>file</i>. Beware - This uses memory equal to the file size minus comments, to hold the intermediate result. Throws an error if <i>file</i> is not a valid PNG image.</dd> 
<dt><b>::png::addComment</b> <i>file</i> <i>keyword</i> <i>text</i></dt> 
<dd>Adds a plain <i>text</i> comment to the PNG image in <i>file</i>, just before the first data chunk. Will throw an error if no data chunk is found. <i>keyword</i> has to be less than 80 characters long to conform to the PNG specification.</dd> 
<dt><b>::png::addComment</b> <i>file</i> <i>keyword</i> <i>lang</i> <i>keyword2</i> <i>text</i></dt> 
<dd>Adds a unicode (international) comment to the PNG image in <i>file</i>, just before the first data chunk. Will throw an error if no data chunk is found. <i>keyword</i> has to be less than 80 characters long to conform to the PNG specification. <i>keyword2</i> is the translated <i>keyword</i>, in the language specified by the language identifier <i>lang</i>.</dd> 
<dt><b>::png::getPixelDimension</b> <i>file</i></dt> 
<dd>Returns a dictionary with keys <b>ppux</b>, <b>ppuy</b> and <b>unit</b> if the information is present. Otherwise, it returns the empty string. <p>The values of <b>ppux</b> and <b>ppuy</b> return the pixel per unit value in X or Y direction.</p> <p>The allowed values for key <b>unit</b> are <b>meter</b> and <b>unknown</b>. In the case of meter, the dpi value can be calculated by multiplying with the conversion factor <b>0.0254</b>.</p> </dd> 
<dt><b>::png::image</b> <i>file</i></dt> 
<dd>Given a PNG file returns the image in the list of scanlines format used by Tk_GetColor.</dd> 
<dt><b>::png::write</b> <i>file</i> <i>data</i></dt> 
<dd>Takes a list of scanlines in the Tk_GetColor format and writes the represented image to <i>file</i>.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>png</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>comment, image, png, timestamp</p> <h2>CATEGORY</h2>
<p>File formats</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2004, Code: Aaron Faupell &lt;afaupell@users.sourceforge.net&gt;
Copyright (c) 2004, Doc:  Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>

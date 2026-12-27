---
title: "Image::ExifTool::Photoshop(3)"
name: "image-exiftool-photoshop"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-exiftool-photoshop/"
description: "Image::ExifTool::Photoshop – Read/write Photoshop IRB meta information"
---

<p>Image::ExifTool::Photoshop – Read/write Photoshop IRB meta information</p> <h2>SYNOPSIS</h2>
<pre><code>This module is loaded automatically by Image::ExifTool when required.</code></pre><h2>DESCRIPTION</h2>
<p>Photoshop writes its own format of meta information called a Photoshop IRB resource which is located in the APP13 record of JPEG files. This module contains the definitions to read this information.</p> <h2>NOTES</h2>
<p>Photoshop IRB blocks may have an associated resource name. These names are usually just an empty string, but if not empty they are displayed in the verbose level 2 (or greater) output. A special &quot;SetResourceName&quot; flag may be set to '1' in the tag information hash to cause the resource name to be appended to the value when extracted. If this is done, the returned value has the form &quot;VALUE/#NAME#/&quot;. When writing, the writer routine looks for this syntax (if &quot;SetResourceName&quot; is defined), and and uses the embedded name to set the name of the new resource. This allows the resource names to be preserved when copying Photoshop information via user-defined tags.</p> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>REFERENCES</h2>
<dl> 
<dt>&lt;http://www.fine-view.com/jp/lab/doc/ps6ffspecsv2.pdf&gt;</dt> 
 
<dt>&lt;http://www.ozhiker.com/electronics/pjmt/jpeg_info/irb_jpeg_qual.html&gt;</dt> 
 
<dt>&lt;http://www.fileformat.info/format/psd/egff.htm&gt;</dt> 
 
<dt>&lt;http://libpsd.graphest.com/files/Photoshop%20File%20Formats.pdf&gt;</dt> 
 
<dt>&lt;http://www.adobe.com/devnet-apps/photoshop/fileformatashtml/&gt;</dt> 

</dl> <h2>SEE ALSO</h2>
<p>&quot;Photoshop Tags&quot; in Image::ExifTool::TagNames, <b>Image::ExifTool</b>(3pm), <b>Image::MetaData::JPEG</b>(3pm)</p>

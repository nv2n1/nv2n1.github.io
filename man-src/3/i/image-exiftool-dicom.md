---
title: "Image::ExifTool::DICOM(3)"
name: "image-exiftool-dicom"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-exiftool-dicom/"
description: "Image::ExifTool::DICOM – Read DICOM and ACR-NEMA medical images"
---

<p>Image::ExifTool::DICOM – Read DICOM and ACR-NEMA medical images</p> <h2>SYNOPSIS</h2>
<pre><code>This module is used by Image::ExifTool</code></pre><h2>DESCRIPTION</h2>
<p>This module contains routines required by Image::ExifTool to extract meta information from DICOM (Digital Imaging and Communications in Medicine) DCM and ACR-NEMA (American College of Radiology - National Electrical Manufacturer's Association) ACR medical images.</p> <h2>NOTES</h2>
<p>Images compressed using the DICOM deflated transfer syntax will be decoded if Compress::Zlib is installed.</p>
<p>No translation of special characters sets is done.</p> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>REFERENCES</h2>
<dl> 
<dt>&lt;http://medical.nema.org/&gt;</dt> 
 
<dt>&lt;http://www.sph.sc.edu/comd/rorden/dicom.html&gt;</dt> 
 
<dt>&lt;http://www.dclunie.com/&gt;</dt> 
 
<dt>&lt;http://www.gehealthcare.com/usen/interoperability/dicom/docs/2258357r3.pdf&gt;</dt> 

</dl> <h2>SEE ALSO</h2>
<p>&quot;DICOM Tags&quot; in Image::ExifTool::TagNames, <b>Image::ExifTool</b>(3pm)</p>

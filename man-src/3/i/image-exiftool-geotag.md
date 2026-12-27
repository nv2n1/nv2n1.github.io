---
title: "Image::ExifTool::Geotag(3)"
name: "image-exiftool-geotag"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-exiftool-geotag/"
description: "Image::ExifTool::Geotag – Geotagging utility routines"
---

<p>Image::ExifTool::Geotag – Geotagging utility routines</p> <h2>SYNOPSIS</h2>
<pre><code>This module is used by Image::ExifTool</code></pre><h2>DESCRIPTION</h2>
<p>This module loads GPS track logs, interpolates to determine position based on time, and sets new GPS values for geotagging images. Currently supported formats are GPX, NMEA RMC/GGA/GLL/GSA/ZDA, KML, IGC, Garmin XML and TCX, Magellan PMGNTRK, Honeywell PTNTHPR, Bramor gEO, Winplus Beacon text, GPS/IMU CSV, DJI/Columbus/ExifTool CSV format and 3 different Google JSON formats.</p>
<p>Methods in this module should not be called directly. Instead, the Geotag feature is accessed by writing the values of the ExifTool Geotag, Geosync and Geotime tags (see the Extra Tags in the tag name documentation).</p> <h2>NOTES</h2>
<p>To take advantage of attitude information in the PTNTHPR NMEA sentence, the user-defined tag GPSRoll, must be active.</p> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>REFERENCES</h2>
<dl> 
<dt>&lt;http://www.topografix.com/GPX/1/1/&gt;</dt> 
 
<dt>&lt;http://www.gpsinformation.org/dale/nmea.htm#GSA&gt;</dt> 
 
<dt>&lt;http://code.google.com/apis/kml/documentation/kmlreference.html&gt;</dt> 
 
<dt>&lt;http://www.fai.org/gliding/system/files/tech_spec_gnss.pdf&gt;</dt> 

</dl> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Lionel Genet for the ability to read IGC format track logs.</p> <h2>SEE ALSO</h2>
<p>&quot;Extra Tags&quot; in Image::ExifTool::TagNames, <b>Image::ExifTool</b>(3pm)</p>

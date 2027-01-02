---
title: "utm2ll(1)"
name: "utm2ll"
section: "1"
letter: "u"
url: "/docs/linux/man/1-utm2ll/"
description: "utm2ll – Convert UTM coordinates to Latitude and Longitude."
---

<p>utm2ll – Convert UTM coordinates to Latitude and Longitude.</p>

 <h2>SYNOPSIS</h2>
<p>utm2ll zone easting northing</p><p>zone is UTM zone 1 thru 60 with optional latitudinal band.</p><p>easting is x coordinate in meters.</p><p>northing is y coordinate in meters.</p><h2>DESCRIPTION</h2>
<p><b>ll2utm</b> converts UTM coordinates to latitude and longitude.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt>None.</dt> 

</dl> <h2>EXAMPLES</h2>
<p><b>utm2ll 19T 306130 4726010</b></p>
<p>latitude = 42.662139, longitude = -71.365553</p>

 <h2>SEE ALSO</h2>
<p>More detailed information is in the PDF files at https://github.com/wb2osz/direwolf/tree/master/doc/.</p>
<p>Applications in this package: aclients, atest, decode_aprs, direwolf, gen_packets, kissutil, ll2utm, log2gpx, text2tt, tt2text, utm2ll</p>

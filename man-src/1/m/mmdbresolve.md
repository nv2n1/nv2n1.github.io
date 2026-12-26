---
title: "mmdbresolve(1)"
name: "mmdbresolve"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mmdbresolve/"
description: "mmdbresolve – Read IPv4 and IPv6 addresses and print their IP geolocation information."
---

<p>mmdbresolve – Read IPv4 and IPv6 addresses and print their IP geolocation information.</p> <h2>SYNOPSIS</h2>
<p>mmdbresolve [ -v ]</p><p>mmdbresolve [ -h ]</p><p>mmdbresolve -f &lt;dbfile&gt; [ -f &lt;dbfile&gt; ] ...</p><h2>DESCRIPTION</h2>
<p><b>mmdbresolve</b> reads IPv4 and IPv6 addresses on stdin and prints their IP geolocation information on stdout. Each input line must contain exactly one address. Output is in INI format, with a section delimiter named after the query address followed by a set of &quot;key: value&quot; pairs. A comment beginning with &quot;# End&quot; is appended to each section.</p>
<p>At startup an &quot;[init]&quot; section is printed that shows the status of each database and of mmdbresolve itself.</p> <h2>OPTIONS</h2>
<p>-v</p>
<p>Print version information and exit.</p>
<p>-h</p>
<p>Print help information and exit.</p>
<p>-f</p>
<p>Path to a MaxMind Database file. Multiple databases may be specified.</p> <h2>EXAMPLES</h2>
<p>To resolve a single address:</p>
 <pre>echo 4.4.4.4 | mmdbresolve -f /usr/share/GeoIP/GeoLite2-City.mmdb</pre> <p><b>Example output</b></p>
 <pre>[init]
db.0.path: /usr/share/GeoIP/GeoLite2-City.mmdb
db.0.status: OK
mmdbresolve.status: true
# End init
[4.4.4.4]
# GeoLite2-City
country.iso_code: US
country.names.en: United States
location.latitude: 37.751000
location.longitude: -97.822000
# End 4.4.4.4</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-wireshark/">wireshark</a>(1), <a href="/docs/linux/man/1-tshark/">tshark</a>(1)</p> <h2>NOTES</h2>
<p><b>mmdbresolve</b> is part of the <b>Wireshark</b> distribution. The latest version of <b>Wireshark</b> can be found at <i></i> &lt;https://www.wireshark.org&gt;.</p>
<p>HTML versions of the Wireshark project man pages are available at <i></i> &lt;https://www.wireshark.org/docs/man-pages&gt;.</p> <h2>AUTHORS</h2>
<p><b>Original Author</b> <br/> Gerald Combs &lt;gerald[AT]wireshark.org&gt;</p>

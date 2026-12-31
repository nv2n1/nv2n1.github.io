---

title: "geoiplookup(1)"
name: "geoiplookup"
section: "1"
letter: "g"
url: "/docs/linux/man/1-geoiplookup/"
description: "geoiplookup – look up country using IP Address or hostname"
---

<p>geoiplookup – look up country using IP Address or hostname</p> <h2>SYNOPSIS</h2>
<pre><code>geoiplookup [-d directory] [-f filename] [-v] &lt;ipaddress|hostname&gt;</code></pre><h2>DESCRIPTION</h2>
<p>geoiplookup uses the GeoIP library and database to find the Country that an IP address or hostname originates from.</p>
<p>For example</p>
<p><i>geoiplookup 80.60.233.195</i></p>
<p>will find the Country that 80.60.233.195 originates from, in the following format:</p>
<p><i>NL, Netherlands</i></p> <h2>OPTIONS</h2>
<dl> 
<dt>-f</dt> 
<dd>Specify a custom path to a single GeoIP datafile.</dd> 
<dt>-d</dt> 
<dd>Specify a custom directory containing GeoIP datafile(s). By default geoiplookup looks in /usr/share/GeoIP</dd> 
<dt>-v</dt> 
<dd>Lists the date and build number for the GeoIP datafile(s).</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by T.J. Mather</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;support@maxmind.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2016 MaxMind, Inc.</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-geoipupdate/">geoipupdate</a>(1), <a href="/docs/linux/man/1-nslookup/">nslookup</a>(1).</p>

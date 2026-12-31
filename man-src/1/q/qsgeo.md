---

title: "qsgeo(1)"
name: "qsgeo"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qsgeo/"
description: "qsgeo – an utility to lookup a client's country code."
---

<p>qsgeo – an utility to lookup a client's country code.</p> <h2>SYNOPSIS</h2>
<pre><code>qsgeo -d &lt;path&gt; [-l] [-s] [-ip &lt;ip&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Use this utility to resolve the country codes of IP addresses within existing log files. The utility reads the log file data from stdin and writes them, with the injected country code, to stdout.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-d &lt;path&gt;</dt> 
<dd>Specifies the path to the geographical database files (CSV file containing IP address ranges and country codes).</dd> 
<dt>-s</dt> 
<dd>Writes a summary of the requests per country only.</dd> 
<dt>-l</dt> 
<dd>Writes the database to stdout (ignoring stdin) inserting local (127.*) and private (10.*, 172.16*, 192.168.*) network addresses.</dd> 
<dt>-ip &lt;ip&gt;</dt> 
<dd>Resolves a single IP address instead of processing a log file.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Reading the file access.log and adding the country code to the IP address field:</p>
<p> <br/> cat access.log | qsgeo -d GeoIPCountryWhois.csv</p>
<p>Reading the file access.log and showing a summary only:</p>
<p> <br/> cat access.log | qsgeo -d GeoIPCountryWhois.csv -s</p>
<p>Resolving a single IP address:</p>
<p> <br/> qsgeo -d GeoIPCountryWhois.csv -ip 192.84.12.23</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-qslog/">qslog</a>(1), qsre(1), qsrespeed(1)</p> <h2>AUTHOR</h2>
<p>Pascal Buchbinder, http://mod-qos.sourceforge.net/</p>

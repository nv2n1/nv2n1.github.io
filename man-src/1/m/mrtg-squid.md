---

title: "mrtg-squid(1)"
name: "mrtg-squid"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mrtg-squid/"
description: "mrtg-squid – using mrtg to monitor Squid"
---

<p>mrtg-squid – using mrtg to monitor Squid</p> <h2>DESCRIPTION</h2>
<p>Squid 2.3 knows SNMP and you can therefore use mrtg to monitor it quite easily.</p>
<p>I have made some modifications to mrtg which simplify this. My work is based on earlier modification made by: matija.grabnar@arnes.si and kostas@nlanr.net.</p> <h2>MODIFICATIONS</h2>
<p>I added new code for displaying correct units to the previous patches &quot;perminute&quot; and &quot;perhour&quot; (&quot;option&quot; tokens), which allows other measurement in addition to &quot;persecond&quot;.</p>
<p>Then I created a new option token &quot;dorelpercent&quot; which allows the calculation of the percentage of IN-stream / OUT-stream on the fly and then displays it on a fixed scale from 0% to 100%. For my requirements, this does good work. Maybe someone wants a floating scale. It should not be a problem to implement it, too (but give me an option to keep my fixed scale). If IN-stream is always less than OUT-stream both lines (OUT-stream and relative percent) are always displayed on top of IN-stream bulk. Otherwise this option makes no sense. With this option you can display hitrates, errorrates (for router monitoring: rel. droprates) easily now.</p>
<p>If you use this options please consider that you need a 5th colourname/value pair in your Colours statements!</p>
<p>Due to some discussion on this list, I have implemented two tokens too:</p>
<p>&quot;kilo&quot; and &quot;kMG&quot;</p>
<p>&quot;kilo&quot; should contain the value of k (1000 or 1024), where 1000 is the default.</p>
<p>&quot;kMG&quot; is a comma separated list of multiplier prefixes, used instead of &quot;&quot;, &quot;k&quot;, &quot;M&quot;, &quot;G&quot;, &quot;T&quot; on the MRTG display. Leave the place free, if you want no prefix.</p>
<p>Also an incomplete list of OIDs for the new SQUID release is added.</p>
<p>You may need to turn on snmp_port in squid.conf to as it is disabled by default.</p>
<p>I hope you enjoy it.</p> <h2>CONFIG EXAMPLE</h2>
<p>First load the squid mib</p>

<pre> LoadMIBs: /usr/share/squid/mib.txt
</pre>
<p>You can measure responsetimes in ms and display it with MRTG correctly with:</p>

<pre> kMG[measure-ms]: m,,k,M,G,T
 short[measure-ms]: s
</pre>
<p>You can display now MB/s as 1024*1024 B/s with:</p>

<pre> kilo[volume]: 1024
</pre>
<p>Assuming you're not running squid's SNMP on the default snmp port, you need to include a port number in your target line:</p>

<pre> Target[proxy-hit]: cacheHttpHits&amp;cacheProtoClientHttpRequests:public@localhost:3401
</pre>
<p>A sample config for squid:</p>

<pre> Target[proxy-hit]: cacheHttpHits&amp;cacheProtoClientHttpRequests:public@proxy
 Title[proxy-hit]: HTTP Hits
 PageTop[proxy-hit]: &lt;H2&gt;proxy Cache Statistics: HTTP Hits / Requests&lt;/H2&gt;
 Suppress[proxy-hit]: y
 LegendI[proxy-hit]:  HTTP hits
 LegendO[proxy-hit]:  HTTP requests
 Legend1[proxy-hit]:  HTTP hits
 Legend2[proxy-hit]:  HTTP requests
 YLegend[proxy-hit]: perminute
 ShortLegend[proxy-hit]: req/min
 Options[proxy-hit]: nopercent, perminute, dorelpercent
 Target[proxy-srvkbinout]: cacheServerInKb&amp;cacheServerOutKb:public@proxy
 Title[proxy-srvkbinout]: Cache Server Traffic In / Out
 PageTop[proxy-srvkbinout]: &lt;H2&gt;Cache Statistics: Server traffic volume (In/Out) &lt;/H2&gt;
 Suppress[proxy-srvkbinout]: y
 LegendI[proxy-srvkbinout]:  Traffic In
 LegendO[proxy-srvkbinout]:  Traffic Out
 Legend1[proxy-srvkbinout]:  Traffic In
 Legend2[proxy-srvkbinout]:  Traffic Out
 YLegend[proxy-srvkbinout]: per minute
 ShortLegend[proxy-srvkbinout]: b/min
 kMG[proxy-srvkbinout]: k,M,G,T
 kilo[proxy-srvkbinout]: 1024
 Options[proxy-srvkbinout]: nopercent, perminute
</pre> <h2>AUTHOR</h2>
<p>Andreas Papst &lt;andreas.papst@univie.ac.at&gt; Dirk-LXder Kreie &lt;deelkar@gmx.de&gt; Chris Chiappa &lt;chris+debian@chiappa.net&gt;</p>

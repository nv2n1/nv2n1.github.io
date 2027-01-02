---
title: "simgrid_update_xml(1)"
name: "simgrid_update_xml"
section: "1"
letter: "s"
url: "/docs/linux/man/1-simgrid_update_xml/"
description: "simgrid_update_xml – updates SimGrid XML files to latest version"
---

<p>simgrid_update_xml – updates SimGrid XML files to latest version</p> <h2>SYNOPSIS</h2>
<pre><code>simgrid_update_xml xml_file</code></pre><h2>DESCRIPTION</h2>
<p>simgrid_update_xml updates the SimGrid XML file passed as argument. The file is modified in place, without any kind of backup. You may want to save a copy before running the script.</p>
<p>In SimGrid XML files, the standard version is indicated in the version attribute of the platform tag. Current version is 4. Here is a list of major changes in each version.</p>
<dl> 
<dt><b>Version 0:</b> Used before SimGrid 3.3</dt> 
 
<dt><b>Version 1:</b> Introduced in SimGrid 3.3</dt> 

</dl> <ul> <li>The version attribute of platform were added to allow file versioning.</li> <li>The link bandwidth changed from Mb/s to b/s; and the CPU power were changed from MFlop/s to Flop/s</li>
</ul> 
<dl> 
<dt><b>Version 2:</b> Introduced in SimGrid 3.4</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Several tags were renamed:  <pre>  CPU -&gt; HOST
  NETWORK_LINK -&gt; LINK
  ROUTE_ELEMENT -&gt;  LINK_CTN
  PLATFORM_DESCRIPTION -&gt; PLATFORM
    </pre> </dd>
</dl> 
<dl> 
<dt><b>Version 3:</b> Introduced in SimGrid 3.5</dt> 

</dl> <ul> <li>The AS tag were introduced. Every platform should now contain an englobing AS tag.</li> <li>Routes are now symmetric by default.</li> <li>Several tags were renamed (for sake of XML sanity):  <pre>  LINK:CTN -&gt; LINK_CTN
  TRACE:CONNECT -&gt; TRACE_CONNECT
    </pre> </li>
</ul> 
<dl> 
<dt><b>Version 4:</b> Introduced in SimGrid 3.13</dt> 

</dl> <ul> <li>Rename the attributes describing the amount of flop that a host / peer / cluster / cabinet can deliver per second.  <pre>  &lt;host power=...&gt; -&gt; &lt;host speed=...&gt;
    </pre> </li> <li>In &lt;trace_connect&gt;, attribute kind=&quot;POWER&quot; is now kind=&quot;SPEED&quot;.</li> <li>The DOCTYPE points to the right URL.</li> <li>Units are now mandatory in attributes. USE THE SCRIPT sg_xml_unit_converter.py TO CONVERT THIS  <pre>     - speed. Old default: 'f' or 'flops'. Also defined:
        'Yf',         'Zf',         'Ef',       'Pf',        'Tf',        'Gf',        'Mf',        'kf'
        'yottaflops', 'zettaflops', 'exaflops', 'petaflops', 'teraflops', 'gigaflops', 'megaflops', 'kiloflops'
     - bandwidth. Old default: 'Bps' bytes per second (or 'bps' but 1 Bps = 8 bps)
       Also defined in bytes: 'TiBps', 'GiBps', 'MiBps', 'KiBps', 'TBps', 'GBps', 'MBps', 'kBps', 'Bps'
       And the same in bits:  'Tibps', 'Gibps', 'Mibps', 'Kibps', 'Tbps', 'Gbps', 'Mbps', 'kbps', 'bps'
     - latency. Old default: 's' second. Also defined:
       'w' week, 'd' day, 'h' hour, 'm' minute, 'ms' millisecond, 'us' microsecond, 'ns' nanosecond, 'ps' picosecond
    </pre> </li>
</ul> 
<dl> 
<dt><b>Version 4.1:</b> Introduced in SimGrid 3.16 (this is the current version).</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Rename a few tags, but in a backward-compatible manner: the old names are still accepted.  <pre>  AS            -&gt; zone
  ASroute       -&gt; zoneRoute
  bypassAsRoute -&gt; bypassZoneRoute
  process       -&gt; actor
    </pre> </dd>
</dl> 
<dl> 
<dt>Other backward-compatible changes (old syntax is still accepted) for which we did not bump the DTD version:</dt> 

</dl> <ul> <li>Rename the FULLDUPLEX sharing into SPLITDUPLEX.</li> <li>In &lt;host&gt; and &lt;peer&gt;, rename the 'availability_file' attribute into 'speed_file'.</li>
</ul>  <h2>AUTHORS</h2>
<pre> The SimGrid team
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2006-2025. The SimGrid Team. All rights reserved.</p>
<p>This program is free software; you may redistribute it and/or modify it under the terms of GNU LGPL (v2.1) license.</p>

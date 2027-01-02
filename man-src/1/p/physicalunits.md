---
title: "physicalunits(1)"
name: "physicalunits"
section: "1"
letter: "p"
url: "/docs/linux/man/1-physicalunits/"
description: "physicalunits – encodes and de-codes physical units a according to ISO/IEEE 11073-10101:2004 Tables A6.1 and A6.3 physicalunits was formerly also known under \"pu\"."
---

<p>physicalunits – encodes and de-codes physical units a according to ISO/IEEE 11073-10101:2004 Tables A6.1 and A6.3 <br/> physicalunits was formerly also known under &quot;pu&quot;.</p>
 <h2>SYNOPSIS</h2>
<pre><code>physicalunits [units_or_codes]</code></pre><h2>DESCRIPTION</h2>
<p>The output returns the &lt;physical unit&gt;:&lt;TAB&gt;&lt;decimal code&gt;&lt;TAB&gt;&lt;hexadecimal code&gt;&lt;TAB&gt;&lt;scaling&gt;&lt;TAB&gt;&lt;physical unit w/o prefix&gt;, where &lt;TAB&gt; represents the character ascii(9)</p>
 <h2>Examples:</h2><p> Encoding of &quot;microVolts&quot;, using text representation, decimal encoding and hexadecimal encoding: <br/> physicalunits mV <br/> uV	4275	0x10b3	1e-06	V</p>
<p> <br/> physicalunits 4275 <br/> uV	4275	0x10b3	1e-06	V</p>
<p> <br/> physicalunits 0x10b3 <br/> uV	4275	0x10b3	1e-06	V</p>
<p> <br/> Text representation containing spaces need to be quoted <br/> physicalunits &quot;kg l-1&quot; <br/> kg l-1	2051	0x0803	1000	g l-1</p>
<p> <br/> A list of units can be converted using multiple input arguments <br/> physicalunits mV nA 4180 kg dag degree rpm &quot;mol mol-1&quot; &quot;kg l-1&quot; <br/> mV	4274	0x10b2	0.001	V <br/> nA	4180	0x1054	1e-09	A <br/> nA	4180	0x1054	1e-09	A <br/> kg	1731	0x06c3	1000	g <br/> dag	1729	0x06c1	10	g <br/> degree	736	0x02e0	1	degree <br/> rpm	6816	0x1aa0	1	rpm <br/> mol mol-1	864	0x0360	1	mol mol-1 <br/> kg l-1	2051	0x0803	1000	g l-1</p>
<p> <br/> physicalunits `seq 0 65535` |grep -v nan |grep -v null <br/> shows s complete table of defined units</p>
 <h2>AUTHOR</h2>
<p>Alois Schloegl</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;biosig-general@lists.sourceforge.net&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008-2019 Alois Schloegl License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
 <h2>RESOURCES</h2>
<p>https://biosig.sourceforge.io</p>

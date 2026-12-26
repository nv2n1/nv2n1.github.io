---
title: "checkrad(5)"
name: "checkrad"
section: "5"
letter: "c"
url: "/docs/linux/man/5-checkrad/"
description: "checkrad – - See if a user is (still) logged in on a certain port."
---

<p>checkrad -- See if a user is (still) logged in on a certain port.</p> <h2>SYNOPSIS</h2>
<pre><code>checkrad [-d] nas-type nas-ip nas-port login session-id</code></pre><h2>DESCRIPTION</h2>
<p><b>Checkrad</b> is used by the radius server to check if its idea of a user logged in on a certain port/NAS is correct if a double login is detected.</p>
<p>Returns: 0 = no duplicate, 1 = duplicate, &gt;1 = error.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-d</dt> 
<dd>Enable printing of debugging information.  </dd> 
<dt>nas-type</dt> 
<dd>Type of port/NAS. Can be one of:  </dd>
</dl> <ul> <li>ascend</li> <li>bay</li> <li>cisco</li> <li>cisco_l2tp</li> <li>computone</li> <li>cvx</li> <li>digitro</li> <li>dot1x</li> <li>livingston</li> <li>max40xx</li> <li>mikrotik</li> <li>mikrotik_snmp</li> <li>multitech</li> <li>netserver</li> <li>other</li> <li>pathras</li> <li>patton</li> <li>portslave</li> <li>pr3000</li> <li>pr4000</li> <li>redback</li> <li>tc</li> <li>usrhiper</li> <li>versanet</li>
</ul>
<p>The &quot;other&quot; type cause <b>checkrad</b> to skip any check and always returns 1.</p> 

<dl> 
<dt>nas-ip</dt> 
<dd>IP address of the NAS to check.  </dd> 
<dt>nas-port</dt> 
<dd>The NAS port to check (may be ignored by some nas-type).  </dd> 
<dt>login</dt> 
<dd>The login name to check.  </dd> 
<dt>session-id</dt> 
<dd>Session to check. (actually ignored by all nas-type)  </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-radiusd/">radiusd</a>(8)</p>
 <h2>AUTHOR</h2>
<p>Written by Miquel van Smoorenburg, miquels@cistron.nl.</p>
<p>This manual page was written by Marco Nenciarini &lt;mnencia@debian.org&gt; for the Debian project (but may be used by others).</p>

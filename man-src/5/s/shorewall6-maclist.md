---
title: "shorewall6-maclist(5)"
name: "shorewall6-maclist"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall6-maclist/"
description: "maclist – Shorewall MAC Verification file"
---

<p>maclist – Shorewall MAC Verification file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/shorewall[6]/maclist</code></pre><h2>DESCRIPTION</h2>
<p>This file is used to define the MAC addresses and optionally their associated IP addresses to be allowed to use the specified interface. The feature is enabled by using the <b>maclist</b> option in the <b>shorewall-interfaces</b>[1](5) or <b>shorewall-hosts</b>[2](5) configuration file.</p>
<p>The columns in the file are as follows (where the column name is followed by a different name in parentheses, the different name is used in the alternate specification syntax).</p>
<p><b>DISPOSITION</b> - {<b>ACCEPT</b>|<b>DROP</b>|<b>REJECT</b>}[<b>:</b><i>log-level</i>]</p>
<p><b>ACCEPT</b> or <b>DROP</b> (if MACLIST_TABLE=filter in <b>shorewall.conf</b>[3](5), then REJECT is also allowed). If specified, the <i>log-level</i> causes packets matching the rule to be logged at that level.</p>
<p><b>INTERFACE</b> - <i>interface</i></p>
<p>Network <i>interface</i> to a host.</p>
<p><b>MAC</b> - <i>address</i></p>
<p>MAC <i>address</i> of the host -- you do not need to use the Shorewall format for MAC addresses here. If <b>IP ADDRESSES</b> is supplied then <b>MAC</b> can be supplied as a dash (<b>-</b>)</p>
<p><b>IP ADDRESSES</b> (addresses) - [<i>address</i>[<b>,</b><i>address</i>]...]</p>
<p>Optional - if specified, both the MAC and IP address must match. This column can contain a comma-separated list of host and/or subnet addresses. If your kernel and iptables have iprange match support then IP address ranges are also allowed. Similarly, if your kernel and iptables include ipset support than set names (prefixed by &quot;+&quot;) are also allowed.</p> <h2>FILES</h2>
<p>/etc/shorewall/maclist</p>
<p>/etc/shorewall6/maclist</p> <h2>SEE ALSO</h2>
<p><b>https://shorewall.org/MAC_Validation.html</b>[4]</p>
<p><b>https://shorewall.org/configuration_file_basics.htm#Pairs</b>[5]</p>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>shorewall-interfaces</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-interfaces.html</p>
<dl> 
<dt> 2.</dt> 
<dd>shorewall-hosts</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-hosts.html</p>
<dl> 
<dt> 3.</dt> 
<dd>shorewall.conf</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall.conf.html</p>
<dl> 
<dt> 4.</dt> 
<dd>https://shorewall.org/MAC_Validation.html</dd>
</dl>
<p>https://shorewall.org/MAC_Validation.html</p>
<dl> 
<dt> 5.</dt> 
<dd>https://shorewall.org/configuration_file_basics.htm#Pairs</dd>
</dl>
<p>https://shorewall.org/configuration_file_basics.htm#Pairs</p>

---
title: "ip6tables-apply(8)"
name: "ip6tables-apply"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ip6tables-apply/"
description: "iptables-apply – a safer way to update iptables remotely"
---

<p>iptables-apply – a safer way to update iptables remotely</p> <h2>SYNOPSIS</h2>
<pre><code>iptables-apply [-hV] [-t timeout]
    [-w savefile] {[rulesfile]|-c [runcmd]}</code></pre><h2>DESCRIPTION</h2>
<p>iptables-apply will try to apply a new rulesfile (as output by iptables-save, read by iptables-restore) or run a command to configure iptables and then prompt the user whether the changes are okay. If the new iptables rules cut the existing connection, the user will not be able to answer affirmatively. In this case, the script rolls back to the previous working iptables rules after the timeout expires.</p>
<p>Successfully applied rules can also be written to savefile and later used to roll back to this state. This can be used to implement a store last good configuration mechanism when experimenting with an iptables setup script: iptables-apply -w /etc/network/iptables.up.rules -c /etc/network/iptables.up.run</p>
<p>When called as ip6tables-apply, the script will use ip6tables-save/-restore and IPv6 default values instead. Default value for rulesfile is '/etc/network/iptables.up.rules'.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b> <i>seconds</i>, <b>--timeout</b> <i>seconds</i></dt> 
<dd>Sets the timeout in seconds after which the script will roll back to the previous ruleset (default: 10).</dd> 
<dt><b>-w</b> <i>savefile</i>, <b>--write</b> <i>savefile</i></dt> 
<dd>Specify the savefile where successfully applied rules will be written to (default if empty string is given: /etc/network/iptables.up.rules).</dd> 
<dt><b>-c</b> <i>runcmd</i>, <b>--command</b> <i>runcmd</i></dt> 
<dd>Run command runcmd to configure iptables instead of applying a rulesfile (default: /etc/network/iptables.up.run).</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage information.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-iptables-restore/">iptables-restore</a></b>(8), <b><a href="/docs/linux/man/8-iptables-save/">iptables-save</a></b>(8), <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8).</p> <h2>LEGALESE</h2>
<p>Original iptables-apply - Copyright 2006 Martin F. Krafft &lt;madduck@madduck.net&gt;. Version 1.1 - Copyright 2010 GW &lt;gw.2010@tnode.com or http://gw.tnode.com/&gt;.</p>
<p>This manual page was written by Martin F. Krafft &lt;madduck@madduck.net&gt; and extended by GW &lt;gw.2010@tnode.com or http://gw.tnode.com/&gt;.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the Artistic License 2.0.</p>

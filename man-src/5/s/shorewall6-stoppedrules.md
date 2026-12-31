---
title: "shorewall6-stoppedrules(5)"
name: "shorewall6-stoppedrules"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall6-stoppedrules/"
description: "stoppedrules – The Shorewall file that governs what traffic flows through the firewall while it is in the 'stopped' state."
---

<p>stoppedrules – The Shorewall file that governs what traffic flows through the firewall while it is in the 'stopped' state.</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/shorewall[6]/stoppedrules</code></pre><h2>DESCRIPTION</h2>
<p>This file is used to define the hosts that are accessible when the firewall is stopped or is being stopped.</p>

<p><br/>
<b>Warning</b>
</p><p>Changes to this file do not take effect until after the next <b>shorewall start</b>, <b>shorewall reload</b>, <b>shorewall restart</b>, or <b>shorewall compile</b> command.</p>
 <p>The columns in the file are as follows (where the column name is followed by a different name in parentheses, the different name is used in the alternate specification syntax).</p>
<p><b>ACTION</b> - <b>ACCEPT|NOTRACK|DROP</b></p>
<p>Determines the disposition of the packet.</p><p><b>ACCEPT</b> means that the packet will be accepted.</p>
<p><b>NOTRACK</b> indicates that no conntrack entry should be created for the packet. <b>NOTRACK</b> does not imply <b>ACCEPT</b>.</p>
<p><b>DROP</b> was added in Shorewall 4.6.0 and causes the packet to be dropped in the raw table's PREROUTING chain.</p> <p><b>SOURCE</b> - [<b>-</b>|[$FW|<i>interface</i>]|[{$FW|interface}[<i>:address</i>[,<i>address</i>]...]]|[<i>address</i>[,<i>address</i>]...]</p>
<p><b>$FW</b> matches packets originating on the firewall itself, while <i>interface</i> specifies packets arriving on the named interface.</p><p>This column may also include a comma-separated list of IP/subnet addresses. If your kernel and iptables include iprange match support, IP address ranges are also allowed. Ipsets and exclusion are also supported. When <b>$FW</b> or interface are specified, the list must be preceded by a colon (&quot;:&quot;).</p>
<p>If left empty or supplied as &quot;-&quot;, 0.0.0.0/0 is assumed.</p> <p><b>DEST</b> - [<b>-</b>|[$FW|<i>interface</i>]|[{$FW|interface}[<i>:address</i>[,<i>address</i>]...]]|[<i>address</i>[,<i>address</i>]...]</p>
<p><b>$FW</b> matches packets addressed the firewall itself, while <i>interface</i> specifies packets arriving on the named interface. Neither may be specified if the target is <b>NOTRACK</b> or <b>DROP</b>.</p><p>This column may also include a comma-separated list of IP/subnet addresses. If your kernel and iptables include iprange match support, IP address ranges are also allowed. Ipsets and exclusion are also supported. When <b>$FW</b> or interface are specified, the list must be preceded by a colon (&quot;:&quot;).</p>
<p>If left empty or supplied as &quot;-&quot;, 0.0.0.0/0 is assumed.</p> <p><b>PROTO (Optional)</b> – <i>protocol-name-or-number</i>[,...]</p>
<p>Protocol.</p><p>Beginning with Shorewall 4.5.12, this column can accept a comma-separated list of protocols.</p> <p><b>DPORT</b> – <i>service-name/port-number-list</i></p>
<p>Optional. A comma-separated list of port numbers and/or service names from /etc/services. May also include port ranges of the form <i>low-port</i>:<i>high-port</i> if your kernel and iptables include port range support.</p><p>This column was formerly labelled DEST PORT(S).</p> <p><b>SPORT</b> – <i>service-name/port-number-list</i></p>
<p>Optional. A comma-separated list of port numbers and/or service names from /etc/services. May also include port ranges of the form <i>low-port</i>:<i>high-port</i> if your kernel and iptables include port range support.</p><p>Beginning with Shorewall 4.5.15, you may place '=' in this column, provided that the DPORT column is non-empty. This causes the rule to match when either the source port or the destination port in a packet matches one of the ports specified in DEST PORTS(S). Use of '=' requires multi-port match in your iptables and kernel.</p>
<p>This column was formerly labelled SOURCE PORT(S).</p> <h2>FILES</h2>
<p>/etc/shorewall/stoppedrules</p>
<p>/etc/shorewall6/stoppedrules</p> <h2>SEE ALSO</h2>
<p><b>https://shorewall.org/starting_and_stopping_shorewall.htm</b>[1]</p>
<p><b>https://shorewall.org/configuration_file_basics.htm#Pairs</b>[2]</p>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>https://shorewall.org/starting_and_stopping_shorewall.htm</dd>
</dl>
<p>https://shorewall.org/starting_and_stopping_shorewall.htm</p>
<dl> 
<dt> 2.</dt> 
<dd>https://shorewall.org/configuration_file_basics.htm#Pairs</dd>
</dl>
<p>https://shorewall.org/configuration_file_basics.htm#Pairs</p>

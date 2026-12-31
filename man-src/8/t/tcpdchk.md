---
title: "tcpdchk(8)"
name: "tcpdchk"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tcpdchk/"
description: "tcpdchk – tcp wrapper configuration checker"
---

<p>tcpdchk – tcp wrapper configuration checker</p> <h2>SYNOPSIS</h2>
<pre><code>tcpdchk [-a] [-d] [-i inet_conf] [-v]</code></pre><h2>DESCRIPTION</h2>
<p><i>tcpdchk</i> examines your tcp wrapper configuration and reports all potential and real problems it can find. The program examines the <i>tcpd</i> access control files (by default, these are <i>/etc/hosts.allow</i> and <i>/etc/hosts.deny</i>), and compares the entries in these files against entries in the <i>inetd</i> network configuration file.</p>
<p><i>tcpdchk</i> reports problems such as non-existent pathnames; services that appear in <i>tcpd</i> access control rules, but are not controlled by <i>tcpd</i>; services that should not be wrapped; non-existent host names or non-internet address forms; occurrences of host aliases instead of official host names; hosts with a name/address conflict; inappropriate use of wildcard patterns; inappropriate use of NIS netgroups or references to non-existent NIS netgroups; references to non-existent options; invalid arguments to options; and so on.</p>
<p>Where possible, <i>tcpdchk</i> provides a helpful suggestion to fix the problem.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-a</dt> 
<dd>Report access control rules that permit access without an explicit ALLOW keyword.</dd> 
<dt>-d</dt> 
<dd>Examine <i>hosts.allow</i> and <i>hosts.deny</i> files in the current directory instead of the default ones.</dd> 
<dt>-i inet_conf</dt> 
<dd>Specify this option when <i>tcpdchk</i> is unable to find your <i>inetd.conf</i> network configuration file, or when you suspect that the program uses the wrong one.</dd> 
<dt>-v</dt> 
<dd>Display the contents of each access control rule. Daemon lists, client lists, shell commands and options are shown in a pretty-printed format; this makes it easier for you to spot any discrepancies between what you want and what the program understands.</dd>
</dl> <h2>FILES</h2>
<p>The default locations of the <i>tcpd</i> access control tables are:</p>
<p>/etc/hosts.allow <br/> /etc/hosts.deny</p> <h2>SEE ALSO</h2>
<pre>tcpdmatch(8), explain what tcpd would do in specific cases.
hosts_access(5), format of the tcpd access control tables.
hosts_options(5), format of the language extensions.
inetd.conf(5), format of the inetd control file.</pre> <h2>AUTHORS</h2>
<pre>Wietse Venema (wietse@wzv.win.tue.nl),
Department of Mathematics and Computing Science,
Eindhoven University of Technology
Den Dolech 2, P.O. Box 513, 
5600 MB Eindhoven, The Netherlands
</pre>

---

title: "ldns-resolver(1)"
name: "ldns-resolver"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldns-resolver/"
description: "ldns-resolver – tries to create a resolver from a resolv.conf file."
---

<p>ldns-resolver – tries to create a resolver from a resolv.conf file.</p> <h2>SYNOPSIS</h2>
<pre><code>ldns-resolver file</code></pre><h2>DESCRIPTION</h2>
<p><b>ldns-resolver</b> tries to create a resolver from a resolv.conf file. This is only useful to test the library for robustness with input data.</p>
 <h2>OPTIONS</h2>
<p><b>ldns-resolver</b> takes a filename of the resolv.conf file as input. For example <i>ldns-resolver /etc/resolv.conf</i> will show if the file can be parsed successfully.</p>
 <h2>AUTHOR</h2>
<p>Written by the ldns team as an example for ldns usage.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dns-team@nlnetlabs.nl&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005 NLnet Labs. This is free software. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

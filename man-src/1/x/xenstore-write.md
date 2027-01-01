---
title: "xenstore-write(1)"
name: "xenstore-write"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xenstore-write/"
description: "xenstore-write – write Xenstore values"
---

<p>xenstore-write – write Xenstore values</p> <h2>SYNOPSIS</h2>
<pre><code>xenstore-write [OPTION]... PATH VALUE...</code></pre><h2>DESCRIPTION</h2>
<p>Write <i>VALUE</i>s to Xenstore <i>PATH</i>s. Multiple pairs <i>PATH</i> <i>VALUE</i> can be provided to write them at once - in one Xenstore transaction.</p>
<dl> 
<dt><b>-R</b></dt> 
<dd>Write raw value, skip parsing escaped characters (\x..).</dd>
</dl> <h2>BUGS</h2>
<p>Send bugs to xen-devel@lists.xenproject.org, see https://wiki.xenproject.org/wiki/Reporting_Bugs_against_Xen_Project on how to send bug reports.</p>

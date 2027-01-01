---
title: "xenstore-read(1)"
name: "xenstore-read"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xenstore-read/"
description: "xenstore-read – read Xenstore values"
---

<p>xenstore-read – read Xenstore values</p> <h2>SYNOPSIS</h2>
<pre><code>xenstore-read [OPTION]... [PATH]...</code></pre><h2>DESCRIPTION</h2>
<p>Read values of one or more Xenstore <i>PATH</i>s.</p>
<dl> 
<dt><b>-p</b></dt> 
<dd>Prefix value with key name.</dd> 
<dt><b>-R</b></dt> 
<dd>Read raw value, skip escaping non-printable characters (\x..).</dd>
</dl> <h2>BUGS</h2>
<p>Send bugs to xen-devel@lists.xenproject.org, see https://wiki.xenproject.org/wiki/Reporting_Bugs_against_Xen_Project on how to send bug reports.</p>

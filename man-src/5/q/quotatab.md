---
title: "quotatab(5)"
name: "quotatab"
section: "5"
letter: "q"
url: "/docs/linux/man/5-quotatab/"
description: "quotatab – Descriptions of devices with disk quotas"
---

<p>quotatab – Descriptions of devices with disk quotas</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/quotatab</code></pre><h2>DESCRIPTION</h2>
<p>The <b>quotatab</b> file lists human descriptions of devices for the purpose of <b><a href="/docs/linux/man/8-warnquota/">warnquota</a></b>(8) notifications.</p>
<p>Each line consists of a device path name followed by a colon and a description. White space, apostrophe, and double quote characters surrounding the names and descriptions will be stripped. The description field can encode a new-line as a pipe character.</p>
<p>Empty lines or lines starting with a hash sign or a semicolon are ignored.</p> <h2>EXAMPLE</h2>
<p># comment</p>
<p>/dev/sda2: Home directories.|This becomes the second line.</p> <h2>FILES</h2>
<dl> 
<dt><b>/etc/quotatab</b></dt> 
<dd>list of device descriptions</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-warnquota/">warnquota</a></b>(8).</p>

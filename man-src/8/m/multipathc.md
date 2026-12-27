---
title: "multipathc(8)"
name: "multipathc"
section: "8"
letter: "m"
url: "/docs/linux/man/8-multipathc/"
description: "multipathc – Interactive client for multipathd"
---

<p>multipathc – Interactive client for multipathd</p> <h2>SYNOPSIS</h2>
<pre><code>multipathc [ timeout ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>multipathc</b> tool provides an interactive shell for communicating with the <b>multipathd</b> daemon. The command <b>multipathd -k</b> invokes <b>multipathc</b>.</p>
<p>All commands documented in <b><a href="/docs/linux/man/8-multipathd/">multipathd</a>(8)</b> are supported. The available commands can be viewed by entering '<i>help</i>'. Use <i>quit</i>, <i>exit</i>, or <b>CTRL-D</b> to exit the shell. Keywords can be abbreviated with the first letters (for example, <i>shu</i> for <i>shutdown</i>), if the abbreviation is unique. Some commands support pretty-printing using <b>printf</b>-style format specifiers. The supported format specifiers can be listed with the command <b>show wildcards</b>. Depending on build options, the interactive shell may provide command completion and history expansion features.</p>
<p>The optional parameter <b>timeout</b> specifies the timeout to wait for a reply from <b>multipathd</b>, in milliseconds. The default is 4000 ms.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-multipathd/">multipathd</a></b>(8)</p> <h2>AUTHORS</h2>
<p><i>multipath-tools</i> was developed by Christophe Varoqui &lt;christophe.varoqui@opensvc.com&gt; and others.</p>

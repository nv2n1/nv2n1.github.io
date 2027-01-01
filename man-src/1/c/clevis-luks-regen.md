---
title: "clevis-luks-regen(1)"
name: "clevis-luks-regen"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clevis-luks-regen/"
description: "clevis-luks-regen – Regenerates a clevis binding"
---

<p>clevis-luks-regen – Regenerates a clevis binding</p> <h2>SYNOPSIS</h2>
<pre><code>clevis luks regen [-q] -d DEV -s SLT</code></pre><h2>OVERVIEW</h2>
<p>The <b>clevis luks regen</b> command regenerates the clevis binding for a given slot in a LUKS device, using the same configuration of the existing binding. Its operation can be compared to performing <b>clevis luks unbind</b> and <b>clevis luks bind</b> for rebinding said slot and device. This is useful when rotating tang keys.</p> <h2>OPTIONS</h2>
<p>•<b>-d</b> <i>DEV</i> : The bound LUKS device</p>

<p>•<b>-s</b> <i>SLT</i> : The slot or key slot number for rebinding. Note that it requires that such slot is currently bound by clevis.</p>

<p>•<b>-q</b>: Do not prompt for confirmation.</p> <h2>EXAMPLE</h2> <pre>Let's start by using clevis luks list to see the current binding configuration in /dev/sda1:</pre>  <pre># clevis luks list -d /dev/sda1
1: tang '{&quot;url&quot;:&quot;http://tang.server&quot;}'
2: tpm2 '{&quot;hash&quot;:&quot;sha256&quot;,&quot;key&quot;:&quot;ecc&quot;}'</pre>  <pre>We see that slot 1 in /dev/sda1 has a tang binding with the following configuration:
'{&quot;url&quot;:&quot;http://tang.server&quot;}'</pre>  <pre>Now let's do the rebinding of slot 1:
# clevis luks regen -d /dev/sda1 -s 1</pre>  <pre>After a successful operation, we will have the new binding using the same configuration that was already in place.</pre> <h2>SEE ALSO</h2>
<p><i></i><b>clevis-luks-list</b><i>(1)</i><b> &lt;clevis-luks-list.1.adoc&gt;</b> <b></b><b></b><i></i><b>clevis-luks-bind</b><i>(1)</i><b> &lt;clevis-luks-bind.1.adoc&gt;</b> <b></b><i></i><b>clevis-luks-unbind</b><i>(1)</i><b> &lt;clevis-luks-unbind.1.adoc&gt;</b></p>

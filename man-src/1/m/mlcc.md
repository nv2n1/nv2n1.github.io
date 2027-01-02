---
title: "mlcc(1)"
name: "mlcc"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mlcc/"
description: "mlcc – simple configurator for mlterm"
---

<p>mlcc – simple configurator for mlterm</p> <h2>SYNOPSIS</h2>
<pre><code>mlcc [options] [arguments]</code></pre><h2>DESCRIPTION</h2>
<p><b>mlcc</b> is a helper to configure <b>mlterm</b>(1) by sending special escape sequences.</p>
<pre>(See https://github.com/arakiken/mlterm/blob/master/doc/en/PROTOCOL)
</pre> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b> Show help messages.</p>
 <h2>EXAMPLE</h2>
<dl> 
<dt><b>mlcc</b></dt> 
<dd> <pre>Show configuration screen.</pre> </dd> 
<dt><b>mlcc fg_color blue</b></dt> 
<dd> <pre>Change the value of &quot;fg_color&quot; option to &quot;blue&quot;.</pre> </dd> 
<dt><b>mlcc exec full_reset</b></dt> 
<dd> <pre>Execute &quot;full_reset&quot; command.</pre> </dd> 
<dt><b>mlcc aafont ISO10646_UCS4_1 Courier</b></dt> 
<dd> <pre>Change font name of &quot;ISO10646_UCS4_1&quot; in aafont configuration to &quot;Courier&quot;.</pre> </dd> 
<dt><b>mlcc color red rgb:ff/00/00</b></dt> 
<dd> <pre>Change RGB of &quot;red&quot; to rgb:ff/00/00.</pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>mlterm</b>(1),</p> <h2>CONTACT</h2>
<p>Subscribe mlterm-dev-en ML (https://lists.sourceforge.net/lists/listinfo/mlterm-dev-en).</p>

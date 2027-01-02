---
title: "zplug-defer(5)"
name: "zplug-defer"
section: "5"
letter: "z"
url: "/docs/linux/man/5-zplug-defer/"
description: "zplug-defer – Defers the loading of a package"
---

<p>zplug-defer – Defers the loading of a package</p> <h2>SYNOPSIS</h2>
<pre><code>zplug "username/reponame", defer:1
The word ´package´ refers to the string in the format: "username/reponame".</code></pre><h2>DESCRIPTION</h2>
<p>By using defer tag, you can set the priority of loading the packages. If the value is 2 or above, zplug will source the plugin after compinit.</p>
<p><b>Table 1. zplug defer tag</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Possive Values</b></td> <td style="vertical-align: top;"><b>Default value</b></td> </tr> <tr> <td style="vertical-align: top;">0..3</td> <td style="vertical-align: top;">0</td> </tr>
</table>

<p>Besides, by using zstyle command, you can change default value:</p>
 <pre>$ zstyle &quot;:zplug:tag&quot; defer 1</pre> <h2>EXAMPLES</h2>
<p>Priority:</p>
 <pre>$ zplug &quot;~/.zsh&quot;, \
    as:plugin, \
    defer:1</pre> <h2>SEE ALSO</h2>
<p><b>zplug(1)</b></p> <h2>FURTHER DOCUMENTATION</h2>
<p>See the references in official wiki page to get started using zplug. The wiki may perhaps be overwhelming for first-time users.</p> <h2>AUTHORS</h2>
<p>zplug was originally written by Masaki Ishiyama (a.k.a @b4b4r07). Many people have contributed to it.</p> <h2>COPYING</h2>
<p>Copyright (C) 2015-2016 Masaki Ishiyama</p>
<p>MIT License</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the zplug issues</p>

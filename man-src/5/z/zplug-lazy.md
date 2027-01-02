---
title: "zplug-lazy(5)"
name: "zplug-lazy"
section: "5"
letter: "z"
url: "/docs/linux/man/5-zplug-lazy/"
description: "zplug-lazy – Lazy-load"
---

<p>zplug-lazy – Lazy-load</p> <h2>SYNOPSIS</h2>
<pre><code>zplug "username/reponame", lazy:on
The word ´package´ refers to the string in the format: "username/reponame".</code></pre><h2>DESCRIPTION</h2>
<p>By using lazy tag, you can choose whether the package you want to install will be installed as the plugin or as the command.</p>
<p><b>Table 1. zplug lazy tag</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Possive Values</b></td> <td style="vertical-align: top;"><b>Default value</b></td> </tr> <tr> <td style="vertical-align: top;">(truthy, falsy)</td> <td style="vertical-align: top;">no</td> </tr>
</table>

<p>Values <i>truthy</i> and <i>falsy</i> mean any of &quot;true, yes, on, 1&quot; and &quot;false, no, off, 0&quot;, respectively.</p>
<p>Besides, by using zstyle command, you can change default value:</p>
 <pre>$ zstyle &quot;:zplug:tag&quot; lazy yes</pre> <h2>EXAMPLES</h2>
<p>Lazy-loading:</p>
 <pre>$ zplug &quot;foo/bar&quot; \
    from:bitbucket, \
    lazy:1, \</pre> <h2>SEE ALSO</h2>
<p><b>zplug(1)</b></p> <h2>FURTHER DOCUMENTATION</h2>
<p>See the references in official wiki page to get started using zplug. The wiki may perhaps be overwhelming for first-time users.</p> <h2>AUTHORS</h2>
<p>zplug was originally written by Masaki Ishiyama (a.k.a @b4b4r07). Many people have contributed to it.</p> <h2>COPYING</h2>
<p>Copyright (C) 2015-2016 Masaki Ishiyama</p>
<p>MIT License</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the zplug issues</p>

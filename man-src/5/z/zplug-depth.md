---
title: "zplug-depth(5)"
name: "zplug-depth"
section: "5"
letter: "z"
url: "/docs/linux/man/5-zplug-depth/"
description: "zplug-depth – The number of commits to include in the cloned repository"
---

<p>zplug-depth – The number of commits to include in the cloned repository</p> <h2>SYNOPSIS</h2>
<pre><code>zplug "username/reponame", depth:10
The word ´package´ refers to the string in the format: "username/reponame".</code></pre><h2>DESCRIPTION</h2>
<p>By using depth tag, you can create a shallow clone with a history truncated to the specified number of commits. Depth 0 means the whole history.</p>
<p><b>Table 1. zplug detph tag</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Possive Values</b></td> <td style="vertical-align: top;"><b>Default value</b></td> </tr> <tr> <td style="vertical-align: top;">(non-negative number)</td> <td style="vertical-align: top;">0</td> </tr>
</table>

<p>Besides, by using zstyle command, you can change default value:</p>
 <pre>$ zstyle &quot;:zplug:tag&quot; depth 10</pre> <h2>EXAMPLES</h2>
<p>Shallow clone:</p>
 <pre>$ zplug &quot;b4b4r07/enhancd&quot;, \
    as:plugin, \
    use:enhancd.sh \
    depth:1</pre> <h2>SEE ALSO</h2>
<p><b>zplug(1)</b></p> <h2>FURTHER DOCUMENTATION</h2>
<p>See the references in official wiki page to get started using zplug. The wiki may perhaps be overwhelming for first-time users.</p> <h2>AUTHORS</h2>
<p>zplug was originally written by Masaki Ishiyama (a.k.a @b4b4r07). Many people have contributed to it.</p> <h2>COPYING</h2>
<p>Copyright (C) 2015-2016 Masaki Ishiyama</p>
<p>MIT License</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the zplug issues</p>

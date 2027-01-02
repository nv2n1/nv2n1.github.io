---
title: "zplug-frozen(5)"
name: "zplug-frozen"
section: "5"
letter: "z"
url: "/docs/linux/man/5-zplug-frozen/"
description: "zplug-frozen – Do not update unless explicitly specified"
---

<p>zplug-frozen – Do not update unless explicitly specified</p> <h2>SYNOPSIS</h2>
<pre><code>zplug "username/reponame", frozen:yes
The word ´package´ refers to the string in the format: "username/reponame".</code></pre><h2>DESCRIPTION</h2>
<p>By using frozen tag, you cant skip update of the repo when executing zplug command. In particular, this tag is particularly useful if you can describe the package with from:gh-r tag since it’s so heavy.</p>
<p><b>Table 1. zplug frozen tag</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Possive Values</b></td> <td style="vertical-align: top;"><b>Default value</b></td> </tr> <tr> <td style="vertical-align: top;">(truthy, falsy)</td> <td style="vertical-align: top;">no</td> </tr>
</table>

<p>Values <i>truthy</i> and <i>falsy</i> mean any of &quot;true, yes, on, 1&quot; and &quot;false, no, off, 0&quot;, respectively.</p>
<p>Besides, by using zstyle command, you can change default value:</p>
 <pre>$ zstyle &quot;:zplug:tag&quot; frozen true</pre> <h2>EXAMPLES</h2>
<p>Skip the update:</p>
 <pre>$ zplug &quot;stedolan/jq&quot; \
    as:command, \
    from:gh-r, \
    use:&quot;*darwin*&quot;, \
    frozen:1, \</pre> <h2>SEE ALSO</h2>
<p><b>zplug(1)</b>, <b>zplug-update(1)</b></p> <h2>FURTHER DOCUMENTATION</h2>
<p>See the references in official wiki page to get started using zplug. The wiki may perhaps be overwhelming for first-time users.</p> <h2>AUTHORS</h2>
<p>zplug was originally written by Masaki Ishiyama (a.k.a @b4b4r07). Many people have contributed to it.</p> <h2>COPYING</h2>
<p>Copyright (C) 2015-2016 Masaki Ishiyama</p>
<p>MIT License</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the zplug issues</p>

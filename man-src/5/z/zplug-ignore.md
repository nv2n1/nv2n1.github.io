---
title: "zplug-ignore(5)"
name: "zplug-ignore"
section: "5"
letter: "z"
url: "/docs/linux/man/5-zplug-ignore/"
description: "zplug-ignore – Specify exception pattern of files that you don´t want to load"
---

<p>zplug-ignore – Specify exception pattern of files that you don´t want to load</p> <h2>SYNOPSIS</h2>
<pre><code>zplug "username/reponame", ignore:plugin
The word ´package´ refers to the string in the format: "username/reponame".</code></pre><h2>DESCRIPTION</h2>
<p>By using ignore tag, you can choose whether the package you want to install will be installed ignore the plugin or ignore the command.</p>
<p><b>Table 1. zplug ignore tag</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Possive Values</b></td> <td style="vertical-align: top;"><b>Default value</b></td> </tr> <tr> <td style="vertical-align: top;">(glob patterns)</td> <td style="vertical-align: top;">(none)</td> </tr>
</table>

<p>Besides, by using zstyle command, you can change default value:</p>
 <pre>$ zstyle &quot;:zplug:tag&quot; ignore &quot;*.plugin.zsh&quot;</pre> <h2>EXAMPLES</h2>
<p>Ignore oh-my-zsh main file:</p>
 <pre>$ zplug &quot;plugins/brew&quot;, \
    from:oh-my-zsh, \
    if:&quot;[[ ${(L)OSTYPE} == *darwin* ]]&quot;, \
    ignore:oh-my-zsh.sh</pre> <h2>SEE ALSO</h2>
<p><b>zplug(1)</b>, <b>zplug-use(5)</b></p> <h2>FURTHER DOCUMENTATION</h2>
<p>See the references in official wiki page to get started using zplug. The wiki may perhaps be overwhelming for first-time users.</p> <h2>AUTHORS</h2>
<p>zplug was originally written by Masaki Ishiyama (a.k.a @b4b4r07). Many people have contributed to it.</p> <h2>COPYING</h2>
<p>Copyright (C) 2015-2016 Masaki Ishiyama</p>
<p>MIT License</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the zplug issues</p>

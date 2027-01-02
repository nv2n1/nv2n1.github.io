---
title: "zplug-hook-build(5)"
name: "zplug-hook-build"
section: "5"
letter: "z"
url: "/docs/linux/man/5-zplug-hook-build/"
description: "zplug-hook-build – Commands to run after installation/update"
---

<p>zplug-hook-build – Commands to run after installation/update</p> <h2>SYNOPSIS</h2>
<pre><code>zplug "username/reponame", hook-build:"make install"
The word ´package´ refers to the string in the format: "username/reponame".</code></pre><h2>DESCRIPTION</h2>
<p>By using hook-build tag, you can choose whether the package you want to install will be installed as the plugin or as the command.</p>
<p><b>Table 1. zplug hook-build tag</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Possive Values</b></td> <td style="vertical-align: top;"><b>Default value</b></td> </tr> <tr> <td style="vertical-align: top;">(shell commands)</td> <td style="vertical-align: top;">(none)</td> </tr>
</table>

<p>Besides, by using zstyle command, you can change default value:</p>
 <pre>$ zstyle &quot;:zplug:tag&quot; hook-build &quot;echo build&quot;</pre> <h2>EXAMPLES</h2>
<p>Grant a right to execute:</p>
 <pre>$ zplug &quot;b4b4r07/79ee61f7c140c63d2786&quot; \
    as:command, \
    from:gist, \
    hook-build:&quot;chmod 755 my_script.sh&quot;</pre> <h2>SEE ALSO</h2>
<p><b>zplug(1)</b>, <b>zplug-hook-load(5)</b></p> <h2>FURTHER DOCUMENTATION</h2>
<p>See the references in official wiki page to get started using zplug. The wiki may perhaps be overwhelming for first-time users.</p> <h2>AUTHORS</h2>
<p>zplug was originally written by Masaki Ishiyama (a.k.a @b4b4r07). Many people have contributed to it.</p> <h2>COPYING</h2>
<p>Copyright (C) 2015-2016 Masaki Ishiyama</p>
<p>MIT License</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the zplug issues</p>

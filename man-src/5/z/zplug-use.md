---
title: "zplug-use(5)"
name: "zplug-use"
section: "5"
letter: "z"
url: "/docs/linux/man/5-zplug-use/"
description: "zplug-use – Specify the pattern of the files to source or add to `$PATH`"
---

<p>zplug-use – Specify the pattern of the files to source or add to `$PATH`</p> <h2>SYNOPSIS</h2>
<pre><code>zplug "username/reponame", use:plugin
The word ´package´ refers to the string in the format: "username/reponame".</code></pre><h2>DESCRIPTION</h2>
<p>By using use tag, you can choose files that you want to load. Specify the pattern of the files to source (for plugin) or the relative path from the package root of the file to add to $PATH (for command) / Useful, for example, with from:gh-r you can specify use:&quot;*darwin*{amd,386}*&quot; and so on. If you want to use extended glob, see later section for setting the zstyle.</p>
<p><b>Table 1. zplug use tag</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Possive Values</b></td> <td style="vertical-align: top;"><b>Default value</b></td> </tr> <tr> <td style="vertical-align: top;">(file patterns)</td> <td style="vertical-align: top;">*.zsh</td> </tr>
</table>

<p>Besides, by using zstyle command, you can change default value:</p>
 <pre>$ zstyle &quot;:zplug:tag&quot; use &quot;*.sh&quot;</pre> <h2>EXAMPLES</h2>
<p>Case of :</p>
 <pre>$ zplug &quot;b4b4r07/enhancd&quot; \
    as:plugin, \
    use:&quot;*.sh&quot;</pre> <p>Case of GitHub Release:</p>
 <pre>$ zplug &quot;peco/peco&quot; \
    as:command, \
    from:gh-r, \
    use:&quot;*darwin*&quot;</pre> <h2>SEE ALSO</h2>
<p><b>zplug(1)</b></p> <h2>FURTHER DOCUMENTATION</h2>
<p>See the references in official wiki page to get started using zplug. The wiki may perhaps be overwhelming for first-time users.</p> <h2>AUTHORS</h2>
<p>zplug was originally written by Masaki Ishiyama (a.k.a @b4b4r07). Many people have contributed to it.</p> <h2>COPYING</h2>
<p>Copyright (C) 2015-2016 Masaki Ishiyama</p>
<p>MIT License</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the zplug issues</p>

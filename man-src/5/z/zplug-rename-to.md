---
title: "zplug-rename-to(5)"
name: "zplug-rename-to"
section: "5"
letter: "z"
url: "/docs/linux/man/5-zplug-rename-to/"
description: "zplug-rename-to – Specify the filename you want to rename to"
---

<p>zplug-rename-to – Specify the filename you want to rename to</p> <h2>SYNOPSIS</h2>
<pre><code>zplug "username/reponame", rename-to:a.sh
The word ´package´ refers to the string in the format: "username/reponame".</code></pre><h2>DESCRIPTION</h2>
<p>By using rename-to tag, you can rename the package to what you want to change. It’s only valid with as:command.</p>
<p><b>Table 1. zplug rename-to tag</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Possive Values</b></td> <td style="vertical-align: top;"><b>Default value</b></td> </tr> <tr> <td style="vertical-align: top;">(rename)</td> <td style="vertical-align: top;">(none)</td> </tr>
</table>

<p>Besides, by using zstyle command, you can change default value but it’s impractical.</p> <h2>EXAMPLES</h2>
<p>Rename fzf-bin to fzf:</p>
 <pre>$ zplug ´junegunn/fzf-bin´, \
    from:gh-r, \
    as:command, \
    rename-to:fzf, \
    use:´*darwin*amd64*´</pre> <p>Rename a command with the string captured with use tag</p>
 <pre>zplug ´b4b4r07/httpstat´, \
    as:command, \
    use:´(*).sh´, \
    rename-to:´$1´</pre> <h2>SEE ALSO</h2>
<p><b>zplug(1)</b></p> <h2>FURTHER DOCUMENTATION</h2>
<p>See the references in official wiki page to get started using zplug. The wiki may perhaps be overwhelming for first-time users.</p> <h2>AUTHORS</h2>
<p>zplug was originally written by Masaki Ishiyama (a.k.a @b4b4r07). Many people have contributed to it.</p> <h2>COPYING</h2>
<p>Copyright (C) 2015-2016 Masaki Ishiyama</p>
<p>MIT License</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the zplug issues</p>

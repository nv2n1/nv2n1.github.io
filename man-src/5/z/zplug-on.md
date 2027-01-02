---
title: "zplug-on(5)"
name: "zplug-on"
section: "5"
letter: "z"
url: "/docs/linux/man/5-zplug-on/"
description: "zplug-on – Dependencies"
---

<p>zplug-on – Dependencies</p> <h2>SYNOPSIS</h2>
<pre><code>zplug "username/reponame", on:another_user/another_repo
The word ´package´ refers to the string in the format: "username/reponame".</code></pre><h2>DESCRIPTION</h2>
<p>By using on tag, you can manage the repository dependencies. zplug &quot;a/b&quot;, on:&quot;c/d&quot; means that <b>a/b</b> depends on <b>c/d</b>.</p>
<p><b>Table 1. zplug on tag</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Possive Values</b></td> <td style="vertical-align: top;"><b>Default value</b></td> </tr> <tr> <td style="vertical-align: top;">(package)</td> <td style="vertical-align: top;">(none)</td> </tr>
</table>

<p>Besides, by using zstyle command, you can change default value:</p>
 <pre>$ zstyle &quot;:zplug:tag&quot; on &quot;~/.zsh&quot;</pre> <h2>EXAMPLES</h2>
<p>Group dependencies:</p>
 <pre>$ zplug &quot;stedolan/jq&quot;, \
    from:gh-r \
    as:command, \
    rename-to:jq
$ zplug &quot;b4b4r07/emoji-cli&quot;, \
    on:&quot;stedolan/jq&quot;</pre> <h2>SEE ALSO</h2>
<p><b>zplug(1)</b></p> <h2>FURTHER DOCUMENTATION</h2>
<p>See the references in official wiki page to get started using zplug. The wiki may perhaps be overwhelming for first-time users.</p> <h2>AUTHORS</h2>
<p>zplug was originally written by Masaki Ishiyama (a.k.a @b4b4r07). Many people have contributed to it.</p> <h2>COPYING</h2>
<p>Copyright (C) 2015-2016 Masaki Ishiyama</p>
<p>MIT License</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the zplug issues</p>

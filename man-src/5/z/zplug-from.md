---
title: "zplug-from(5)"
name: "zplug-from"
section: "5"
letter: "z"
url: "/docs/linux/man/5-zplug-from/"
description: "zplug-from – Specify the service from which you install"
---

<p>zplug-from – Specify the service from which you install</p> <h2>SYNOPSIS</h2>
<pre><code>zplug "username/reponame", from:plugin
The word ´package´ refers to the string in the format: "username/reponame".</code></pre><h2>DESCRIPTION</h2>
<p>By using from tag, you can choose whether the package you want to install will be installed as the plugin or as the command.</p>
<p><b>Table 1. zplug from tag</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Possive Values</b></td> <td style="vertical-align: top;"><b>Default value</b></td> </tr> <tr> <td style="vertical-align: top;">github, gitlab, bitbucket, gh-r, gist, oh-my-zsh, local</td> <td style="vertical-align: top;">github</td> </tr>
</table>

<p>Besides, by using zstyle command, you can change default value:</p>
 <pre>$ zstyle &quot;:zplug:tag&quot; from local</pre> <h2>EXAMPLES</h2>
<p>Install from oh-my-zsh:</p>
 <pre>$ zplug &quot;plugins/git&quot;, \
    as:plugin, \
    from:oh-my-zsh</pre> <p>Install from gist:</p>
 <pre>$ zplug &quot;b4b4r07/79ee61f7c140c63d2786&quot; \
    as:command, \
    from:gist</pre> <p>Install from local:</p>
 <pre>$ zplug &quot;~/.zsh/plugins/brew&quot; \
    from:local, \
    use:&quot;*.sh&quot;</pre> <h2>SEE ALSO</h2>
<p><b>zplug(1)</b></p> <h2>FURTHER DOCUMENTATION</h2>
<p>See the references in official wiki page to get started using zplug. The wiki may perhaps be overwhelming for first-time users.</p> <h2>AUTHORS</h2>
<p>zplug was originally written by Masaki Ishiyama (a.k.a @b4b4r07). Many people have contributed to it.</p> <h2>COPYING</h2>
<p>Copyright (C) 2015-2016 Masaki Ishiyama</p>
<p>MIT License</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the zplug issues</p>

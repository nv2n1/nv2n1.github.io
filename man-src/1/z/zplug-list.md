---
title: "zplug-list(1)"
name: "zplug-list"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zplug-list/"
description: "zplug-list – List installed packages"
---

<p>zplug-list – List installed packages</p> <h2>SYNOPSIS</h2>
<pre><code>zplug list [--select] ["username/reponame"]
The word ´package´ refers to the string in the format: "username/reponame".</code></pre><h2>DESCRIPTION</h2>
<p>List installed packages.</p> <h2>OPTIONS</h2>
<p><b>--select</b></p>
<p>List package information chosen from the list.</p> <h2>EXAMPLES</h2>
<p>List:</p>
 <pre>$ zplug list
zplug/zplug  =&gt;  nil
/Users/b4b4r07/.modules  =&gt;  from:local, use:*.sh
b4b4r07/zsh-gomi  =&gt;  as:command, use:bin/gomi
glidenote/hub-zsh-completion  =&gt;  nil
peco/peco  =&gt;  as:command, from:gh-r, frozen:1
so-fancy/diff-so-fancy  =&gt;  as:command, use:diff-so-fancy
b4b4r07/zgit  =&gt;  as:command, use:bin, on:junegunn/fzf-bin
~/enhancd  =&gt;  use:init.sh, from:local
Jxck/dotfiles  =&gt;  as:command, use:bin/l
mrowa44/emojify  =&gt;  as:command</pre> <p>List a particular package:</p>
 <pre>$ zplug list ´mrowa44/emojify´
mrowa44/emojify  =&gt;  as:command</pre> <h2>SEE ALSO</h2>
<p><b>zplug(1)</b></p> <h2>FURTHER DOCUMENTATION</h2>
<p>See the references in official wiki page to get started using zplug. The wiki may perhaps be overwhelming for first-time users.</p> <h2>AUTHORS</h2>
<p>zplug was originally written by Masaki Ishiyama (a.k.a @b4b4r07). Many people have contributed to it.</p> <h2>COPYING</h2>
<p>Copyright (C) 2015-2016 Masaki Ishiyama</p>
<p>MIT License</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the zplug issues</p>

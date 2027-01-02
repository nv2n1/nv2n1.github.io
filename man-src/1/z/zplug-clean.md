---
title: "zplug-clean(1)"
name: "zplug-clean"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zplug-clean/"
description: "zplug-clean – Remove repositories which are no longer managed"
---

<p>zplug-clean – Remove repositories which are no longer managed</p> <h2>SYNOPSIS</h2>
<pre><code>zplug clean [--force] [--select] ["username/reponame"]
The word ´package´ refers to the string in the format: "username/reponame".</code></pre><h2>DESCRIPTION</h2>
<p>Remove the packages that is installed in the <b>$ZPLUG_HOME/repos</b> directory but not described in your <b>.zshrc</b> or config file for zplug. Otherwise, remove the packages you want to uninstall expressly.</p> <h2>OPTIONE</h2>
<p><b>--force</b></p>
<p>Forcibly. By default, to confirm whether you want to delete by yes/no prompt.</p>
<p><b>--select</b></p>
<p>Remove to choose from the list of installed packages.</p> <h2>EXAMPLES</h2>
<p>Remove the packages that is installed but not described with the prompt:</p>
 <pre>$ zplug clean</pre> <p>Same as above, without the prompt:</p>
 <pre>$ zplug clean --force</pre> <p>Remove a particular package:</p>
 <pre>$ zplug clean ´some_author/some_repo´
Remove? (y/N) ´~/.zplug/repos/some_author/some_repo´</pre> <h2>SEE ALSO</h2>
<p><b>zplug(1)</b></p> <h2>FURTHER DOCUMENTATION</h2>
<p>See the references in official wiki page to get started using zplug. The wiki may perhaps be overwhelming for first-time users.</p> <h2>AUTHORS</h2>
<p>zplug was originally written by Masaki Ishiyama (a.k.a @b4b4r07). Many people have contributed to it.</p> <h2>COPYING</h2>
<p>Copyright (C) 2015-2016 Masaki Ishiyama</p>
<p>MIT License</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the zplug issues</p>

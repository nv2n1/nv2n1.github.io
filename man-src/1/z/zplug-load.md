---
title: "zplug-load(1)"
name: "zplug-load"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zplug-load/"
description: "zplug-load – Source installed plugins and add installed commands to `$PATH`"
---

<p>zplug-load – Source installed plugins and add installed commands to `$PATH`</p> <h2>SYNOPSIS</h2>
<pre><code>zplug load [--verbose]
The word ´package´ refers to the string in the format: "username/reponame".</code></pre><h2>DESCRIPTION</h2>
<p>Be able to use a package that has been installed on the current shell.</p> <h2>OPTIONS</h2>
<p><b>--verbose</b></p>
<p>Be verbose.</p> <h2>EXAMPLES</h2>
<p>Installation check:</p>
 <pre>$ zplug load</pre> <h2>ENVIRONMENT VARIABLES</h2>
<p><i>ZPLUG_LOADFILE</i></p>
<p>Defaults to $ZPLUG_HOME/packages.zsh. This file is used to add packages from zplug on the command-line. This is a useful feature when you want to isolate your zplug configurations from your .zshrc. Note that you don’t need to add packages from the command line to use this feature: you can manually edit this file, and it’ll work just fine!</p>
<p><i>ZPLUG_USE_CACHE</i></p>
<p>Defaults to true. If this variable is true, zplug uses a cache file to speed up the loading process. The cache file is located at $ZPLUG_CACHE_DIR ($ZPLUG_HOME/.cache by default). If you want to clear the cache, please run zplug clear or do the following:</p>
 <pre>$ ZPLUG_USE_CACHE=false zplug load</pre> <p><i>ZPLUG_CACHE_DIR</i></p>
<p>Defaults to $ZPLUG_HOME/.cache. Specifies where to save the cache. For example, you can set this to $HOME/.cache/zplug/cache to follow XDG Base Directory Specification</p> <h2>SEE ALSO</h2>
<p><b>zplug(1)</b></p> <h2>FURTHER DOCUMENTATION</h2>
<p>See the references in official wiki page to get started using zplug. The wiki may perhaps be overwhelming for first-time users.</p> <h2>AUTHORS</h2>
<p>zplug was originally written by Masaki Ishiyama (a.k.a @b4b4r07). Many people have contributed to it.</p> <h2>COPYING</h2>
<p>Copyright (C) 2015-2016 Masaki Ishiyama</p>
<p>MIT License</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the zplug issues</p>

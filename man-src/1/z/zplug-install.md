---
title: "zplug-install(1)"
name: "zplug-install"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zplug-install/"
description: "zplug-install – Install packages in parallel"
---

<p>zplug-install – Install packages in parallel</p> <h2>SYNOPSIS</h2>
<pre><code>zplug install ["username/reponame"]
The word ´package´ refers to the string in the format: "username/reponame".</code></pre><h2>DESCRIPTION</h2>
<p>Install the package that has not yet been installed, even though it is described in the file.</p> <h2>OPTIONS</h2>
<p><b>(None)</b></p>
<p>no options</p> <h2>EXAMPLES</h2>
<p>Install all not-installed packages:</p>
 <pre>$ zplug install</pre> <p>Install a particular package verbosely:</p>
 <pre>$ zplug install ´some_author/some_repo´
Installing...        some_author/some_repo
Installed!           some_author/some_repo (2.59s)
 ==&gt; Installation finished successfully!
 zplug: total wall-time 2.664253 sec.</pre> <h2>ENVIRONMENT VARIABLES</h2>
<p><i>ZPLUG_THREADS</i></p>
<p>The maximum number of threads zplug should use when installing/updating. The default value is 16.</p>
<p><i>ZPLUG_PROTOCOL</i></p>
<p>Defaults to HTTPS. Valid options for $ZPLUG_PROTOCOL are HTTPS or SSH. Unless you have a specific reason, you should use the HTTPS protocol. For more information, see also Which remote URL should I use? - GitHub Help</p> <h2>SEE ALSO</h2>
<p><b>zplug(1)</b></p> <h2>FURTHER DOCUMENTATION</h2>
<p>See the references in official wiki page to get started using zplug. The wiki may perhaps be overwhelming for first-time users.</p> <h2>AUTHORS</h2>
<p>zplug was originally written by Masaki Ishiyama (a.k.a @b4b4r07). Many people have contributed to it.</p> <h2>COPYING</h2>
<p>Copyright (C) 2015-2016 Masaki Ishiyama</p>
<p>MIT License</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the zplug issues</p>

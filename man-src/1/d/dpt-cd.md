---
title: "dpt-cd(1)"
name: "dpt-cd"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpt-cd/"
description: "dpt-cd – change to package's working directory"
---

<p>dpt-cd – change to package's working directory</p> <h2>SYNOPSIS</h2>
<pre><code>dpt cd package-name</code></pre><h2>DESCRIPTION</h2>
<p><b>dpt cd</b> puts you in the working copy for the packaging of a given package.</p>
<p>It does not try to update the checkout, nor create it if it does not exist. Use <b>dpt-checkout</b>(1) for that.</p>
<p>It is a shortcut for when you know that the given checkout is up to date or when you are offline.</p> <h2>CAVEATS</h2>
<p>Programs cannot change the working directory of the shell. In order to achieve this you should integrate <b>dpt</b> with your shell. See <b>dpt-shell-lib</b>(1) for instructions.</p> <h2>CONFIGURATION</h2>
<p><b>dpt checkout</b> requires the &quot;DPT_PACKAGES&quot; environment variable.</p>
<p>See <b>dpt-config</b>(5) for details.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2013 Damyan Ivanov dmn@debian.org</p>
<p>This program is free software, licensed under the same terms as perl.</p>

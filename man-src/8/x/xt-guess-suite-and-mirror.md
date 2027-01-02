---
title: "xt-guess-suite-and-mirror(8)"
name: "xt-guess-suite-and-mirror"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xt-guess-suite-and-mirror/"
description: "xt-guess-suite-and-mirror – Tries to guess the most suitable suite and mirror for DomUs on Debian and Ubuntu Dom0s."
---

<p>xt-guess-suite-and-mirror – Tries to guess the most suitable suite and mirror for DomUs on Debian and Ubuntu Dom0s.</p> <h2>SYNOPSIS</h2>
<pre><code>  --suite                Show suite
  --mirror               Show mirror
  --sources-list=&lt;file&gt;  Parse this file as sources.list
  Shows both if no parameter is given.
  Help Options:
   --help       Show the help information for this script.
   --manual     Show the manual for this script.
   --version    Show the version number and exit.</code></pre><h2>DESCRIPTION</h2>
<p>xt-guess-suite-and-mirror tries to find the mirror and suite the Xen Dom0 is currently using and returns them in a way suitable for <b>xen-create-image</b>(1) or the backticks feature in xen-tools.conf.</p> <h2>AUTHORS</h2>
<pre> Axel Beckert, https://axel.beckert.ch/
 Stéphane Jourdois
</pre> <h2>LICENSE</h2>
<p>Copyright (C) 2010-2012 by The Xen-Tools Development Team. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The LICENSE file contains the full text of the license.</p>

---
title: "Lintian::Deb822::Constants(3)"
name: "lintian-deb822-constants"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-deb822-constants/"
description: "Lintian::Deb822::Constants – Lintian's generic Deb822 constants"
---

<p>Lintian::Deb822::Constants – Lintian's generic Deb822 constants</p> <h2>SYNOPSIS</h2>
<pre><code> use Lintian::Deb822::Constants qw(DCTRL_NO_COMMENTS);</code></pre><h2>DESCRIPTION</h2>
<p>This module contains a number of utility subs that are nice to have, but on their own did not warrant their own module.</p>
<p>Most subs are imported only on request.</p> <h2>CONSTANTS</h2>
<p>The following constants can be passed to the Debian control file parser functions to alter their parsing flag.</p>
<dl> 
<dt>DCTRL_DEBCONF_TEMPLATE</dt> 
<dd>The file should be parsed as debconf template. These have slightly syntax rules for whitespace in some cases.</dd> 
<dt>DCTRL_NO_COMMENTS</dt> 
<dd>The file do not allow comments. With this flag, any comment in the file is considered a syntax error.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>

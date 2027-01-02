---
title: "dpt-shell-lib(1)"
name: "dpt-shell-lib"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpt-shell-lib/"
description: "dpt-shell-lib – shell integration of dpt(1)"
---

<p>dpt-shell-lib – shell integration of dpt(1)</p> <h2>SYNOPSIS</h2>
<p>In the interactive configuration script of your shell:</p><p>`dpt shell-lib`</p><h2>DESCRIPTION</h2>
<p><b>dpt shell-lib</b> prints out a shell command that loads some goodies when working with packages from the Debian Perl Group.</p>
<p>Currently this is only a wrapper function for the <b>dpt</b>(1) command, which captures the output of <b>dpt-checkout</b>(1) and <b>dpt-cd</b>(1) commands and changes the current directory to the checkout.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2013 Damyan Ivanov &lt;dmn@debian.org&gt;</p>
<p>This program is free software and can be distributed under the same terms as Perl.</p>

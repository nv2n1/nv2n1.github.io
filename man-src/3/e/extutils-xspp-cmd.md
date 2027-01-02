---
title: "ExtUtils::XSpp::Cmd(3)"
name: "extutils-xspp-cmd"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-xspp-cmd/"
description: "ExtUtils::XSpp::Cmd – implementation of xspp"
---

<p>ExtUtils::XSpp::Cmd – implementation of xspp</p> <h2>SYNOPSIS</h2>
<pre><code>  perl -MExtUtils::XSpp::Cmd -e xspp -- &lt;xspp options/arguments&gt;</code></pre><p>In Foo.xs</p><pre><code>  INCLUDE_COMMAND: $^X -MExtUtils::XSpp::Cmd -e xspp -- &lt;xspp options/arguments&gt;</code></pre><p>Using "ExtUtils::XSpp::Cmd" is equivalent to using the "xspp" command line script, except that there is no guarantee for "xspp" to be installed in the system PATH.</p><h2>DOCUMENTATION</h2>
<p>See ExtUtils::XSpp, xspp.</p>

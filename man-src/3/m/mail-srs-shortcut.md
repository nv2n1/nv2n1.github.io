---
title: "Mail::SRS::Shortcut(3)"
name: "mail-srs-shortcut"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-srs-shortcut/"
description: "Mail::SRS::Shortcut – A shortcutting Sender Rewriting Scheme"
---

<p>Mail::SRS::Shortcut – A shortcutting Sender Rewriting Scheme</p> <h2>SYNOPSIS</h2>
<pre><code>        use Mail::SRS::Shortcut;
        my $srs = new Mail::SRS::Shortcut(...);</code></pre><h2>DESCRIPTION</h2>
<p>WARNING: Using the simple Shortcut strategy is a very bad idea. Use the Guarded strategy instead. The weakness in the Shortcut strategy is documented at http://www.anarres.org/projects/srs/</p>
<p>See Mail::SRS for details of the standard SRS subclass interface. This module provides the methods <b>compile()</b> and <b>parse()</b>. It operates without store, and shortcuts around all middleman resenders.</p> <h2>SEE ALSO</h2>
<p>Mail::SRS</p>

---
title: "Debbugs::Text(3)"
name: "debbugs-text"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debbugs-text/"
description: "Debbugs::Text – General routines for text templates"
---

<p>Debbugs::Text -- General routines for text templates</p> <h2>SYNOPSIS</h2>
<pre><code> use Debbugs::Text qw(:templates);
 print fill_in_template(template =&gt; 'cgi/foo');</code></pre><h2>DESCRIPTION</h2>
<p>This module is a replacement for parts of common.pl; subroutines in common.pl will be gradually phased out and replaced with equivalent (or better) functionality here.</p> <h2>BUGS</h2>
<p>None known.</p> <h3>fill_in_template</h3>
<pre>     print fill_in_template(template =&gt; 'template_name',
                            variables =&gt; \%variables,
                            language  =&gt; '..'
                           );
</pre>
<p>Reads a template from disk (if it hasn't already been read in) and fills the template in.</p>

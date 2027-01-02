---
title: "wml::std::label(3)"
name: "wml-std-label"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wml-std-label/"
description: "wml::std::label – Labels and References"
---

<p>wml::std::label – Labels and References</p> <h2>SYNOPSIS</h2>
<pre><code> #use wml::std::label auxfile=NAME
 &lt;label name "Label Section"&gt;
 &lt;ref name&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a mechanism of labels and references. Labels are defined via variables, which are expanded with the &quot;&lt;ref&gt;&quot; tag. A common problem is when labels are referenced before they are defined. For this reason, labels are stored in an auxiliary file. When the module is loaded, this file is read and labels are defined. Then input is processed and at end of input, labels are compared with their previous value. If some labels changed, then all labels are written to the auxiliary file and a message is printed to warn that labels are wrong.</p> <h2>AUTHOR</h2>
<pre> Denis Barbier
 barbier@engelschall.com
</pre> <h2>REQUIRES</h2>
<pre> Internal: P2, P3, P4
 External: --
</pre>

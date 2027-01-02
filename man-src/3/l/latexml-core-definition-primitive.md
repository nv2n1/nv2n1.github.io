---
title: "LaTeXML::Core::Definition::Primitive(3)"
name: "latexml-core-definition-primitive"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-core-definition-primitive/"
description: "\"LaTeXML::Core::Definition::Primitive\" – Primitive Control sequence definitions."
---

<p>&quot;LaTeXML::Core::Definition::Primitive&quot; – Primitive Control sequence definitions.</p> <h2>DESCRIPTION</h2>
<p>These represent primitive control sequences that are converted directly to Boxes or Lists containing basic Unicode content, rather than structured XML, or those executed for side effect during digestion in the LaTeXML::Core::Stomach, changing the LaTeXML::Core::State. The results of invoking a &quot;LaTeXML::Core::Definition::Primitive&quot;, if any, should be a list of digested items (&quot;LaTeXML::Core::Box&quot;, &quot;LaTeXML::Core::List&quot; or &quot;LaTeXML::Core::Whatsit&quot;).</p>
<p>It extends LaTeXML::Core::Definition.</p>
<p>Primitive definitions may have lists of daemon subroutines, &quot;beforeDigest&quot; and &quot;afterDigest&quot;, that are executed before (and before the arguments are read) and after digestion. These should either end with &quot;return;&quot;, &quot;()&quot;, or return a list of digested objects (LaTeXML::Core::Box, etc) that will be contributed to the current list.</p> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>

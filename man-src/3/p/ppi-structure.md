---
title: "PPI::Structure(3)"
name: "ppi-structure"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-structure/"
description: "PPI::Structure – The base class for Perl braced structures"
---

<p>PPI::Structure – The base class for Perl braced structures</p> <h2>INHERITANCE</h2>
<pre>  PPI::Structure
  isa PPI::Node
      isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>PPI::Structure is the root class for all Perl bracing structures. This covers all forms of &quot; [ ... ] &quot;, &quot; { ... } &quot;, and &quot; ( ... ) &quot; brace types, and includes cases where only one half of the pair exist.</p>
<p>The class PPI::Structure itself is full abstract and no objects of that type should actually exist in the tree.</p> <h3>Elements vs Children</h3>
<p>A <b>PPI::Structure</b> has an unusual existence. Unlike a PPI::Document or PPI::Statement, which both simply contain other elements, a structure <b>both</b> contains and consists of content.</p>
<p>That is, the brace tokens are <b>not</b> considered to be &quot;children&quot; of the structure, but are part of it.</p>
<p>In practice, this will mean that while the -&gt;elements and -&gt;tokens methods (and related) <b>will</b> return a list with the brace tokens at either end, the -&gt;children method explicitly will <b>not</b> return the brace.</p> <h2>STRUCTURE CLASSES</h2>
<p>Excluding the transient PPI::Structure::Unknown that exists briefly inside the parser, there are eight types of structure.</p> <h3>PPI::Structure::List</h3>
<p>This covers all round braces used for function arguments, in &quot;foreach&quot; loops, literal lists, and braces used for precedence-ordering purposes.</p> <h3>PPI::Structure::For</h3>
<p>Although <b>not</b> used for the &quot;foreach&quot; loop list, this <b>is</b> used for the special case of the round-brace three-part semicolon-separated &quot;for&quot; loop expression (the traditional C style for loop).</p> <h3>PPI::Structure::Given</h3>
<p>This is for the expression being matched in switch statements.</p> <h3>PPI::Structure::When</h3>
<p>This is for the matching expression in &quot;when&quot; statements.</p> <h3>PPI::Structure::Condition</h3>
<p>This round-brace structure covers boolean conditional braces, such as for &quot;if&quot; and &quot;while&quot; blocks.</p> <h3>PPI::Structure::Block</h3>
<p>This curly-brace and common structure is used for all form of code blocks. This includes those for &quot;if&quot;, &quot;do&quot; and similar, as well as &quot;grep&quot;, &quot;map&quot;, &quot;sort&quot;, &quot;sub&quot; and (labelled or anonymous) scoping blocks.</p> <h3>PPI::Structure::Constructor</h3>
<p>This class covers brace structures used for the construction of anonymous &quot;ARRAY&quot; and &quot;HASH&quot; references.</p> <h3>PPI::Structure::Subscript</h3>
<p>This class covers square-braces and curly-braces used after a -&gt; pointer to access the subscript of an &quot;ARRAY&quot; or &quot;HASH&quot;.</p> <h2>METHODS</h2>
<p>&quot;PPI::Structure&quot; itself has very few methods. Most of the time, you will be working with the more generic PPI::Element or PPI::Node methods, or one of the methods that are subclass-specific.</p> <h3>start</h3>
<p>For lack of better terminology (like &quot;open&quot; and &quot;close&quot;) that has not already in use for some other more important purpose, the two individual braces for the structure are known within PPI as the &quot;start&quot; and &quot;finish&quot; braces (at least for method purposes).</p>
<p>The &quot;start&quot; method returns the start brace for the structure (i.e. the opening brace).</p>
<p>Returns the brace as a PPI::Token::Structure or &quot;undef&quot; if the structure does not have a starting brace.</p>
<p>Under normal parsing circumstances this should never occur, but may happen due to manipulation of the PDOM tree.</p> <h3>finish</h3>
<p>The &quot;finish&quot; method returns the finish brace for the structure (i.e. the closing brace).</p>
<p>Returns the brace as a PPI::Token::Structure or &quot;undef&quot; if the structure does not have a finishing brace. This can be quite common if the document is not complete (for example, from an editor where the user may be halfway through typeing a subroutine).</p> <h3>braces</h3>
<p>The &quot;braces&quot; method is a utility method which returns the brace type, regardless of whether both or just one of the braces is defined.</p>
<p>Returns one of the three strings '[]', '{}', or '()', or &quot;undef&quot; on error (primarily not having a start brace, as mentioned above).</p> <h2>complete</h2>
<p>The &quot;complete&quot; method is a convenience method that returns true if the both braces are defined for the structure, or false if only one brace is defined.</p>
<p>Unlike the top level &quot;complete&quot; method which checks for completeness in depth, the structure complete method ONLY confirms completeness for the braces, and does not recurse downwards.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>

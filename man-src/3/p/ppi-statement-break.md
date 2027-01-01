---
title: "PPI::Statement::Break(3)"
name: "ppi-statement-break"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-statement-break/"
description: "PPI::Statement::Break – Statements which break out of normal statement flow"
---

<p>PPI::Statement::Break – Statements which break out of normal statement flow</p> <h2>SYNOPSIS</h2>
<pre><code>  last;
  goto FOO;
  next if condition();
  return $foo;
  redo;</code></pre><h2>INHERITANCE</h2>
<pre>  PPI::Statement::Break
  isa PPI::Statement
      isa PPI::Node
          isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>&quot;PPI::Statement::Break&quot; is intended to represent statements that break out of the normal statement flow control. This covers the basic types 'redo', 'goto', 'next', 'last' and 'return'.</p> <h2>METHODS</h2>
<p>&quot;PPI::Statement::Break&quot; has no additional methods beyond the default ones provided by PPI::Statement, PPI::Node and PPI::Element.</p>
<p>However, it is expected to gain methods for identifying the line to break to, or the structure to break out of.</p> <h2>TO DO</h2>
<p>- Add the methods to identify the break target</p>
<p>- Add some proper unit testing</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>

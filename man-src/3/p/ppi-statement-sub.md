---
title: "PPI::Statement::Sub(3)"
name: "ppi-statement-sub"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-statement-sub/"
description: "PPI::Statement::Sub – Subroutine declaration"
---

<p>PPI::Statement::Sub – Subroutine declaration</p> <h2>INHERITANCE</h2>
<pre>  PPI::Statement::Sub
  isa PPI::Statement
      isa PPI::Node
          isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>Except for the special BEGIN, CHECK, UNITCHECK, INIT, and END subroutines (which are part of PPI::Statement::Scheduled) all subroutine declarations are lexed as a PPI::Statement::Sub object.</p>
<p>Primarily, this means all of the various &quot;sub foo {}&quot; statements, but also forward declarations such as &quot;sub foo;&quot; or &quot;sub foo($);&quot;. It <b>does not</b> include anonymous subroutines, as these are merely part of a normal statement.</p> <h2>METHODS</h2>
<p>&quot;PPI::Statement::Sub&quot; has a number of methods in addition to the standard PPI::Statement, PPI::Node and PPI::Element methods.</p> <h3>name</h3>
<p>The &quot;name&quot; method returns the name of the subroutine being declared.</p>
<p>In some rare cases such as a naked &quot;sub&quot; at the end of the file, this may return false.</p> <h3>prototype</h3>
<p>If it has one, the &quot;prototype&quot; method returns the subroutine's prototype. It is returned in the same format as &quot;prototype&quot; in PPI::Token::Prototype, cleaned and removed from its brackets.</p>
<p>Returns the subroutine's prototype, or undef if the subroutine does not define one. Note that when the sub has an empty prototype (&quot;()&quot;) the return is an empty string.</p> <h3>block</h3>
<p>With its name and implementation shared with PPI::Statement::Scheduled, the &quot;block&quot; method finds and returns the actual Structure object of the code block for this subroutine.</p>
<p>Returns false if this is a forward declaration, or otherwise does not have a code block.</p> <h3>forward</h3>
<p>The &quot;forward&quot; method returns true if the subroutine declaration is a forward declaration.</p>
<p>That is, it returns false if the subroutine has a code block, or true if it does not.</p> <h3>reserved</h3>
<p>The &quot;reserved&quot; method provides a convenience method for checking to see if this is a special reserved subroutine. It does not check against any particular list of reserved sub names, but just returns true if the name is all uppercase, as defined in perlsub.</p>
<p>Note that in the case of BEGIN, CHECK, UNITCHECK, INIT and END, these will be defined as PPI::Statement::Scheduled objects, not subroutines.</p>
<p>Returns true if it is a special reserved subroutine, or false if not.</p> <h3>type</h3>
<p>The &quot;type&quot; method checks and returns the declaration type of the statement, which will be one of 'my', 'our', or 'state'.</p>
<p>Returns a string of the type, or &quot;undef&quot; if the type is not declared.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>

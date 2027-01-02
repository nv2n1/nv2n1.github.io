---
title: "Syntax::Operator::Eqr(3)"
name: "syntax-operator-eqr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-syntax-operator-eqr/"
description: "\"Syntax::Operator::Eqr\" – string equality and regexp match operator"
---

<p>&quot;Syntax::Operator::Eqr&quot; – string equality and regexp match operator</p> <h2>SYNOPSIS</h2>
<p>On Perl v5.38 or later:</p><pre><code>   use v5.38;
   use Syntax::Operator::Eqr;
   if($str eqr $pat) {
      say "x and y are both undef, or both defined and equal strings, " .
          "or y is a regexp that matches x";
   }</code></pre><p>Or via Syntax::Keyword::Match on Perl v5.14 or later:</p><pre><code>   use v5.14;
   use Syntax::Keyword::Match;
   use Syntax::Operator::Eqr;
   match($str : eqr) {
      case(undef)   { say "The variable is not defined" }
      case("")      { say "The variable is defined but is empty" }
      case(qr/^.$/) { say "The variable contains exactly one character" }
      default       { say "The string contains more than one" }
   }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an infix operators that implements a matching operation whose behaviour depends on whether the right-hand side operand is undef, a quoted regexp object, or some other value. If undef, it is true only if the lefthand operand is also undef. If a quoted regexp object, it behaves like Perl's &quot;=~&quot; pattern-matching operator. If neither, it behaves like the &quot;eq&quot; operator.</p>
<p>This operator does not warn when either or both operands are &quot;undef&quot;.</p>
<p>Support for custom infix operators was added in the Perl 5.37.x development cycle and is available from development release v5.37.7 onwards, and therefore in Perl v5.38 onwards. The documentation of XS::Parse::Infix describes the situation in more detail.</p>
<p>While Perl versions before this do not support custom infix operators, they can still be used via &quot;XS::Parse::Infix&quot; and hence XS::Parse::Keyword. Custom keywords which attempt to parse operator syntax may be able to use these. One such module is Syntax::Keyword::Match; see the SYNOPSIS example given above.</p> <h3>Comparison With Smartmatch</h3>
<p>At first glance it would appear a little similar to core perl's ill-fated smartmatch operator (&quot;~~&quot;), but this version is much simpler. It does not try to determine if stringy or numerical match is preferred, nor does it attempt to make sense of any &quot;ARRAY&quot;, &quot;HASH&quot;, &quot;CODE&quot; or other complicated container values on either side. Its behaviour is in effect entirely determined by the value on its righthand side - the three cases of &quot;undef&quot;, some &quot;qr/.../&quot; object, or anything else.</p>
<p>This in particular makes it behave sensibly with the &quot;match/case&quot; syntax provided by Syntax::Keyword::Match.</p> <h2>OPERATORS</h2> <h3>eqr</h3>
<pre>   my $matches = $lhs eqr $rhs;
</pre>
<p>Yields true if both operands are &quot;undef&quot;, or if the right-hand side is a quoted regexp value that matches the left-hand side, or if both are defined and contain equal string values. Yields false if given exactly one &quot;undef&quot;, two unequal strings, or a string that does not match the pattern.</p> <h2>FUNCTIONS</h2>
<p>As a convenience, the following functions may be imported which implement the same behaviour as the infix operators, though are accessed via regular function call syntax.</p>
<p>These wrapper functions are implemented using XS::Parse::Infix, and thus have an optimising call-checker attached to them. In most cases, code which calls them should not in fact have the full runtime overhead of a function call because the underlying test operator will get inlined into the calling code at compiletime. In effect, code calling these functions should run with the same performance as code using the infix operators directly.</p> <h3>is_eqr</h3>
<pre>   my $matches = is_eqr( $lhs, $rhs );
</pre>
<p>A function version of the &quot;eqr&quot; stringy operator.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Syntax::Operator::Equ - equality operators that distinguish &quot;undef&quot;</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>

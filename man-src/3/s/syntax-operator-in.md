---
title: "Syntax::Operator::In(3)"
name: "syntax-operator-in"
section: "3"
letter: "s"
url: "/docs/linux/man/3-syntax-operator-in/"
description: "\"Syntax::Operator::In\" – infix element-of-list meta-operator"
---

<p>&quot;Syntax::Operator::In&quot; – infix element-of-list meta-operator</p> <h2>SYNOPSIS</h2>
<p>On Perl v5.38 or later:</p><pre><code>   use Syntax::Operator::In;
   if($x in:eq @some_strings) {
      say "x is one of the given strings";
   }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an infix meta-operator that implements a element-of-list test on either strings or numbers.</p>
<p>Support for custom infix operators was added in the Perl 5.37.x development cycle and is available from development release v5.37.7 onwards, and therefore in Perl v5.38 onwards. The documentation of XS::Parse::Infix describes the situation in more detail.</p>
<p>While Perl versions before this do not support custom infix operators, they can still be used via &quot;XS::Parse::Infix&quot; and hence XS::Parse::Keyword. Custom keywords which attempt to parse operator syntax may be able to use these.</p>
<p>For operators that already specialize on string or numerical equality, see instead Syntax::Operator::Elem.</p> <h2>OPERATORS</h2> <h3>in</h3>
<pre>   my $present = $lhs in:OP @rhs;
   my $present = $lhs in&lt;OP&gt; @rhs;
</pre>
<p>Yields true if the value on the lefhand side is equal to any of the values in the list on the right, according to some equality test operator &quot;OP&quot;.</p>
<p>This test operator must be either &quot;eq&quot; for string match, or &quot;==&quot; for number match, or any other custom infix operator that is registered in the &quot;XPI_CLS_EQUALITY&quot; classification.</p>
<p>There are currently two accepted forms of the syntax for this operator, using either a prefix colon or a circumfix pair of angle-brackets. They are entirely identical in semantics, differing only in the surface-level syntax to notate them. This is because I'm still entirely undecided on which notation is better in terms of readable neatness, flexibility, parsing ambiguity and so on. This is somewhat of an experiment to see which will eventually win.</p> <h2>TODO</h2>
<ul> <li>Improve runtime performance of compiletime-constant sets of strings, by detecting when the RHS contains string constants and convert it into a hash lookup.</li> <li>Consider cross-module integration with Syntax::Keyword::Match, permitting  <pre>   match($val : elem) {
      case(@arr_of_strings) { ... }
   }
    </pre> <p>Or perhaps this would be too weird, and maybe &quot;match/case&quot; should have an &quot;any-of&quot; list/array matching ability itself. See also &lt;https://rt.cpan.org/Ticket/Display.html?id=143482&gt;.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>

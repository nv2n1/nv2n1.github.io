---
title: "Syntax::Operator::Elem(3)"
name: "syntax-operator-elem"
section: "3"
letter: "s"
url: "/docs/linux/man/3-syntax-operator-elem/"
description: "\"Syntax::Operator::Elem\" – element-of-list operators"
---

<p>&quot;Syntax::Operator::Elem&quot; – element-of-list operators</p> <h2>SYNOPSIS</h2>
<p>On Perl v5.38 or later:</p><pre><code>   use Syntax::Operator::Elem;
   if($x elem @some_strings) {
      say "x is one of the given strings";
   }</code></pre><p>Or on Perl v5.14 or later:</p><pre><code>   use v5.14;
   use Syntax::Operator::Elem qw( elem_str );
   if(elem_str $x, @some_strings) {
      say "x is one of the given strings";
   }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides infix operators that implement element-of-list tests for strings and numbers.</p>
<p>Support for custom infix operators was added in the Perl 5.37.x development cycle and is available from development release v5.37.7 onwards, and therefore in Perl v5.38 onwards. The documentation of XS::Parse::Infix describes the situation in more detail.</p>
<p>While Perl versions before this do not support custom infix operators, they can still be used via &quot;XS::Parse::Infix&quot; and hence XS::Parse::Keyword. Custom keywords which attempt to parse operator syntax may be able to use these.</p>
<p>Additionally, earlier versions of perl can still use the function-like wrapper versions of these operators. Even though the syntax appears like a regular function call, the code is compiled internally into the same more efficient operator internally, so will run without the function-call overhead of a regular function.</p> <h2>OPERATORS</h2> <h3>elem</h3>
<pre>   my $present = $lhs elem @rhs;
</pre>
<p>Yields true if the string on the lefthand side is equal to any of the strings in the list on the right.</p>
<p>Note that it is specifically <b>not</b> guaranteed that this test will be performed in any particular order. Nor is it guaranteed that any &quot;eq&quot; operator overloading present on any of the elements is respected. These conditions may allow an implementation at least partially based on a hash, balanced binary tree, or other techniques.</p> <h3>∈</h3>
<pre>   my $present = $lhs ∈ @rhs;
</pre>
<p>Yields true if the number on the lefthand side is equal to any of the numbers in the list on the right.</p>
<p>Note that it is specifically <b>not</b> guaranteed that this test will be performed in any particular order. Nor is it guaranteed that any &quot;==&quot; operator overloading present on any of the elements is respected. These conditions may allow an implementation at least partially based on a hash, balanced binary tree, or other techniques.</p> <h2>FUNCTIONS</h2>
<p>As a convenience, the following functions may be imported which implement the same behaviour as the infix operators, though are accessed via regular function call syntax.</p> <h3>elem_str</h3>
<pre>   my $present = elem_str( $lhs, @rhs );
</pre>
<p>A function version of the &quot;elem&quot; stringy operator.</p> <h3>elem_num</h3>
<pre>   my $present = elem_num( $lhs, @rhs );
</pre>
<p>A function version of the &quot;∈&quot; numerical operator.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>

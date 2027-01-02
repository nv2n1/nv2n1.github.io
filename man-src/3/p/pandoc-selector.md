---
title: "Pandoc::Selector(3)"
name: "pandoc-selector"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pandoc-selector/"
description: "Pandoc::Selector – Pandoc document selector language"
---

<p>Pandoc::Selector – Pandoc document selector language</p> <h2>SYNOPSIS</h2>
<pre><code>  my $selector = Pandoc::Selector-&gt;new('Code.perl|CodeBlock.perl');
  # check whether an element matches
  $selector-&gt;match($element);
  # use as element method
  $element-&gt;match('Code.perl|CodeBlock.perl')</code></pre><h2>DESCRIPTION</h2>
<p>Pandoc::Selector provides a language to select elements of a Pandoc document. It borrows ideas from CSS Selectors &lt;https://www.w3.org/TR/selectors-3/&gt;, XPath &lt;https://www.w3.org/TR/xpath/&gt; and similar languages.</p>
<p>The language is being developed together with this implementation.</p> <h2>EXAMPLES</h2>
<pre>  Header#main
  Code.perl
  Code.perl.raw
  :inline
</pre> <h2>SELECTOR GRAMMAR</h2>
<p>Whitespace between parts of the syntax is optional and not included in the following grammar. A <b>Selector</b> is a list of one or more <b>expression lists</b> separated by pipes (&quot;|&quot;). For instance the selector &quot;Subscript|Superscript&quot; selects both Subscript elements and Superscript elements.</p>

<pre>  Selector        ::= ExpressionList ( '|' ExpressionList )*
</pre>
<p>An <b>expression list</b> is a list of one or more <b>expressions</b>:</p>

<pre>  ExpressionList  ::= Expression ( Expression )*
</pre>
<p>An <b>expression</b> is any of <b>name expression</b>, <b>id expression</b>, <b>class</b> <b>expression</b>, and <b>type expression</b>.</p>

<pre>  Expression      ::= NameExpression
                      | IdExpression
                      | ClassExpression
                      | TypeExpression
  NameExpression  ::= Name
  Name            ::= [A-Za-z]+
  IdExpression    ::= '#' [\p{L}\p{N}_-]+
  ClassExpression ::= '.' [\p{L}\p{N}_-]+
  TypeExpression  ::= ':' Name
</pre> <h2>SEE ALSO</h2>
<p>See example filter &quot;select&quot; to select parts of a document.</p>

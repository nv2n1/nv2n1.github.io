---
title: "LaTeXML::MathParser(3)"
name: "latexml-mathparser"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-mathparser/"
description: "\"LaTeXML::MathParser\" – parses mathematics content"
---

<p>&quot;LaTeXML::MathParser&quot; – parses mathematics content</p> <h2>DESCRIPTION</h2>
<p>&quot;LaTeXML::MathParser&quot; parses the mathematical content of a document. It uses Parse::RecDescent and a grammar &quot;MathGrammar&quot;.</p> <h3>Math Representation</h3>
<p>Needs description.</p> <h3>Possibile Customizations</h3>
<p>Needs description.</p> <h3>Convenience functions</h3>
<p>The following functions are exported for convenience in writing the grammar productions.</p>
<dl> 
<dt>&quot;$node = New($name,$content,%attributes);&quot;</dt> 
<dd>Creates a new &quot;XMTok&quot; node with given $name (a string or undef), and $content (a string or undef) (but at least one of name or content should be provided), and attributes.</dd> 
<dt>&quot;$node = Arg($node,$n);&quot;</dt> 
<dd>Returns the $n-th argument of an &quot;XMApp&quot; node; 0 is the operator node.</dd> 
<dt>&quot;Annotate($node,%attributes);&quot;</dt> 
<dd>Add attributes to $node.</dd> 
<dt>&quot;$node = Apply($op,@args);&quot;</dt> 
<dd>Create a new &quot;XMApp&quot; node representing the application of the node $op to the nodes @args.</dd> 
<dt>&quot;$node = ApplyDelimited($op,@stuff);&quot;</dt> 
<dd>Create a new &quot;XMApp&quot; node representing the application of the node $op to the arguments found in @stuff. @stuff are delimited arguments in the sense that the leading and trailing nodes should represent open and close delimiters and the arguments are separated by punctuation nodes.</dd> 
<dt>&quot;$node = InterpretDelimited($op,@stuff);&quot;</dt> 
<dd>Similar to &quot;ApplyDelimited&quot;, this interprets sequence of delimited, punctuated items as being the application of $op to those items.</dd> 
<dt>&quot;$node = recApply(@ops,$arg);&quot;</dt> 
<dd>Given a sequence of operators and an argument, forms the nested application &quot;op(op(...(arg)))&quot;&gt;.</dd> 
<dt>&quot;$node = InvisibleTimes;&quot;</dt> 
<dd>Creates an invisible times operator.</dd> 
<dt>&quot;$boole = isMatchingClose($open,$close);&quot;</dt> 
<dd>Checks whether $open and $close form a `normal' pair of delimiters, or if either is &quot;.&quot;.</dd> 
<dt>&quot;$node = Fence(@stuff);&quot;</dt> 
<dd>Given a delimited sequence of nodes, starting and ending with open/close delimiters, and with intermediate nodes separated by punctuation or such, attempt to guess what type of thing is represented such as a set, absolute value, interval, and so on. <p>This would be a good candidate for customization!</p> </dd> 
<dt>&quot;$node = NewFormulae(@stuff);&quot;</dt> 
<dd>Given a set of formulas, construct a &quot;Formulae&quot; application, if there are more than one, else just return the first.</dd> 
<dt>&quot;$node = NewList(@stuff);&quot;</dt> 
<dd>Given a set of expressions, construct a &quot;list&quot; application, if there are more than one, else just return the first.</dd> 
<dt>&quot;$node = LeftRec($arg1,@more);&quot;</dt> 
<dd>Given an expr followed by repeated (op expr), compose the left recursive tree. For example &quot;a + b + c - d&quot; would give &quot;(- (+ a b c) d)&quot;&gt;</dd> 
<dt>&quot;MaybeFunction($token);&quot;</dt> 
<dd>Note the possible use of $token as a function, which may cause incorrect parsing. This is used to generate warning messages.</dd>
</dl> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>

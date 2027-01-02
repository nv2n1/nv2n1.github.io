---
title: "LaTeXML::Post::MathML(3)"
name: "latexml-post-mathml"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-post-mathml/"
description: "\"LaTeXML::Post::MathML\" – Post-Processing modules for converting math to MathML."
---

<p>&quot;LaTeXML::Post::MathML&quot; – Post-Processing modules for converting math to MathML.</p> <h2>SYNOPSIS</h2>
<p>"LaTeXML::Post::MathML" is the abstract base class for the MathML Postprocessor; "LaTeXML::Post::MathML::Presentation" and "LaTeXML::Post::MathML::Content" convert XMath to either Presentation or Content MathML, or with that format as the principle branch for Parallel markup.</p><h2>DESCRIPTION</h2>
<p>The conversion is carried out primarly by a tree walk of the &quot;XMath&quot; expression; appropriate handlers are selected and called depending on the operators and forms encountered. Handlers can be defined on applications of operators, or on tokens; when a token is applied, it's application handler takes precedence over it's token handler</p> <h3>&quot;DefMathML($key,$presentation,$content);&quot;</h3>
<p>Defines presentation and content handlers for $key. $key is of the form &quot;TYPE:ROLE:MEANING&quot;, where</p>

<pre>  TYPE    : is one either C&lt;Token&gt; or C&lt;Apply&gt; (or C&lt;Hint&gt; ?)
  ROLE    : is a grammatical role (on XMath tokens)
  MEANING : is the meaning attribute (on XMath tokens)
</pre>
<p>Any of these can be &quot;?&quot; to match any role or meaning; matches of both are preferred, then match of meaning or role, or neither.</p>
<p>The subroutine handlers for presentation and content are given by $presentation and $content, respectively. Either can be &quot;undef&quot;, in which case some other matching handler will be invoked.</p>
<p>For &quot;Token&quot; handlers, the arguments passed are the token node; for &quot;Apply&quot; handler, the arguments passed are the operator node and any arguments.</p>
<p>However, it looks like some &quot;TOKEN&quot; handlers are being defined to take &quot;$content,%attributes&quot; being the string content of the token, and the token's attributes!</p> <h3>Presentation Conversion Utilties</h3>
<dl> 
<dt>&quot;$mmlpost-&gt;pmml_top($node,$style);&quot;</dt> 
<dd>This is the top-level converter applied to an &quot;XMath&quot; node. It establishes a local context for font, style, size, etc. It generally does the bulk of the work for a PresentationMathML's &quot;translateNode&quot;, although the latter wraps the actual &quot;m:math&quot; element around it. (&quot;style&quot; is display or text).</dd> 
<dt>pmml($node), pmml_smaller($node), pmml_scriptsizsize($node)</dt> 
<dd>Converts the &quot;XMath&quot; $node to Presentation MathML. The latter two are used when the context calls for smaller (eg. fraction parts) or scriptsize (eg sub or superscript) size or style, so that the size encoded within $node will be properly accounted for.</dd> 
<dt>&quot;pmml_mi($node,%attributes)&quot;, &quot;pmml_mn($node,%attributes)&quot;, &quot;pmml_mo($node,%attributes)&quot;</dt> 
<dd>These are &quot;Token&quot; handlers, to create &quot;m:mi&quot;, &quot;m:mn&quot; and &quot;m:mo&quot; elements, respectively. When called as a handler, they will be supplied only with an &quot;XMath&quot; node (typically an &quot;XMTok&quot;). For convenient reuse, these functions may also be called on a 'virtual' token: with $node being a string (that would have been the text content of the &quot;XMTok&quot;), and the %attributes that would have been the token's attributes.</dd> 
<dt>&quot;pmml_infix($op,@args)&quot;, &quot;pmml_script($op,@args)&quot;, &quot;pmml_bigop($op,@args)&quot;</dt> 
<dd>These are &quot;Apply&quot; handlers, for handling general infix, sub or superscript, or bigop (eg. summations) constructs. They are called with the operator token, followed by the arguments; all are &quot;XMath&quot; elements.</dd> 
<dt>pmml_row(@items)</dt> 
<dd>This wraps an &quot;m:mrow&quot; around the already converted @items if need; That is, if there is only a single item it is returned without the &quot;m:mrow&quot;.</dd> 
<dt>pmml_unrow($pmml)</dt> 
<dd>This perverse utility takes something that has already been converted to Presentation MathML. If the argument is an &quot;m:mrow&quot;, it returns a list of the mathml elements within that row, otherwise it returns a list containing the single element $pmml.</dd> 
<dt>&quot;pmml_parenthesize($item,$open,$close)&quot;</dt> 
<dd>This utility parenthesizes the (already converted MathML) $item with the string delimiters $open and $close. These are converted to an &quot;m:mrow&quot; with &quot;m:mo&quot; for the fences, unless the &quot;usemfenced&quot; switch is set, in which case &quot;m:mfenced&quot; is used.</dd> 
<dt>&quot;pmml_punctuate($separators,@items) &quot;</dt> 
<dd>This utility creates an &quot;m:mrow&quot; by interjecting the punctuation between suceessive items in the list of already converted @items. If there are more than one character in $separators the first is used between the first pair, the next between the next pair; if the separators is exhausted, the last is repeated between remaining pairs. $separators defaults to (repeated) comma.</dd>
</dl> <h3>Content Conversion Utilties</h3>
<dl> 
<dt>&quot;$mmlpost-&quot;cmml_top($node); &gt;</dt> 
<dd>This is the top-level converter applied to an &quot;XMath&quot; node. It establishes a local context for font, style, size, etc (were it needed). It generally does the bulk of the work for a ContentMathML's &quot;translateNode&quot;, although the latter wraps the actual &quot;m:math&quot; element around it.</dd> 
<dt>cmml($node)</dt> 
<dd>Converts the &quot;XMath&quot; $node to Content MathML.</dd> 
<dt>cmml_leaf($token)</dt> 
<dd>Converts the &quot;XMath&quot; token to an &quot;m:ci&quot;, &quot;m:cn&quot; or &quot;m:csymbol&quot;, under appropriate circumstances.</dd> 
<dt>cmml_decoratedSymbol($item)</dt> 
<dd>Similar to &quot;cmml_leaf&quot;, but used when an operator is itself, apparently, an application. This converts $item to Presentation MathML to use for the content of the &quot;m:ci&quot;.</dd> 
<dt>cmml_not($arg)</dt> 
<dd>Construct the not of the argument $arg.</dd> 
<dt>&quot;cmml_synth_not($op,@args)&quot;</dt> 
<dd>Synthesize an operator by applying &quot;m:not&quot; to another operator ($op) applied to its @args (&quot;XMath&quot; elements that will be converted to Content MathML). This is useful to define a handler for, eg., c&lt;not-approximately-equals&gt; in terms of c&lt;m:approx&gt;.</dd> 
<dt>&quot;cmml_synth_complement($op,@args)&quot;</dt> 
<dd>Synthesize an operator by applying a complementary operator ($op) to the reverse of its @args (&quot;XMath&quot; elements that will be converted to Content MathML). This is useful to define a handler for, eg. &quot;superset-of-or-equals&quot; using &quot;m:subset&quot;.</dd> 
<dt>&quot;cmml_or_compose($operators,@args)&quot;</dt> 
<dd>Synthesize an operator that stands for the &quot;or&quot; of several other operators (eg. c&lt;less-than-or-similar-to-or-approximately-equals&gt;) by composing it of the &quot;m:or&quot; of applying each of &quot;m:less&quot; and &quot;m:approx&quot; to the arguments. The first operator is applied to the converted arguments, while the rest are applied to &quot;m:share&quot; elements referring to the previous ones.</dd> 
<dt>cmml_share($node)</dt> 
<dd>Converts the &quot;XMath&quot; $node to Content MathML, after assuring that it has an id, so that it can be shared.</dd> 
<dt>cmml_shared($node)</dt> 
<dd>Generates a &quot;m:share&quot; element referting to $node, which should have an id (such as after calling &quot;cmml_share&quot;).</dd>
</dl> <h2>Math Processors, Generally.</h2>
<p>We should probably formalize the idea of a Math Processor as an abstract class, but let this description provide a starting overview. A MathProcessor follows the API of &quot;LaTeXML::Post&quot; processors, by handling &quot;process&quot;, which invokes &quot;processNode&quot; on all &quot;Math&quot; nodes; That latter inserts the result of either &quot;translateNode&quot; or &quot;translateParallel&quot;, applied to the &quot;XMath&quot; representation, into the &quot;Math&quot; node.</p>
<p>Parallel translation is done whenever additional MathProcessors have been specified, via the &quot;setParallel&quot; method; these are simply other MathProcessors following the same API.</p>

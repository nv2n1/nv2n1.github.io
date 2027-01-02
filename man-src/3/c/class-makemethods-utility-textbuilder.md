---
title: "Class::MakeMethods::Utility::TextBuilder(3)"
name: "class-makemethods-utility-textbuilder"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-utility-textbuilder/"
description: "Class::MakeMethods::Utility::TextBuilder – Basic text substitutions"
---

<p>Class::MakeMethods::Utility::TextBuilder – Basic text substitutions</p> <h2>SYNOPSIS</h2>
<pre><code> print text_builder( $base_text, @exprs )</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a single function, which implements a simple &quot;text macro&quot; mechanism for assembling templated text strings.</p>

<pre>  $expanded_text = text_builder( $base_text, @exprs )
</pre>
<p>Returns a modified copy of $base_text using rules from the @exprs list.</p>
<p>The @exprs list may contain any of the following:</p>
<ul> <li>A string, in which any '*' characters will be replaced by the base text. The interpolated string then replaces the base text.</li> <li>A code-ref, which will be called with the base text as its only argument. The result of that call then replaces the base text.</li> <li>A hash-ref, which will be added to the substitution hash used in the second pass, below.</li> <li>An array-ref, containing additional expressions to be treated as above.</li>
</ul>
<p>After any initial string and code-ref rules have been applied, the hash of substitution rules are applied.</p>
<p>The text will be searched for occurrences of the keys of the substitution hash, which will be modified based on the corresponding value in the hash. If the substitution key ends with '{}', the search will also match a balanced block of braces, and that value will also be used in the substitution.</p>
<p>The hash-ref may contain the following types of rules:</p>
<ul> <li>'string' =&gt; 'string' <p>Occurrences of the first string are to be replaced by the second.</p> </li> <li>'string' =&gt; <i>code_ref</i> <p>Occurrences of the string are to be replaced by the results of calling the subroutine with no arguments.</p> </li> <li>'string{}' =&gt; 'string' <p>Occurrences of the first string and subsequent block of braces are replaced by a copy of the second string in which any '*' characters have first been replaced by the contents of the brace block.</p> </li> <li>'string{}' =&gt; <i>code_ref</i> <p>Occurrences of the string and subsequent block of braces are replaced by the results of calling the subroutine with the contents of the brace block as its only argument.</p> </li> <li>'string{}' =&gt; <i>hash_ref</i> <p>Occurrences of the string and subsequent block of braces are replaced by using the contents of the brace block as a key into the provided hash-ref.</p> </li>
</ul> <h2>EXAMPLE</h2>
<p>The following text and modification rules provides a skeleton for a collection letter:</p>

<pre>  my $letter = &quot;You owe us AMOUNT. Please pay up!\n\n&quot; . 
                  &quot;THREAT{SEVERITY}&quot;;
  
  my @exprs = (
    &quot;Dear NAMEm\n\n*&quot;,
    &quot;*\n\n-- The Management&quot;,
    
    { 'THREAT{}' =&gt; { 'good'=&gt;'Please?', 'bad'=&gt;'Or else!' } },
    
    &quot;\t\t\t\tDATE\n*&quot;,
    { 'DATE' =&gt; 'Tuesday, April 1, 2001' },
  );
</pre>
<p>One might invoke this template by providing additional data for a given instance and calling the text_builder function:</p>

<pre>  my $item = { 'NAME'=&gt;'John', 'AMOUNT'=&gt;'200 camels', 'SEVERITY'=&gt;'bad' };
  
  print text_builder( $letter, @exprs, $item );
</pre>
<p>The resulting output is shown below:</p>

<pre>                                  Tuesday, April 1, 2001
  Dear John,
  
  You owe us 200 camels. Please pay up!
  
  Or else!
  
  -- The Management
</pre> <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p>

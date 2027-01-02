---
title: "Text::DelimMatch(3)"
name: "text-delimmatch"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-delimmatch/"
description: "Text::DelimMatch – Perl extension to find regexp delimited strings with proper nesting"
---

<p>Text::DelimMatch – Perl extension to find regexp delimited strings with proper nesting</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::DelimMatch;
  $mc = new Text::DelimMatch, $startdelim, $enddelim;
  $mc-&gt;quote('"');
  $mc-&gt;escape("\\");
  $mc-&gt;double_escape('"');
  $mc-&gt;case_sensitive(1);
  ($prefix, $match, $remainder) = $mc-&gt;match($string);
  ($prefix, $nextmatch, $remainder) = $mc-&gt;match();
  $middle = $mc-&gt;strip_delim($match); # returns $match w/o start and end delim</code></pre><h2>DESCRIPTION</h2>
<p>These routines allow you to match delimited substrings in a buffer. The delimiters can be specified with any regular expression and the start and end delimiters need not be the same. If the delimited text is properly nested, entire nested groups are returned.</p>
<p>In addition, you may specify quoting and escaping characters that contribute to the recognition of start and end delimiters.</p>
<p>For example, if you specify the start and end delimiters as '\(' and '\)', respectively, and the double quote character as a quoting character, and the backslash as an escaping character, then the delimited substring in this buffer is &quot;(ma(t)c\)h)&quot;:</p>

<pre>  'prefix text &quot;(quoted text)&quot; \(escaped \&quot; text) (ma(t)c\)h) postfix text'
</pre>
<p>In order to support this rather complex interface, the matching context is encapsulated in an object. The object, Text::DelimMatch, has the following public methods:</p>
<dl> 
<dt>new $start, $end, $escape, $dblesc, $qs1, $qe1, ... $qsn, $qen</dt> 
<dd>Creates a new object. All of the arguments are optional, and can be set with other methods, but they must be passed in the specified order: start delimiter, end delimiter, escape characters, double escape characters, and a set of quote characters.</dd> 
<dt>match $string</dt> 
<dd>In an array context, returns ($pre, $match, $post) where $pre is the text preceding the first match, $match is the matched text (including the delimiters), and $post is the rest of the text in the buffer. In a scalar context, returns $match. <p>If $string is not provided on subsequent calls, the $post from the previous match is used, unless keep is false. If keep is false, the match always fails.</p> </dd> 
<dt>strip_delim $string</dt> 
<dd>Returns $string with the start and end delimiters removed.</dd> 
<dt>delim $start, $end</dt> 
<dd>Set the start and end delimiters. Only one set of delimiters can be in use at any one time. <p>Returns the delimters in use before this call.</p> </dd> 
<dt>quote $startq, $endq</dt> 
<dd>Specifies the start and end quote characters. Multiple quote character pairs are supported, so this function is additive. To clear the current settings, pass no arguments, e.g., $mc-&gt;<b>quote()</b>. <p>If only $start is passed, $end is assumed to be the same.</p> <p>In matching, quotes occur in pairs. In other words, if (&quot;,&quot;) and (',') are both specified as quote pairs and a string beginning with &quot; is found, it is ended only by another &quot;, not by '.</p> <p>Returns the quote hash in use before this call.</p> </dd> 
<dt>escape $esc</dt> 
<dd>Specifies a set of escaping characters. This can only be a string of characters. $esc can be a regexp set or a simple string. If it is a simple string, it will be translated into the regexp set &quot;[ quotemeta($esc) ]&quot;. <p>Returns the escape characters in use before this call.</p> </dd> 
<dt>double_escape $esc</dt> 
<dd>Specifies a set of double-escaping characters, i.e., characters that are considered escaped if they occur in pairs. For example, in some languages,  <pre>  'Don''t you see?'
    </pre> <p>defines a string containing a single apostrophe.</p> <p>$esc can only be a string of characters. $esc can be a regexp set or a simple string. If it is a simple string, it will be translated into the regexp set &quot;[ quotemeta($esc) ]&quot;.</p> <p>Returns the double-escaping characters in use before this call.</p> </dd> 
<dt>case_sensitive $bool</dt> 
<dd>Sets case sensitivity to $bool or true if $bool is not specified. <p>Returns the case sensitivity in use before this call.</p> </dd> 
<dt>keep $bool</dt> 
<dd>Sets keep to $bool or true if $bool is not specified. <p>Keep, which is true by default, specifies whether or not the matching context object keeps a local copy of the buffer used in matching. Keeping a local copy allows repeated matching on the same buffer, but might be a bad idea if the buffer is a terabyte long. ;-)</p> <p>Returns the keep setting in use before this call.</p> </dd> 
<dt>returndelim $bool</dt> 
<dd>Sets returndelim to $bool or true if $bool is not specified. <p>Returndelim, which is true by default, specifies whether or not the start and end delimiters are returned with the matching string.</p> <p>Returns the returndelim setting in use before this call.</p> </dd> 
<dt>error $seterr</dt> 
<dd>Returns the last error that occured. If $seterr is passed, the error is set to that value. Some common kinds of bad input are detected and an error condition is raised. If an error condition is raised, all matching fails until the error is cleared. <p>The most common error is a bad regular expression, for example specifing the start delimiter as &quot;(&quot; instead of &quot;\\(&quot;. Remember, these are regexps!</p> </dd> 
<dt>pre_matched</dt> 
<dd>Returns the prefix text from the last match if keep is true. Sets an error and returns an empty string if keep is false.</dd> 
<dt>matched</dt> 
<dd>Returns the matched text from the last match if keep is true. Sets an error and returns an empty string if keep is false.</dd> 
<dt>post_matched</dt> 
<dd>Returns the postfix text from the last match if keep is true. Sets an error and returns an empty string if keep is false.</dd> 
<dt>debug $bool</dt> 
<dd>Sets debug to $bool or true if $bool is not specified. <p>If debug is true, informative and progress messages are printed to STDOUT by some methods.</p> <p>Returns the debugging setting in use before this call.</p> </dd> 
<dt>dump</dt> 
<dd>For debugging, prints all of the instance variables for a particular object.</dd> 
<dt>slow $bool</dt> 
<dd>For debugging. Some classes of delimited strings can be located with much faster algorithms than can be used in the most general case. If slow is true, the slower, general algorithm is always used.</dd>
</dl>
<p>For simplicity, and backward compatibility with the previous (limited release) incarnation of this module, the following functions are also available directly:</p>
<dl> 
<dt>nested_match ($string, $start, $end, $three)</dt> 
<dd>If $three is true, returns ($pre, $match, $post) in an array context otherwise returns (&quot;$pre$match&quot;, $post). In a scalar context, returns &quot;$pre$match&quot;.</dd> 
<dt>skip_nested_match ($string, $start, $end, $three)</dt> 
<dd>If $three is true, returns ($pre, $match, $post) in an array context otherwise returns (&quot;$pre$match&quot;, $post). In a scalar context, returns $post.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>  $mc = new Text::DelimMatch '&quot;';
  $mc-&gt;('pre &quot;match&quot; post') == '&quot;match&quot;';
  $mc-&gt;delim(&quot;\\(&quot;, &quot;\\)&quot;);
  $mc-&gt;('pre (match) post')   == ('pre ', '(match)', ' post');
  $mc-&gt;('pre (ma(t)ch) post') == ('pre ', '(ma(t)ch)', ' post');
 
  $mc-&gt;quote('&quot;');
  $mc-&gt;escape(&quot;\\&quot;);
  $mc-&gt;('pre (ma&quot;)&quot;tch) post') == ('pre ', '(ma&quot;)&quot;tch)', ' post');
  $mc-&gt;('pre (ma(t)c\)h\&quot;) post') == ('pre ', '(ma(t)c\)h\&quot;)', ' post');
</pre>
<p>See also test.pl in the distribution.</p> <h2>AUTHOR</h2>
<p>Norman Walsh, ndw@nwalsh.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1997-2002 Norman Walsh. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>WARRANTY</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>

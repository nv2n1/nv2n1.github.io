---
title: "Text::ParseWords(3)"
name: "text-parsewords"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-parsewords/"
description: "Text::ParseWords – parse text into an array of tokens or array of arrays"
---

<p>Text::ParseWords – parse text into an array of tokens or array of arrays</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::ParseWords;
  @lists = nested_quotewords($delim, $keep, @lines);
  @words = quotewords($delim, $keep, @lines);
  @words = shellwords(@lines);
  @words = parse_line($delim, $keep, $line);
  @words = old_shellwords(@lines); # DEPRECATED!</code></pre><h2>DESCRIPTION</h2>
<p>The nested_quotewords() and quotewords() functions accept a delimiter (which can be a regular expression) and a list of lines and then breaks those lines up into a list of words ignoring delimiters that appear inside quotes. quotewords() returns all of the tokens in a single long list, while nested_quotewords() returns a list of token lists corresponding to the elements of @lines. parse_line() does tokenizing on a single string. The *quotewords() functions simply call parse_line(), so if you're only splitting one line you can call parse_line() directly and save a function call.</p>
<p>The $keep controls what happens with delimters and special characters:</p>
<dl> 
<dt>true</dt> 
<dd>If true, then the tokens are split on the specified delimiter, but all other characters (including quotes and backslashes) are kept in the tokens.</dd> 
<dt>false</dt> 
<dd>If $keep is false then the *quotewords() functions remove all quotes and backslashes that are not themselves backslash-escaped or inside of single quotes (i.e., quotewords() tries to interpret these characters just like the Bourne shell). NB: these semantics are significantly different from the original version of this module shipped with Perl 5.000 through 5.004.</dd> 
<dt>&quot;delimiters&quot;</dt> 
<dd>As an additional feature, $keep may be the keyword &quot;delimiters&quot; which causes the functions to preserve the delimiters in each string as tokens in the token lists, in addition to preserving quote and backslash characters.</dd>
</dl>
<p>shellwords() is written as a special case of quotewords(), and it does token parsing with whitespace as a delimiter-- similar to most Unix shells.</p> <h2>EXAMPLES</h2>
<p>The sample program:</p>

<pre>  use Text::ParseWords;
  @words = quotewords('\s+', 0, q{this   is &quot;a test&quot; of\ quotewords \&quot;for you});
  $i = 0;
  foreach (@words) {
      print &quot;$i: &lt;$_&gt;\n&quot;;
      $i++;
  }
</pre>
<p>produces:</p>

<pre>  0: &lt;this&gt;
  1: &lt;is&gt;
  2: &lt;a test&gt;
  3: &lt;of quotewords&gt;
  4: &lt;&quot;for&gt;
  5: &lt;you&gt;
</pre>
<p>demonstrating:</p>
<dl> 
<dt>0</dt> 
<dd>a simple word</dd> 
<dt>1</dt> 
<dd>multiple spaces are skipped because of our $delim</dd> 
<dt>2</dt> 
<dd>use of quotes to include a space in a word</dd> 
<dt>3</dt> 
<dd>use of a backslash to include a space in a word</dd> 
<dt>4</dt> 
<dd>use of a backslash to remove the special meaning of a double-quote</dd> 
<dt>5</dt> 
<dd>another simple word (note the lack of effect of the backslashed double-quote)</dd>
</dl>
<p>Replacing &quot;quotewords('\s+', 0, q{this is...})&quot; with &quot;shellwords(q{this is...})&quot; is a simpler way to accomplish the same thing.</p> <h2>SEE ALSO</h2>
<p>Text::CSV - for parsing CSV files</p> <h2>AUTHORS</h2>
<p>The original author is unknown, but presumably this evolved from &quot;shellwords.pl&quot; in Perl 4.</p>
<p>Much of the code for parse_line() (including the primary regexp) came from Joerk Behrends &lt;jbehrends@multimediaproduzenten.de&gt;.</p>
<p>Examples section and other documentation provided by John Heidemann &lt;johnh@ISI.EDU&gt;.</p>
<p>Hal Pomeranz &lt;pomeranz@netcom.com&gt; maintained this from 1994 through 1999, and did the first CPAN release.</p>
<p>Alexandr Ciornii &lt;alexchornyATgmail.com&gt; maintained this from 2008 to 2015.</p>
<p>Many other people have contributed, with special thanks due to Michael Schwern &lt;schwern@envirolink.org&gt; and Jeff Friedl &lt;jfriedl@yahoo-inc.com&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This library is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p>

---
title: "String::Util(3)"
name: "string-util"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-util/"
description: "String::Util – String processing utility functions"
---

<p>String::Util -- String processing utility functions</p> <h2>DESCRIPTION</h2>
<p><b>String::Util</b> provides a collection of small, handy functions for processing strings in various ways.</p> <h2>INSTALLATION</h2>
<pre>  cpanm String::Util
</pre> <h2>USAGE</h2>
<p>No functions are exported by default, they must be specified:</p>

<pre>  use String::Util qw(trim eqq contains)
</pre>
<p>alternately you can use &quot;:all&quot; to export <b>all</b> of the functions</p>

<pre>  use String::Util qw(:all)
</pre> <h2>FUNCTIONS</h2> <h3>collapse($string)</h3>
<p>collapse() collapses all whitespace in the string down to single spaces. Also removes all leading and trailing whitespace. Undefined input results in undefined output.</p>

<pre>  $var = collapse(&quot;  Hello     world!    &quot;); # &quot;Hello world!&quot;
</pre> <h3>hascontent($scalar), nocontent($scalar)</h3>
<p>hascontent() returns true if the given argument is defined and contains something besides whitespace.</p>
<p>An undefined value returns false. An empty string returns false. A value containing nothing but whitespace (spaces, tabs, carriage returns, newlines, backspace) returns false. A string containing any other characters (including zero) returns true.</p>
<p>nocontent() returns the negation of hascontent().</p>

<pre>  $var = hascontent(&quot;&quot;);  # False
  $var = hascontent(&quot; &quot;); # False
  $var = hascontent(&quot;a&quot;); # True
  $var = nocontent(&quot;&quot;);   # True
  $var = nocontent(&quot;a&quot;);  # False
</pre> <h3>trim($string), ltrim($string), rtrim($string)</h3>
<p>Returns the string with all leading and trailing whitespace removed.</p>

<pre>  $var = trim(&quot; my string  &quot;); # &quot;my string&quot;
</pre>
<p>ltrim() trims <b>leading</b> whitespace only.</p>
<p>rtrim() trims <b>trailing</b> whitespace only.</p> <h3>nospace($string)</h3>
<p>Removes <b>all</b> whitespace characters from the given string. This includes spaces between words.</p>

<pre>  $var = nospace(&quot;  Hello World!   &quot;); # &quot;HelloWorld!&quot;
</pre> <h3>htmlesc($string)</h3>
<p>Formats a string for literal output in HTML. An undefined value is returned as an empty string.</p>
<p><b>htmlesc()</b> is very similar to CGI.pm's escapeHTML. However, there are a few differences. <b>htmlesc()</b> changes an undefined value to an empty string, whereas <b>escapeHTML()</b> returns undefs as undefs.</p> <h3>jsquote($string)</h3>
<p>Escapes and quotes a string for use in JavaScript. Escapes single quotes and surrounds the string in single quotes. Returns the modified string.</p> <h3>unquote($string)</h3>
<p>If the given string starts and ends with quotes, removes them. Recognizes single quotes and double quotes. The value must begin and end with same type of quotes or nothing is done to the value. Undef input results in undef output. Some examples and what they return:</p>

<pre>  unquote(q|'Hendrix'|);   # Hendrix
  unquote(q|&quot;Hendrix&quot;|);   # Hendrix
  unquote(q|Hendrix|);     # Hendrix
  unquote(q|&quot;Hendrix'|);   # &quot;Hendrix'
  unquote(q|O'Sullivan|);  # O'Sullivan
</pre>
<p><b>option:</b> braces</p>
<p>If the braces option is true, surrounding braces such as [] and {} are also removed. Some examples:</p>

<pre>  unquote(q|[Janis]|, braces=&gt;1);  # Janis
  unquote(q|{Janis}|, braces=&gt;1);  # Janis
  unquote(q|(Janis)|, braces=&gt;1);  # Janis
</pre> <h3>repeat($string, $count)</h3>
<p>Returns the given string repeated the given number of times. The following command outputs &quot;Fred&quot; three times:</p>

<pre>  print repeat('Fred', 3), &quot;\n&quot;;
</pre>
<p>Note that repeat() was created a long time based on a misunderstanding of how the perl operator 'x' works. The following command using &quot;x&quot; would perform exactly the same as the above command.</p>

<pre>  print 'Fred' x 3, &quot;\n&quot;;
</pre>
<p>Use whichever you prefer.</p> <h3>eqq($scalar1, $scalar2)</h3>
<p>Returns true if the two given values are equal. Also returns true if both are &quot;undef&quot;. If only one is &quot;undef&quot;, or if they are both defined but different, returns false. Here are some examples and what they return.</p>

<pre>  $var = eqq('x', 'x');     # True
  $var = eqq('x', undef);   # False
  $var = eqq(undef, undef); # True
</pre> <h3>neqq($scalar1, $scalar2)</h3>
<p>The opposite of &quot;eqq&quot;, returns true if the two values are <b>not</b> the same. Here are some examples and what they return.</p>

<pre>  $var = neqq('x', 'x');     # False
  $var = neqq('x', undef);   # True
  $var = neqq(undef, undef); # False
</pre> <h3>ords($string)</h3>
<p>Returns the given string represented as the ascii value of each character.</p>

<pre>  $var = ords('Hendrix'); # {72}{101}{110}{100}{114}{105}{120}
</pre>
<p><b>options</b></p>
<ul> <li>convert_spaces=&gt;[true|false] <p>If convert_spaces is true (which is the default) then spaces are converted to their matching ord values. So, for example, this code:</p>  <pre>  $var = ords('a b', convert_spaces=&gt;1); # {97}{32}{98}
    </pre> <p>This code returns the same thing:</p>  <pre>  $var = ords('a b');                    # {97}{32}{98}
    </pre> <p>If convert_spaces is false, then spaces are just returned as spaces. So this code:</p>  <pre>  ords('a b', convert_spaces=&gt;0);        # {97} {98}
    </pre> </li> <li>alpha_nums <p>If the alpha_nums option is false, then characters 0-9, a-z, and A-Z are not converted. For example, this code:</p>  <pre>  $var = ords('a=b', alpha_nums=&gt;0); # a{61}b
    </pre> </li>
</ul> <h3>deords($string)</h3>
<p>Takes the output from ords() and returns the string that original created that output.</p>

<pre>  $var = deords('{72}{101}{110}{100}{114}{105}{120}'); # 'Hendrix'
</pre> <h3>contains($string, $substring)</h3>
<p>Checks if the string contains substring</p>

<pre>  $var = contains(&quot;Hello world&quot;, &quot;Hello&quot;);   # true
  $var = contains(&quot;Hello world&quot;, &quot;llo wor&quot;); # true
  $var = contains(&quot;Hello world&quot;, &quot;&quot;);        # true
  $var = contains(&quot;Hello world&quot;, &quot;QQQ&quot;);     # false
  $var = contains(undef, &quot;QQQ&quot;);             # false
  $var = contains(&quot;Hello world&quot;, undef);     # false
  # Also works with grep
  @arr = grep { contains(&quot;cat&quot;) } @input;
</pre> <h3>startswith($string, $substring)</h3>
<p>Checks if the string starts with the characters in substring</p>

<pre>  $var = startswith(&quot;Hello world&quot;, &quot;Hello&quot;); # true
  $var = startswith(&quot;Hello world&quot;, &quot;H&quot;);     # true
  $var = startswith(&quot;Hello world&quot;, &quot;&quot;);      # true
  $var = startswith(&quot;Hello world&quot;, &quot;Q&quot;);     # false
  $var = startswith(undef, &quot;Q&quot;);             # false
  $var = startswith(&quot;Hello world&quot;, undef);   # false
  # Also works with grep
  @arr = grep { startswith(&quot;X&quot;) } @input;
</pre> <h3>endswith($string, $substring)</h3>
<p>Checks if the string ends with the characters in substring</p>

<pre>  $var = endswith(&quot;Hello world&quot;, &quot;world&quot;);   # true
  $var = endswith(&quot;Hello world&quot;, &quot;d&quot;);       # true
  $var = endswith(&quot;Hello world&quot;, &quot;&quot;);        # true
  $var = endswith(&quot;Hello world&quot;, &quot;QQQ&quot;);     # false
  $var = endswith(undef, &quot;QQQ&quot;);             # false
  $var = endswith(&quot;Hello world&quot;, undef);     # false
  # Also works with grep
  @arr = grep { endswith(&quot;z&quot;) } @input;
</pre> <h3>crunchlines($string)</h3>
<p>Compacts contiguous newlines into single newlines. Whitespace between newlines is ignored, so that two newlines separated by whitespace is compacted down to a single newline.</p>

<pre>  $var = crunchlines(&quot;x\n\n\nx&quot;); # &quot;x\nx&quot;;
</pre> <h3>sanitize($string, $separator = &quot;_&quot;)</h3>
<p>Sanitize all non alpha-numeric characters in a string to underscores. This is useful to take a URL, or filename, or text description and know you can use it safely in a URL or a filename.</p>
<p><b>Note:</b> This will remove any trailing or leading '_' on the string</p>

<pre>  $var = sanitize(&quot;http://www.google.com/&quot;) # http_www_google_com
  $var = sanitize(&quot;foo_bar()&quot;;              # foo_bar
  $var = sanitize(&quot;/path/to/file.txt&quot;);     # path_to_file_txt
  $var = sanitize(&quot;Big yellow bird!&quot;, &quot;.&quot;); # Big.yellow.bird
</pre> <h3>file_get_contents($string, $boolean)</h3>
<p>Read an entire file from disk into a string. Returns undef if the file cannot be read for any reason. Can also return the file as an array of lines.</p>

<pre>  $str   = file_get_contents(&quot;/tmp/file.txt&quot;);    # Return a string
  @lines = file_get_contents(&quot;/tmp/file.txt&quot;, 1); # Return an array
</pre>
<p><b>Note:</b> If you opt to return an array, carriage returns and line feeds are removed from the end of each line.</p>
<p><b>Note:</b> File is read in <b>UTF-8</b> mode, unless $FGC_MODE is set to an appropriate encoding.</p> <h3>substr_count($haystack, $needle)</h3>
<p>Count the occurences of a substr inside of a larger string. Returns an integer value with the number of matches, or &quot;undef&quot; if the input is invalid.</p>

<pre>  my $cnt = substr_count(&quot;Perl is really rad&quot;, &quot;r&quot;); # 3
  my $num = substr_count(&quot;Perl is really rad&quot;, &quot;Q&quot;); # 0
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2012-2016 by Miko O'Sullivan. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. This software comes with <b>NO WARRANTY</b> of any kind.</p> <h2>AUTHORS</h2>
<p>Miko O'Sullivan &lt;miko@idocs.com&gt;</p>
<p>Scott Baker &lt;scott@perturb.org&gt;</p>

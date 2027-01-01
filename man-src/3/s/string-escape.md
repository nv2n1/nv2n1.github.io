---
title: "String::Escape(3)"
name: "string-escape"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-escape/"
description: "String::Escape – Backslash escapes, quoted phrase, word elision, etc."
---

<p>String::Escape – Backslash escapes, quoted phrase, word elision, etc.</p> <h2>SYNOPSIS</h2>
<p>This module provides a flexible calling interface to some frequently-performed string conversion functions, including applying and removing backslash escapes like \n and \t, wrapping and removing double-quotes, and truncating to fit within a desired length.</p><pre><code>  use String::Escape qw( printable unprintable );
  # Convert control, high-bit chars to \n or \xxx escapes
  $output = printable($value);
  # Convert escape sequences back to original chars
  $value = unprintable($input);
  use String::Escape qw( elide );
  # Shorten strings to fit, if necessary
  foreach (@_) { print elide( $_, 79 ) . "\n"; }
  use String::Escape qw( string2list list2string );
  # Pack and unpack simple lists by quoting each item
  $list = list2string( @list );
  @list = string2list( $list );
  use String::Escape qw( escape );
  # Defer selection of escaping routines until runtime
  $escape_name = $use_quotes ? 'qprintable' : 'printable';
  @escaped = escape($escape_name, @values);</code></pre><h2>INTERFACE</h2>
<p>All of the public functions described below are available as optional exports.</p>
<p>You can either import the specific functions you want, or import only the &quot;escape()&quot; function and pass it the names of the functions to invoke.</p> <h3>Quoting</h3>
<p>Each of these functions takes a single simple scalar argument and returns its escaped (or unescaped) equivalent.</p>
<dl> 
<dt>quote($value) : $escaped</dt> 
<dd>Add double quote characters to each end of the string.</dd> 
<dt>unquote($value) : $escaped</dt> 
<dd>If the string both begins and ends with double quote characters, they are removed, otherwise the string is returned unchanged.</dd> 
<dt>quote_non_words($value) : $escaped</dt> 
<dd>As above, but only quotes empty, punctuated, and multiword values; simple values consisting of alphanumerics without special characters are not quoted.</dd> 
<dt>singlequote($value) : $escaped</dt> 
<dd>Add single quote characters to each end of the string.</dd> 
<dt>unsinglequote($value) : $escaped</dt> 
<dd>If the string both begins and ends with single quote characters, they are removed, otherwise the string is returned unchanged.</dd>
</dl> <h3>Backslash Escaping Functions</h3>
<p>Each of these functions takes a single simple scalar argument and returns its escaped (or unescaped) equivalent.</p>
<p>These functions recognize common whitespace sequences &quot;\r&quot;, &quot;\n&quot;, and &quot;\t&quot;, as well as hex escapes &quot;\x4F&quot; and ocatal &quot;\020&quot;.</p>
<p>When escaping, alphanumeric characters and most punctuation is passed through unchanged; only the return, newline, tab, backslash, dollar, at sign and unprintable control and high-bit characters are escaped.</p>
<dl> 
<dt>backslash($value) : $escaped</dt> 
<dd>Converts special characters to their backslash-escaped equivalents.</dd> 
<dt>unbackslash($value) : $escaped</dt> 
<dd>Converts backslash escape sequences in a string back to their original characters.</dd> 
<dt>qqbackslash($value) : $escaped</dt> 
<dd>Converts special characters to their backslash-escaped equivalents and then wraps the results with double quotes.</dd> 
<dt>unqqbackslash($value) : $escaped</dt> 
<dd>Strips surrounding double quotes then converts backslash escape sequences back to their original characters.</dd>
</dl>
<p>Here are a few examples:</p>
<ul> <li>   <pre>  print backslash( &quot;\tNow is the time\nfor all good folks\n&quot; );
  \tNow is the time\nfor all good folks\n
    </pre> </li> <li>   <pre>  print unbackslash( '\\tNow is the time\\nfor all good folks\\n' );
        Now is the time
  for all good folks
    </pre> </li>
</ul> <h3>Legacy Backslash Functions</h3>
<p>In addition to the four functions listed above, there is a corresponding set which use a slightly different set of escape sequences.</p>
<p>These functions do not support as many escape sequences and use a non-standard format for hex escapes. In general, the above &quot;backslash()&quot; functions are recommended, while these functions are retained for legacy compatibility purposes.</p>
<dl> 
<dt>printable($value) : $escaped</dt> 
<dd>Converts return, newline, tab, backslash and unprintable characters to their backslash-escaped equivalents.</dd> 
<dt>unprintable($value) : $escaped</dt> 
<dd>Converts backslash escape sequences in a string back to their original value.</dd> 
<dt>qprintable($value) : $escaped</dt> 
<dd>Converts special characters to their backslash-escaped equivalents and then wraps the results with double quotes. <p>(Note that this is <i>not</i> MIME quoted-printable encoding.)</p> </dd> 
<dt>unqprintable($value) : $escaped</dt> 
<dd>Strips surrounding double quotes then converts backslash escape sequences back to their original value.</dd>
</dl> <h3>Other Backslash Functions</h3>
<p>In addition to the functions listed above, there is also one function that mirrors the behavior of Perl's built-in &quot;quotemeta()&quot; function.</p>
<dl> 
<dt>unquotemeta($value) : $escaped</dt> 
<dd>Strips out backslashes before any character.</dd>
</dl> <h3>Elision Function</h3>
<p>This function extracts the leading portion of a provided string and appends ellipsis if it's longer than the desired maximum excerpt length.</p>
<dl> 
<dt>elide($string) : $elided_string</dt> 
 
<dt>elide($string, $length) : $elided_string</dt> 
 
<dt>elide($string, $length, $word_boundary_strictness) : $elided_string</dt> 
 
<dt>elide($string, $length, $word_boundary_strictness, $elipses) : $elided_string</dt> 
<dd>Return a single-quoted, shortened version of the string, with ellipsis. <p>If the original string is shorter than $length, it is returned unchanged. At most $length characters are returned; if called with a single argument, $length defaults to $DefaultLength.</p> <p>Up to $word_boundary_strictness additional characters may be ommited in order to make the elided portion end on a word boundary; you can pass 0 to ignore word boundaries. If not provided, $word_boundary_strictness defaults to $DefaultStrictness.</p> </dd> 
<dt>$Elipses</dt> 
<dd>The string of characters used to indicate the end of the excerpt. Initialized to '...'.</dd> 
<dt>$DefaultLength</dt> 
<dd>The default target excerpt length, used when the elide function is called with a single argument. Initialized to 60.</dd> 
<dt>$DefaultStrictness</dt> 
<dd>The default word-boundary flexibility, used when the elide function is called without the third argument. Initialized to 10.</dd>
</dl>
<p>Here are a few examples:</p>
<dl> 
<dt>•</dt> 
<dd>   <pre>  $string = 'foo bar baz this that the other';
  print elide( $string, 12 );
  # foo bar...
  print elide( $string, 12, 0 );
  # foo bar b...
  print elide( $string, 100 );
  # foo bar baz this that the other
    </pre> </dd>
</dl> <h3><b>escape()</b></h3>
<p>These functions provide for the registration of string-escape specification names and corresponding functions, and then allow the invocation of one or several of these functions on one or several source string values.</p>
<dl> 
<dt>escape($escapes, $value) : $escaped_value</dt> 
 
<dt>escape($escapes, @values) : @escaped_values</dt> 
<dd>Returns an altered copy of the provided values by looking up the escapes string in a registry of string-modification functions. <p>If called in a scalar context, operates on the single value passed in; if called in a list contact, operates identically on each of the provided values.</p> <p>Space-separated compound specifications like 'quoted uppercase' are expanded to a list of functions to be applied in order.</p> <p>Valid escape specifications are:</p> </dd>
</dl> <dl> 
<dt>one of the keys defined in %Escapes</dt> 
<dd>The coresponding specification will be looked up and used.</dd> 
<dt>a sequence of names separated by whitespace,</dt> 
<dd>Each name will be looked up, and each of the associated functions will be applied successively, from left to right.</dd> 
<dt>a reference to a function</dt> 
<dd>The provided function will be called on with each value in turn.</dd> 
<dt>a reference to an array</dt> 
<dd>Each item in the array will be expanded as provided above.</dd>
</dl> <p>A fatal error will be generated if you pass an unsupported escape specification, or if the function is called with multiple values in a scalar context.</p> <dl> 
<dt><b>String::Escape::names()</b> : @defined_escapes</dt> 
<dd>Returns a list of defined escape specification strings.</dd> 
<dt>String::Escape::add( $escape_name, \&amp;escape_function );</dt> 
<dd>Add a new escape specification and corresponding function.</dd>
</dl>
<p>By default, all of the public functions described below are available as named escape commands, as well as the following built-in functions:</p>
<ul> <li>none: Return the string unchanged.</li> <li>uppercase: Calls the built-in uc function.</li> <li>lowercase: Calls the built-in lc function.</li> <li>initialcase: Calls the built-in lc and ucfirst functions.</li>
</ul>
<p>Here are a few examples:</p>
<ul> <li>&quot;print escape('qprintable', &quot;\tNow is the time\nfor all good folks\n&quot; );&quot;  <pre>  &quot;\tNow is the time\nfor all good folks\n&quot;
    </pre> </li> <li>&quot;print escape('uppercase qprintable', &quot;\tNow is the time\nfor all good folks\n&quot; );&quot;  <pre>  &quot;\tNOW IS THE TIME\nFOR ALL GOOD FOLKS\n&quot;
    </pre> </li> <li>&quot;print join '--', escape('printable', &quot;\tNow is the time\n&quot;, &quot;for all good folks\n&quot; );&quot;  <pre>  \tNow is the time\n--for all good folks\n
    </pre> </li> <li>You can add more escaping functions to the supported set by calling <b>add()</b>. <p>&quot;String::Escape::add( 'html', \&amp;HTML::Entities::encode_entities );&quot;</p> <p>&quot;print escape('html', &quot;AT&amp;T&quot; );&quot;</p>  <pre>  AT&amp;amp;T
    </pre> </li>
</ul> <h3>Space-separated Lists and Hashes</h3>
<dl> 
<dt>@words = string2list( $space_separated_phrases );</dt> 
<dd>Converts a space separated string of words and quoted phrases to an array;</dd> 
<dt>$space_sparated_string = list2string( @words );</dt> 
<dd>Joins an array of strings into a space separated string of words and quoted phrases;</dd> 
<dt>%hash = string2hash( $string );</dt> 
<dd>Converts a space separated string of equal-sign-associated key=value pairs into a simple hash.</dd> 
<dt>$string = hash2string( %hash );</dt> 
<dd>Converts a simple hash into a space separated string of equal-sign-associated key=value pairs.</dd> 
<dt>%hash = list2hash( @words );</dt> 
<dd>Converts an array of equal-sign-associated key=value strings into a simple hash.</dd> 
<dt>@words = hash2list( %hash );</dt> 
<dd>Converts a hash to an array of equal-sign-associated key=value strings.</dd>
</dl>
<p>Here are a few examples:</p>
<ul> <li>&quot;print list2string('hello', 'I move next march');&quot;  <pre>  hello &quot;I move next march&quot;
    </pre> </li> <li>&quot;@list = string2list('one &quot;second item&quot; 3 &quot;four\nlines\nof\ntext&quot;');&quot; <p>&quot;print $list[1];&quot;</p>  <pre>  second item
    </pre> </li> <li>&quot;print hash2string( 'foo' =&gt; 'Animal Cities', 'bar' =&gt; 'Cheap' );&quot;  <pre>  foo=&quot;Animal Cities&quot; bar=Cheap
    </pre> </li> <li>&quot;%hash = string2hash('key=value &quot;undefined key&quot; words=&quot;the cat in the hat&quot;');&quot; <p>&quot;print $hash{'words'};&quot;</p>  <pre>  the cat in the hat
    </pre> <p>&quot;print exists $hash{'undefined_key'} and ! defined $hash{'undefined_key'};&quot;</p>  <pre>  1
    </pre> </li>
</ul> <h2>SEE ALSO</h2>
<p>Numerous modules provide collections of string escaping functions for specific contexts.</p>
<p>The string2list function is similar to to the quotewords function in the standard distribution; see Text::ParseWords.</p>
<p>Use other packages to stringify more complex data structures; see Storable, Data::Dumper, or other similar package.</p> <h2>BUGS</h2>
<p>The following issues or changes are under consideration for future releases:</p>
<ul> <li>Does this problem with the \r character only show up on Windows? (And is it, in fact, a feature rather than a bug?)  <pre>  http://rt.cpan.org/Public/Bug/Display.html?id=19766
    </pre> </li> <li>Consider changes to word parsing in string2list: Perhaps use \b word-boundary test in elide's regular expression rather than \s|\Z? Perhaps quotes embedded in a word (eg: a@&quot;!a) shouldn't cause phrase breaks?</li> <li>Check for possible problems in the use of printable escaping functions and list2hash. For example, are the encoded strings for hashes with high-bit characters in their keys properly unquoted and unescaped?</li> <li>We should allow escape specifications to contain = signs and optional arguments, so that users can request certain string lengths with &quot;escape(&quot;lowercase elide=20 quoted&quot;, @_&quot;.</li>
</ul> <h2>VERSION</h2>
<p>This is version 2010.002.</p> <h2>INSTALLATION</h2>
<p>This package should run on any standard Perl 5 installation.</p>
<p>To install this package, download the distribution from a CPAN mirror, unpack the archive file, and execute the standard &quot;perl Makefile.PL&quot;, &quot;make test&quot;, &quot;make install&quot; sequence or your local equivalent.</p> <h2>SUPPORT</h2>
<p>Once installed, this module's documentation is available as a manual page via &quot;perldoc String::Escape&quot; or on CPAN sites such as &quot;http://search.cpan.org/dist/String-Escape&quot;.</p>
<p>If you have questions or feedback about this module, please feel free to contact the author at the address shown below. Although there is no formal support program, I do attempt to answer email promptly. Bug reports that contain a failing test case are greatly appreciated, and suggested patches will be promptly considered for inclusion in future releases.</p>
<p>You can report bugs and request features via the CPAN web tracking system at &quot;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=String-Escape&quot; or by sending mail to &quot;bug-string-escape at rt.cpan.org&quot;.</p>
<p>If you've found this module useful or have feedback about your experience with it, consider sharing your opinion with other Perl users by posting your comment to CPAN's ratings system (&quot;http://cpanratings.perl.org/rate/?distribution=String-Escape&quot;).</p>
<p>For more general discussion, you may wish to post a message on PerlMonks (&quot;http://perlmonks.org/?node=Seekers%20of%20Perl%20Wisdom&quot;) or on the comp.lang.perl.misc newsgroup (&quot;http://groups.google.com/group/comp.lang.perl.misc/topics&quot;).</p> <h2>AUTHOR</h2>
<p>Matthew Simon Cavalletto, &quot;&lt;simonm at cavalletto.org&gt;&quot;</p>
<p>Initial versions developed at Evolution Online Systems with Eleanor J. Evans and Jeremy G. Bishop.</p> <h2>LICENSE</h2>
<p>Copyright 2010, 2002 Matthew Simon Cavalletto.</p>
<p>Portions copyright 1996, 1997, 1998, 2001 Evolution Online Systems, Inc.</p>
<p>You may use, modify, and distribute this software under the same terms as Perl.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>

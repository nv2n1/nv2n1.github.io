---
title: "Regexp::Wildcards(3)"
name: "regexp-wildcards"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-wildcards/"
description: "Regexp::Wildcards – Converts wildcard expressions to Perl regular expressions."
---

<p>Regexp::Wildcards – Converts wildcard expressions to Perl regular expressions.</p> <h2>VERSION</h2>
<p>Version 1.05</p> <h2>SYNOPSIS</h2>
<pre><code>    use Regexp::Wildcards;
    my $rw = Regexp::Wildcards-&gt;new(type =&gt; 'unix');
    my $re;
    $re = $rw-&gt;convert('a{b?,c}*');          # Do it Unix shell style.
    $re = $rw-&gt;convert('a?,b*',   'win32');  # Do it Windows shell style.
    $re = $rw-&gt;convert('*{x,y}?', 'jokers'); # Process the jokers and
                                             # escape the rest.
    $re = $rw-&gt;convert('%a_c%',   'sql');    # Turn SQL wildcards into
                                             # regexps.
    $rw = Regexp::Wildcards-&gt;new(
     do      =&gt; [ qw&lt;jokers brackets&gt; ], # Do jokers and brackets.
     capture =&gt; [ qw&lt;any greedy&gt; ],      # Capture *'s greedily.
    );
    $rw-&gt;do(add =&gt; 'groups');            # Don't escape groups.
    $rw-&gt;capture(rem =&gt; [ qw&lt;greedy&gt; ]); # Actually we want non-greedy
                                         # matches.
    $re = $rw-&gt;convert('*a{,(b)?}?c*');  # '(.*?)a(?:|(b).).c(.*?)'
    $rw-&gt;capture();                      # No more captures.</code></pre><h2>DESCRIPTION</h2>
<p>In many situations, users may want to specify patterns to match but don't need the full power of regexps. Wildcards make one of those sets of simplified rules. This module converts wildcard expressions to Perl regular expressions, so that you can use them for matching.</p>
<p>It handles the &quot;*&quot; and &quot;?&quot; wildcards, as well as Unix bracketed alternatives &quot;{,}&quot;, but also &quot;%&quot; and &quot;_&quot; SQL wildcards. If required, it can also keep original &quot;(...)&quot; groups or &quot;^&quot; and &quot;$&quot; anchors. Backslash (&quot;\&quot;) is used as an escape character.</p>
<p>Typesets that mimic the behaviour of Windows and Unix shells are also provided.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<pre>    my $rw = Regexp::Wildcards-&gt;new(do =&gt; $what, capture =&gt; $capture);
    my $rw = Regexp::Wildcards-&gt;new(type =&gt; $type, capture =&gt; $capture);
</pre>
<p>Constructs a new Regexp::Wildcard object.</p>
<p>&quot;do&quot; lists all features that should be enabled when converting wildcards to regexps. Refer to &quot;do&quot; for details on what can be passed in $what.</p>
<p>The &quot;type&quot; specifies a predefined set of &quot;do&quot; features to use. See &quot;type&quot; for details on which types are valid. The &quot;do&quot; option overrides &quot;type&quot;.</p>
<p>&quot;capture&quot; lists which atoms should be capturing. Refer to &quot;capture&quot; for more details.</p> <h3>&quot;do&quot;</h3>
<pre>    $rw-&gt;do($what);
    $rw-&gt;do(set =&gt; $c1);
    $rw-&gt;do(add =&gt; $c2);
    $rw-&gt;do(rem =&gt; $c3);
</pre>
<p>Specifies the list of metacharacters to convert or to prevent for escaping. They fit into six classes :</p>
<ul> <li>'jokers' <p>Converts &quot;?&quot; to &quot;.&quot; and &quot;*&quot; to &quot;.*&quot;.</p>  <pre>    'a**\\*b??\\?c' ==&gt; 'a.*\\*b..\\?c'
    </pre> </li> <li>'sql' <p>Converts &quot;_&quot; to &quot;.&quot; and &quot;%&quot; to &quot;.*&quot;.</p>  <pre>    'a%%\\%b__\\_c' ==&gt; 'a.*\\%b..\\_c'
    </pre> </li> <li>'commas' <p>Converts all &quot;,&quot; to &quot;|&quot; and puts the complete resulting regular expression inside &quot;(?: ... )&quot;.</p>  <pre>    'a,b{c,d},e' ==&gt; '(?:a|b\\{c|d\\}|e)'
    </pre> </li> <li>'brackets' <p>Converts all matching &quot;{ ... , ... }&quot; brackets to &quot;(?: ... | ... )&quot; alternations. If some brackets are unbalanced, it tries to substitute as many of them as possible, and then escape the remaining unmatched &quot;{&quot; and &quot;}&quot;. Commas outside of any bracket-delimited block are also escaped.</p>  <pre>    'a,b{c,d},e'    ==&gt; 'a\\,b(?:c|d)\\,e'
    '{a\\{b,c}d,e}' ==&gt; '(?:a\\{b|c)d\\,e\\}'
    '{a{b,c\\}d,e}' ==&gt; '\\{a\\{b\\,c\\}d\\,e\\}'
    </pre> </li> <li>'groups' <p>Keeps the parenthesis &quot;( ... )&quot; of the original string without escaping them. Currently, no check is done to ensure that the parenthesis are matching.</p>  <pre>    'a(b(c))d\\(\\)' ==&gt; (no change)
    </pre> </li> <li>'anchors' <p>Prevents the <i>beginning-of-line</i> &quot;^&quot; and <i>end-of-line</i> &quot;$&quot; anchors to be escaped. Since &quot;[...]&quot; character class are currently escaped, a &quot;^&quot; will always be interpreted as <i>beginning-of-line</i>.</p>  <pre>    'a^b$c' ==&gt; (no change)
    </pre> </li>
</ul>
<p>Each $c can be any of :</p>
<ul> <li>A hash reference, with wanted metacharacter group names (described above) as keys and booleans as values ;</li> <li>An array reference containing the list of wanted metacharacter classes ;</li> <li>A plain scalar, when only one group is required.</li>
</ul>
<p>When &quot;set&quot; is present, the classes given as its value replace the current object options. Then the &quot;add&quot; classes are added, and the &quot;rem&quot; classes removed.</p>
<p>Passing a sole scalar $what is equivalent as passing &quot;set =&gt; $what&quot;. No argument means &quot;set =&gt; [ ]&quot;.</p>

<pre>    $rw-&gt;do(set =&gt; 'jokers');           # Only translate jokers.
    $rw-&gt;do('jokers');                  # Same.
    $rw-&gt;do(add =&gt; [ qw&lt;sql commas&gt; ]); # Translate also SQL and commas.
    $rw-&gt;do(rem =&gt; 'jokers');           # Specifying both 'sql' and
                                        # 'jokers' is useless.
    $rw-&gt;do();                          # Translate nothing.
</pre>
<p>The &quot;do&quot; method returns the Regexp::Wildcards object.</p> <h3>&quot;type&quot;</h3>
<pre>    $rw-&gt;type($type);
</pre>
<p>Notifies to convert the metacharacters that corresponds to the predefined type $type. $type can be any of :</p>
<ul> <li>'jokers', 'sql', 'commas', 'brackets' <p>Singleton types that enable the corresponding &quot;do&quot; classes.</p> </li> <li>'unix' <p>Covers typical Unix shell globbing features (effectively 'jokers' and 'brackets').</p> </li> <li>$^O values for common Unix systems <p>Wrap to 'unix' (see perlport for the list).</p> </li> <li>&quot;undef&quot; <p>Defaults to 'unix'.</p> </li> <li>'win32' <p>Covers typical Windows shell globbing features (effectively 'jokers' and 'commas').</p> </li> <li>'dos', 'os2', 'MSWin32', 'cygwin' <p>Wrap to 'win32'.</p> </li>
</ul>
<p>In particular, you can usually pass $^O as the $type and get the corresponding shell behaviour.</p>

<pre>    $rw-&gt;type('win32'); # Set type to win32.
    $rw-&gt;type($^O);     # Set type to unix on Unices and win32 on Windows
    $rw-&gt;type();        # Set type to unix.
</pre>
<p>The &quot;type&quot; method returns the Regexp::Wildcards object.</p> <h3>&quot;capture&quot;</h3>
<pre>    $rw-&gt;capture($captures);
    $rw-&gt;capture(set =&gt; $c1);
    $rw-&gt;capture(add =&gt; $c2);
    $rw-&gt;capture(rem =&gt; $c3);
</pre>
<p>Specifies the list of atoms to capture. This method works like &quot;do&quot;, except that the classes are different :</p>
<ul> <li>'single' <p>Captures all unescaped <i>&quot;exactly one&quot;</i> metacharacters, i.e. &quot;?&quot; for wildcards or &quot;_&quot; for SQL.</p>  <pre>    'a???b\\??' ==&gt; 'a(.)(.)(.)b\\?(.)'
    'a___b\\__' ==&gt; 'a(.)(.)(.)b\\_(.)'
    </pre> </li> <li>'any' <p>Captures all unescaped <i>&quot;any&quot;</i> metacharacters, i.e. &quot;*&quot; for wildcards or &quot;%&quot; for SQL.</p>  <pre>    'a***b\\**' ==&gt; 'a(.*)b\\*(.*)'
    'a%%%b\\%%' ==&gt; 'a(.*)b\\%(.*)'
    </pre> </li> <li>'greedy' <p>When used in conjunction with 'any', it makes the 'any' captures greedy (by default they are not).</p>  <pre>    'a***b\\**' ==&gt; 'a(.*?)b\\*(.*?)'
    'a%%%b\\%%' ==&gt; 'a(.*?)b\\%(.*?)'
    </pre> </li> <li>'brackets' <p>Capture matching &quot;{ ... , ... }&quot; alternations.</p>  <pre>    'a{b\\},\\{c}' ==&gt; 'a(b\\}|\\{c)'
    </pre> </li>
</ul>

<pre>    $rw-&gt;capture(set =&gt; 'single');           # Only capture &quot;exactly one&quot;
                                             # metacharacters.
    $rw-&gt;capture('single');                  # Same.
    $rw-&gt;capture(add =&gt; [ qw&lt;any greedy&gt; ]); # Also greedily capture
                                             # &quot;any&quot; metacharacters.
    $rw-&gt;capture(rem =&gt; 'greedy');           # No more greed please.
    $rw-&gt;capture();                          # Capture nothing.
</pre>
<p>The &quot;capture&quot; method returns the Regexp::Wildcards object.</p> <h3>&quot;convert&quot;</h3>
<pre>    my $rx = $rw-&gt;convert($wc);
    my $rx = $rw-&gt;convert($wc, $type);
</pre>
<p>Converts the wildcard expression $wc into a regular expression according to the options stored into the Regexp::Wildcards object, or to $type if it's supplied. It successively escapes all unprotected regexp special characters that doesn't hold any meaning for wildcards, then replace 'jokers', 'sql' and 'commas' or 'brackets' (depending on the &quot;do&quot; or &quot;type&quot; options), all of this by applying the 'capture' rules specified in the constructor or by &quot;capture&quot;.</p> <h2>EXPORT</h2>
<p>An object module shouldn't export any function, and so does this one.</p> <h2>DEPENDENCIES</h2>
<p>Carp (core module since perl 5), Scalar::Util, Text::Balanced (since 5.7.3).</p> <h2>CAVEATS</h2>
<p>This module does not implement the strange behaviours of Windows shell that result from the special handling of the three last characters (for the file extension). For example, Windows XP shell matches *a like &quot;.*a&quot;, &quot;*a?&quot; like &quot;.*a.?&quot;, &quot;*a??&quot; like &quot;.*a.{0,2}&quot; and so on.</p> <h2>SEE ALSO</h2>
<p>Text::Glob.</p> <h2>AUTHOR</h2>
<p>Vincent Pit, &quot;&lt;perl at profvince.com&gt;&quot;, &lt;http://www.profvince.com&gt;.</p>
<p>You can contact me by mail or on &quot;irc.perl.org&quot; (vincent).</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-regexp-wildcards at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Regexp-Wildcards&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Regexp::Wildcards
</pre>
<p>Tests code coverage report is available at &lt;http://www.profvince.com/perl/cover/Regexp-Wildcards&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007,2008,2009,2013 Vincent Pit, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

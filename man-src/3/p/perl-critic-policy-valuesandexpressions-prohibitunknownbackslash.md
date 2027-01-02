---
title: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitUnknownBackslash(3)"
name: "perl-critic-policy-valuesandexpressions-prohibitunknownbackslash"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-valuesandexpressions-prohibitunknownbackslash/"
description: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitUnknownBackslash – don't use undefined backslash forms"
---

<p>Perl::Critic::Policy::ValuesAndExpressions::ProhibitUnknownBackslash – don't use undefined backslash forms</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It checks for unknown backslash escapes like</p>

<pre>    print &quot;\*.c&quot;;      # bad
</pre>
<p>This is harmless, assuming the intention is a literal &quot;*&quot; (which it becomes), but unnecessary, and on that basis this policy is under the &quot;cosmetic&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic). Sometimes it can be a misunderstanding or a typo though, for instance a backslashed newline is a newline, but perhaps you thought it meant a continuation.</p>

<pre>    print &quot;this\       # bad
    is a newline&quot;;
</pre>
<p>Perl already warns about unknown escaped alphanumerics like &quot;\v&quot; under &quot;perl -w&quot; or &quot;use warnings&quot; (see &quot;Unrecognized escape \%c passed through&quot; in perldiag).</p>

<pre>    print &quot;\v&quot;;        # bad, and provokes Perl warning
</pre>
<p>This policy extends to report on any unknown escape, with options below to vary the strictness and to check single-quote strings too if desired.</p> <h3>Control Characters \c</h3>
<p>Control characters &quot;\cX&quot; are checked and only the conventional A-Z a-z @ [ \ ] ^ _ ? are considered known.</p>

<pre>    print &quot;\c*&quot;;       # bad
</pre>
<p>Perl accepts any &quot;\c&quot; and does an upcase xor 0x40, so &quot;\c*&quot; is letter &quot;j&quot;, at least on an ASCII system. But that's obscure and likely to be a mistake.</p>
<p>For reference, &quot;\c\&quot; is the ASCII FS &quot;file separator&quot; and the second backslash is not an escape, except for a closing quote character, which it does escape (Perl scans for unescaped closing quote first). Thus,</p>

<pre>    print &quot; \c\  &quot;;     # ok, control-\ FS
    print &quot; \c\&quot; &quot;;     # bad, control-&quot; is unknown
    print qq[ \c\]  ];  # ok, control-] GS
</pre> <h3>Ending Interpolation</h3>
<p>A backslashed &quot;:&quot;, &quot;[&quot;, &quot;{&quot;, &quot;-&quot; is allowed after an interpolated variable or element, since the backslash stops interpolation at that point.</p>

<pre>    print &quot;$foo\::bar&quot;;    # ok, $foo
    print &quot;@foo\::&quot;;       # ok, @foo
    print &quot;$foo[0]\[1]&quot;;   # ok, is $foo[0]
    print &quot;$esc\[1m&quot;;      # ok
    print &quot;$foo\{k}&quot;;      # ok
    print &quot;$foo\{k}&quot;;      # ok
    print &quot;$foo{k}\[0]&quot;;   # ok, is $foo{k}
    print &quot;@foo\{1,2}&quot;;    # ok, is @foo
    print &quot;$foo\-&gt;[0]&quot;;    # ok, is $foo
    print &quot;$foo\-&gt;{zz}&quot;;   # ok
</pre>
<p>A single backslash like &quot;\::&quot; is enough for the colon case, but backslashing the second too as &quot;\:\:&quot; is quite common and is allowed.</p>

<pre>    print &quot;$#foo\:\:bar&quot;;  # ok
</pre>
<p>Only an array or hash &quot;-&gt;[]&quot; or &quot;-&gt;{}&quot; need &quot;\-&quot; to stop interpolation. Other cases such as an apparent method call or arrowed coderef call don't interpolate and the backslash is treated as unknown since unnecessary.</p>

<pre>    print &quot;$coderef\-&gt;(123)&quot;;        # bad, unnecessary
    print &quot;Usage: $class\-&gt;foo()&quot;;   # bad, unnecessary
</pre>
<p>For reference, the alternative in all the above is to write &quot;{}&quot; braces around the variable or element to delimit from anything following. Doing so may be clearer than backslashing,</p>

<pre>    print &quot;${foo}::bar&quot;;    # alternatives
    print &quot;@{foo}::bar&quot;;
    print &quot;$#{foo}th&quot;;
    print &quot;${foo[0]}[1]&quot;;   # array element $foo[0]
</pre>
<p>The full horror story of backslashing interpolations can be found in &quot;Gory details of parsing quoted constructs&quot; in perlop.</p> <h3>Octal Wide Chars</h3>
<p>Octal escapes &quot;\400&quot; to &quot;\777&quot; for wide chars 256 to 511 are new in Perl 5.6. They're considered unknown in 5.005 and earlier (where they end up chopped to 8-bits 0 to 255). If there's no &quot;use&quot; etc Perl version then it's presumed a high octal is intentional and is allowed.</p>

<pre>    print &quot;\400&quot;;    # ok
    use 5.006;
    print &quot;\777&quot;;    # ok
    use 5.005;
    print &quot;\777&quot;;    # bad in 5.005 and earlier
</pre> <h3>Fold Case</h3>
<p>The &quot;\F&quot; fold case escape (equivalent to built-in function fc()) is new in Perl 5.16. It's considered unknown in earlier versions (and it provokes a warning when run there).</p>

<pre>    use 5.016;
    print &quot;\Fxyz&quot;;   # ok
    use 5.010;
    print &quot;\Fxyz&quot;;   # bad prior to 5.16
</pre>
<p>The &quot;foldcase&quot; option (&quot;CONFIGURATION&quot; below) can be set to &quot;allow&quot; to always allow &quot;\F&quot;, as for instance if you always have Perl 5.16 up but without declaring that in a &quot;use&quot; statement.</p> <h3>Named Chars</h3>
<p>Named chars &quot;\N{SOME THING}&quot; are added by charnames, new in Perl 5.6. In Perl 5.16 up, that module is automatically loaded when &quot;\N&quot; is used. &quot;\N&quot; is considered known either when &quot;use 5.016&quot; or higher,</p>

<pre>    use 5.016;
    print &quot;\N{EQUALS SIGN}&quot;;   # ok with 5.16 automatic charnames
</pre>
<p>or when &quot;use charnames&quot; is in the lexical scope,</p>

<pre>    { use charnames ':full';
      print &quot;\N{APOSTROPHE}&quot;;  # ok
    }
    print &quot;\N{COLON}&quot;;         # bad, no charnames in lexical scope
</pre>
<p>In Perl 5.6 through 5.14, a &quot;\N&quot; without &quot;charnames&quot; is a compile error so would be seen in those versions immediately anyway.</p>
<p>There's no check of the character name appearing in &quot;\N&quot;. &quot;charnames&quot; gives an error for unknown names.</p>
<p>The &quot;charnames&quot; option (&quot;CONFIGURATION&quot; below) can be set to &quot;allow&quot; to always allow named characters, as for instance if you always have Perl 5.16 up but without declaring that in a &quot;use&quot; statement.</p>
<p>The &quot;charnames&quot; option can be &quot;disallow&quot; to always disallow named characters. This is a blanket prohibition rather than an UnknownBackslash as such, but is opposite of the allow option. Disallowing can be a matter of personal preference or perhaps aim to save a little memory or startup time.</p> <h3>Other Notes</h3>
<p>In the violation messages, a non-ascii or non-graphical escaped char is shown as hex like &quot;\{0x263A}&quot;, to ensure the message is printable and unambiguous.</p>
<p>Interpolated $foo or &quot;@{expr}&quot; variables and expressions are parsed like Perl does, so backslashes for refs within interpolation are fine, in particular tricks like &quot;${\scalar ...}&quot; (see &quot;How do I expand function calls in a string?&quot; in perlfaq4).</p>

<pre>    print &quot;this ${\(some()+thing())}&quot;;   # ok
</pre> <h3>Disabling</h3>
<p>As always, if you're not interested in any of this then you can disable &quot;ProhibitUnknownBackslash&quot; from your <i>.perlcriticrc</i> in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-ValuesAndExpressions::ProhibitUnknownBackslash]
</pre> <h2>CONFIGURATION</h2>
<dl> 
<dt>&quot;double&quot; (string, default &quot;all&quot;)</dt> 
 
<dt>&quot;heredoc&quot; (string, default &quot;all&quot;)</dt> 
<dd>&quot;double&quot; applies to double-quote strings &quot;&quot;, &quot;qq{}&quot;, &quot;qx{}&quot;, etc. &quot;heredoc&quot; applies to interpolated here-documents &quot;&lt;&lt;HERE&quot; etc. The possible values are  <pre>    none       don't report anything
    alnum      report unknown alphanumerics, like Perl's warning
    quotemeta  report anything quotemeta() doesn't escape
    all        report all unknowns
    </pre> <p>&quot;alnum&quot; does no more than compiling with &quot;perl -w&quot;, but might be good for checking code you don't want to run.</p> <p>&quot;quotemeta&quot; reports escapes not produced by quotemeta(). For example, &quot;quotemeta&quot; doesn't escape an underscore &quot;_&quot;, so &quot;\_&quot; is reported. But &quot;quotemeta&quot; does escape &quot;*&quot;, so &quot;\*&quot; is allowed. The effect is to prohibit a few more escapes than &quot;alnum&quot;. One use is to check code generated by other code where you've used &quot;quotemeta&quot; to produce double-quoted strings and thus may have escaping which is unnecessary but works fine.</p> </dd> 
<dt>&quot;single&quot; (string, default &quot;none&quot;)</dt> 
<dd>&quot;single&quot; applies to single-quote strings '', &quot;q{}&quot;, &quot;qx''&quot;, etc. The possible values are as above, though only &quot;all&quot; or &quot;none&quot; make much sense.  <pre>    none       don't report anything
    all        report all unknowns
    </pre> <p>The default is &quot;none&quot; because literal backslashes in single-quotes are usually both what you want and quite convenient. Setting &quot;all&quot; effectively means you must write backslashes as &quot;\\&quot;.</p>  <pre>    print 'c:\my\msdos\filename';     # bad under &quot;single=all&quot;
    print 'c:\\my\\msdos\\filename';  # ok
    </pre> <p>Doubled backslashing like this is correct, and can emphasize that you really did want a backslash, but it's tedious and not easy on the eye and so left only as an option.</p> <p>For reference, single-quote here-documents &quot;&lt;&lt;'HERE'&quot; don't have any backslash escapes and so are not considered by this policy. &quot;qx{}&quot; command backticks are double-quote but &quot;qx''&quot; is single-quote. They're treated per the corresponding &quot;single&quot; or &quot;double&quot; option.</p> </dd> 
<dt>&quot;foldcase&quot; (string, default &quot;version&quot;)</dt> 
<dd>Whether to treat the fold case escape &quot;\F&quot; in double-quote strings as known or unknown,  <pre>    version    known if use 5.016
    allow      always allow
    disallow   always disallow
    </pre> </dd> 
<dt>&quot;charnames&quot; (string, default &quot;version&quot;)</dt> 
<dd>Whether to treat named characters &quot;\N{}&quot; in double-quote strings as known or unknown,  <pre>    version    known if use charnames or use 5.016
    allow      always allow
    disallow   always disallow
    </pre> </dd>
</dl> <h2>BUGS</h2>
<p>Interpolations in double-quote strings are found by some code here in &quot;ProhibitUnknownBackslash&quot; (re-parse the string content as Perl code starting from the &quot;$&quot; or &quot;@&quot;). If this fails for some reason then a warning is given and the rest of the string is unchecked. In the future would like PPI to parse interpolations, for the benefit of string chopping like here or checking of code in an interpolation.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic</p>
<p>&quot;Quote and Quote-like Operators&quot; in perlop</p> <h2>HOME PAGE</h2>
<p>http://user42.tuxfamily.org/perl-critic-pulp/index.html</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021, 2025 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses&gt;.</p>

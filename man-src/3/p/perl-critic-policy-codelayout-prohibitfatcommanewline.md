---
title: "Perl::Critic::Policy::CodeLayout::ProhibitFatCommaNewline(3)"
name: "perl-critic-policy-codelayout-prohibitfatcommanewline"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-codelayout-prohibitfatcommanewline/"
description: "Perl::Critic::Policy::CodeLayout::ProhibitFatCommaNewline – keep a fat comma on the same line as its quoted word"
---

<p>Perl::Critic::Policy::CodeLayout::ProhibitFatCommaNewline – keep a fat comma on the same line as its quoted word</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It reports a newline between a fat comma and preceding bareword for Perl builtins,</p>

<pre>    my %h = (caller         # bad, builtin called as a function
             =&gt; 'abc');
</pre>
<p>And for all words when targeting Perl 5.6 and earlier,</p>

<pre>    use 5.006;
    my %h = (foo            # bad, all words in perl 5.6 and earlier
             =&gt; 'def');
</pre>
<p>When there's a newline between the word and the fat comma like this the word executes as a function call (builtins always, and also user defined in Perl 5.6 and earlier), giving its return value rather than a word string.</p>
<p>Such a return value is probably not what was intended and on that basis this policy is under the &quot;bugs&quot; theme and medium severity (see &quot;POLICY THEMES&quot; in Perl::Critic).</p> <h3>Builtins</h3>
<p>Perl builtin functions with a newline always execute and give their return value rather than a the quoted word.</p>

<pre>    my %h = (print          # bad, builtin print() executes
             =&gt; &quot;abc&quot;);
    # %h is key &quot;1&quot; value &quot;abc&quot;
</pre>
<p>The builtin is called with no arguments and that might provoke a warning from some, but others like &quot;print&quot; will quietly run.</p>
<p>Dashed builtin names such as &quot;-print&quot; are also function calls, with a negate operator.</p>

<pre>    my %h = (-print       # bad, print() call and negate
             =&gt; &quot;123&quot;);
    # h is key &quot;-1&quot; value &quot;123&quot;
</pre>
<p>For the purposes of this policy the builtins are is_perl_builtin() from Perl::Critic::Utils. It's possible this is more builtins than the particular Perl in use, but guarding against all will help if going to a newer Perl in the future.</p> <h3>Non-Builtins</h3>
<p>In Perl 5.6 and earlier all words &quot;foo&quot; execute as a function call when there's a newline before the fat comma.</p>

<pre>    sub foo {
      return 123
    }
    my %h = (foo
             =&gt; &quot;def&quot;);
    # in Perl 5.6 and earlier %h is key &quot;123&quot; value &quot;def&quot;
</pre>
<p>Under &quot;use strict&quot; an error is thrown if no such function, in the usual way. A word builtin is a function call if it exists (with a warning about being interpreted that way), or a bareword if not.</p>
<p>This policy prohibits all words with newline before fat comma when targeting Perl 5.6 or earlier. This means either an explicit &quot;use 5.006&quot; or smaller, or no such minimum &quot;use&quot; at all.</p>
<p>One subtle way an executing word with newline before fat comma can go undetected (in 5.6 and earlier still) is an accidental redefinition of a constant,</p>

<pre>    use constant FOO =&gt; &quot;blah&quot;;
    use constant FOO
      =&gt; &quot;some value&quot;;
    # makes a constant subr called blah (in Perl 5.6)
</pre>
<p>&quot;constant.pm&quot; might reject some return values from FOO(), eg. a number, but a string like &quot;blah&quot; here quietly expands and creates a constant blah().</p>
<p>The difference between Perl 5.6 and later Perl is that in 5.6 the parser only looked as far as a newline for a possible quoting &quot;=&gt;&quot; fat comma. In Perl 5.8 and later for non-builtins the lookahead continues beyond any newlines and comments. For Perl builtins the behaviour is the same, in all versions the lookahead stops at the newline.</p> <h3>Avoiding Problems</h3>
<p>Putting the fat comma on the same line as the word ensures it quotes in all cases.</p>

<pre>    my %h = (-print =&gt;    # ok, fat comma on same line quotes
             &quot;123&quot;);
</pre>
<p>If for layout purposes you do want a newline then the suggestion is to give a string or perhaps a parenthesized expression since that doesn't rely on the &quot;=&gt;&quot; fat comma quoting. A fat comma can still emphasize a key/value pair.</p>

<pre>    my %h = ('print'      # ok, string
             =&gt;
             123);
</pre>
<p>Alternately if instead a function call is really what's intended (builtin or otherwise) then parens can be used in the normal way to ensure it's a call (as per perltrap the rule being &quot;if it looks like a function, it is a function&quot;).</p>

<pre>    my %h = (foo()        # ok, function call
             =&gt;
             123);
</pre> <h3>Disabling</h3>
<p>As always if you don't care about this then you can disable &quot;ProhibitFatCommaNewline&quot; from your <i>.perlcriticrc</i> in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-CodeLayout::ProhibitFatCommaNewline]
</pre> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic, perlop</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/perl-critic-pulp/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>

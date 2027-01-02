---
title: "Marpa::R2::Scanless(3)"
name: "marpa-r2-scanless"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marpa-r2-scanless/"
description: "Marpa::R2::Scanless – Scanless interface"
---

<p>Marpa::R2::Scanless - Scanless interface</p> <h2>Synopsis</h2>
<pre><code>    use Marpa::R2;
    my $grammar = Marpa::R2::Scanless::G-&gt;new(
        {   bless_package =&gt; 'My_Nodes',
            source        =&gt; \(&lt;&lt;'END_OF_SOURCE'),
    :default ::= action =&gt; [values] bless =&gt; ::lhs
    lexeme default = action =&gt; [ start, length, value ]
        bless =&gt; ::name latm =&gt; 1
    :start ::= Script
    Script ::= Expression+ separator =&gt; comma
    comma ~ [,]
    Expression ::=
        Number bless =&gt; primary
        | '(' Expression ')' bless =&gt; paren assoc =&gt; group
       || Expression '**' Expression bless =&gt; exponentiate assoc =&gt; right
       || Expression '*' Expression bless =&gt; multiply
        | Expression '/' Expression bless =&gt; divide
       || Expression '+' Expression bless =&gt; add
        | Expression '-' Expression bless =&gt; subtract
    Number ~ [\d]+
    :discard ~ whitespace
    whitespace ~ [\s]+
    # allow comments
    :discard ~ &lt;hash comment&gt;
    &lt;hash comment&gt; ~ &lt;terminated hash comment&gt; | &lt;unterminated
       final hash comment&gt;
    &lt;terminated hash comment&gt; ~ '#' &lt;hash comment body&gt; &lt;vertical space char&gt;
    &lt;unterminated final hash comment&gt; ~ '#' &lt;hash comment body&gt;
    &lt;hash comment body&gt; ~ &lt;hash comment char&gt;*
    &lt;vertical space char&gt; ~ [\x{A}\x{B}\x{C}\x{D}\x{2028}\x{2029}]
    &lt;hash comment char&gt; ~ [^\x{A}\x{B}\x{C}\x{D}\x{2028}\x{2029}]
    END_OF_SOURCE
        }
    );
    my $recce = Marpa::R2::Scanless::R-&gt;new( { grammar =&gt; $grammar } );
    my $input = '42*2+7/3, 42*(2+7)/3, 2**7-3, 2**(7-3)';
    $recce-&gt;read(\$input);
    my $value_ref = $recce-&gt;value();
    die "No parse was found\n" if not defined $value_ref;
    # Result will be something like "86.33... 126 125 16"
    # depending on the floating point precision
    my $result = ${$value_ref}-&gt;doit();
    package My_Nodes;
    sub My_Nodes::primary::doit { return $_[0]-&gt;[0]-&gt;doit() }
    sub My_Nodes::Number::doit  { return $_[0]-&gt;[2] }
    sub My_Nodes::paren::doit   { my ($self) = @_; $self-&gt;[1]-&gt;doit() }
    sub My_Nodes::add::doit {
        my ($self) = @_;
        $self-&gt;[0]-&gt;doit() + $self-&gt;[2]-&gt;doit();
    }
    sub My_Nodes::subtract::doit {
        my ($self) = @_;
        $self-&gt;[0]-&gt;doit() - $self-&gt;[2]-&gt;doit();
    }
    sub My_Nodes::multiply::doit {
        my ($self) = @_;
        $self-&gt;[0]-&gt;doit() * $self-&gt;[2]-&gt;doit();
    }
    sub My_Nodes::divide::doit {
        my ($self) = @_;
        $self-&gt;[0]-&gt;doit() / $self-&gt;[2]-&gt;doit();
    }
    sub My_Nodes::exponentiate::doit {
        my ($self) = @_;
        $self-&gt;[0]-&gt;doit()**$self-&gt;[2]-&gt;doit();
    }
    sub My_Nodes::Script::doit {
        my ($self) = @_;
        return join q{ }, map { $_-&gt;doit() } @{$self};
    }</code></pre><h2>About this document</h2>
<p>This document is an introduction and overview to Marpa's Scanless interface (SLIF). Marpa::R2's top-level page has an SLIF tutorial in Marpa's top-level page. If you are new to Marpa or its SLIF, you probably want to start with that.</p>
<p>This document follows up on the tutorial, looking more deeply and carefully at the concepts behind the SLIF. Separate documents provide the reference documentation for Scanless grammar objects, Scanless recognizer objects and the Scanless DSL.</p> <h2>The two levels of language description</h2>
<p>Programmers usually describe the syntax of a language at two levels. The same two-level approach can be convenient for implementing a parser of the language. But, implementation aside, a two-level description seems to be a natural approach to the design issues that arise in languages intended for practical use.</p>
<p>The first level is structural. For example, here is how the Perl docs describe one of the forms that Perl's &quot;use&quot; statement takes:</p>

<pre>    use Module VERSION LIST
</pre>
<p>and in Perl's source code (&quot;perly.y&quot;) something similar drives the parser.</p>
<p>The second level is lexical. For example, Perl's perlpodspec page has a number of statements like this:</p>

<pre>    [...] you can distinguish URL-links from anything else
    by the fact that they match m/\A\w+:[^:\s]\S*\z/.
</pre>
<p>The lexical level is character by character. The structural level is less well-defined, but in practice it ignores most of the character-by-character issues, and it almost always avoids dealing with whitespace.</p>
<p>For reasons that will become clear later, I will sometimes call the lexical level, L0, and will sometimes call the structural level, G1. (For historic reasons, L0 is sometimes also called G0.)</p>
<p>It is important to realize that the difference between L0 and G1 is one of level of description and NOT one of precision or exactness. A structural description of Perl's &quot;use&quot; statement, much like the one I showed above, is in Perl's source code (&quot;perly.y&quot;), along with many other, similar, structural-level descriptions. These are used to generate the production parser for Perl so, clearly, structural level descriptions are every bit as much a precision instrument as regular expressions.</p> <h2>A very simple language</h2>
<p>In order to focus on very basic issues, I will use as an example, a very simple language with a very simple semantics. The language consists of decimal digits and ASCII spaces. The semantics will treat it as a series of integers to be added.</p>
<p>Here are three strings in that language</p>

<pre>     8675311
     867 5311
     8 6 7 5 3 1 1
</pre>
<p>According to our semantics, the three strings contain respectively, one, two and seven integers. The values of the three strings are, according to our semantics, the sum of these integers: respectively, 8675311, 6178, and 31.</p>
<p>It's sometimes said, in describing languages like the above, that &quot;whitespace is ignored&quot;. From the purely structural point of view this can be, in one sense, true. But from the lexical point of view it's clearly quite false.</p>
<p>Combining the two levels of description, it is very hard to justify an assertion that &quot;whitespace is ignored&quot;. The three strings in the display above differ only in whitespace. Clearly the placement of the whitespace makes a vast difference, and has a major effect on the structure of string, which in turn has a determining effect on its semantics.</p> <h2>Why the structural level?</h2>
<p>As we've seen, the structural level ignores essential aspects of the language. It is possible to describe a language using a single level of description. So why have a structural (G1) level of description? Why not a &quot;unified&quot; instead of a &quot;split&quot; description.</p>
<p>It turns out that, for most languages of practical size, particularly those that deploy whitespace in a natural and intuitive way, a &quot;unified&quot; description rapidly becomes unwriteable, and even more rapidly becomes unreadable. The reader should be able to convince himself by taking the BNF from his favorite language standard and recasting it so that every rule takes into account whitespace. As one example, consider declarations in the C language.</p>

<pre>    unsigned int a;
    unsigned*b;
</pre>
<p>In the first of the two lines above the whitespace is necessary. In the second of the two lines whitespace would be allowed, but is not necessary. You cannot simply insist on whitespace between all symbols, because whitespace is and should be optional between some symbols and not between others. Where whitespace is optional, and where it should not be, depends on which characters are adjacent to each other. This kind of character-level information is not convenient to represent at the structural (G1) level.</p>
<p>It is certainly possible to write whitespace-aware BNF for the fragment of the C language above. And it is certainly possible to extend it to include more and more of the declaration syntax. But before you've extended the BNF very much, you will notice it is becoming a lot harder to write. You will also notice that, as quickly as it is becoming hard to write, it is even more quickly becoming &quot;write-only&quot; -- impossible to read. In making your BNF whitespace-aware, you are more than doubling its size. And you are burying what intuition sees as the structure of the language under a deep pile of special cases.</p>
<p>Long before you finish, I expect you will realize that the &quot;unified&quot; approach is simply not workable. The authors of the C language relegated lexical issues to their own brief section, and ignored them in most of their language description. This was clearly the only practical approach.</p> <h2>Interweaving the two levels</h2>
<p>The scanless interface interweaves the &quot;split&quot; and &quot;unified&quot; approaches and, I hope, preserves the best features of each. Here is full syntax of the example whitespace-and-digit language, described using Marpa::R2's scanless interface:</p>

<pre>    :start ::= &lt;number sequence&gt;
    &lt;number sequence&gt; ::= &lt;number&gt;+ action =&gt; add_sequence
    number ~ digit+
    digit ~ [0-9]
    :discard ~ whitespace
    whitespace ~ [\s]+
</pre> <h3>A new operator</h3>
<p>In this example, three of the scanless interface's extensions to the Stuifzand interface are used. First, the tilde (&quot;&quot;~&quot;&quot;) is used to separate LHS and RHS of rules at the lexical (L0) level. Rules whose LHS and RHS are separated by the traditional BNF operator (&quot;&quot;::=&quot;&quot;) are at the structural (G1) level.</p>
<p>The programmer must decide when to use the &quot;&quot;~&quot;&quot; operator and when to use the &quot;&quot;::=&quot;&quot; operator, but the choice will usually be easy: If you want Marpa to &quot;do what I mean&quot; with whitespace, you use the &quot;&quot;::=&quot;&quot; operator. If you want Marpa to do exactly what you say on a character-by-character basis, then you use the &quot;&quot;~&quot;&quot; operator.</p> <h3>Character classes</h3>
<p>Perl character classes are now allowed on the RHS of prioritized and quantified rules. The example shows character classes only in L0 rules, but character classes can also be used in G1 rules. When a character class is used in a G1 rule, it still must be implemented at the L0 level. Marpa knows this and &quot;does what you mean.&quot;</p> <h3>Discard pseudo-rule</h3>
<p>A new type of rule is introduced: a &quot;discard&quot; pseudo-rule. A discard pseudo-rule has a &quot;:discard&quot; pseudo-symbol on its LHS and one symbol name on its RHS. It indicates that, when the RHS symbol is recognized, it should not be passed on as usual to the structural (G1) level. Instead, the lexical (L0) level will simply &quot;discard&quot; what it has found. In the example, whitespace is discarded.</p> <h2>Lexemes</h2>
<p>Tokens at the boundary between L0 and G1 have special significance. The top-level undiscarded symbols in L0, which will be called &quot;L0 lexemes&quot;, go on to become the terminals in G1. G1's terminals are called &quot;G1 lexemes&quot;. To find the &quot;L0 lexemes&quot;, Marpa looks for symbols which are on the LHS of a L0 rule, but not on the RHS of any L0 rule. To find the &quot;G1 lexemes&quot;, Marpa looks for symbols on the RHS of at least one G1 rule, but not on the LHS of any G1 rule.</p>
<p>L0 and G1 should agree on what is a lexeme and what is not. If they do not, the programmer receives a fatal message which describes the problem and the symbols involved. So in practice I will usually simply refer to &quot;lexemes&quot;.</p> <h2>Longest acceptable tokens match</h2>
<p>If you specify &quot;&quot;latm =&gt; 1&quot;&quot; as the default, which you almost always should, the L0 grammar looks for tokens on a longest acceptable tokens match (LATM) basis. Tokens which the structural grammar would reject are thrown away. So are tokens in discard pseudo-rules. The rest are passed on to the G1 grammar.</p>
<p>Note that the match is longest TOKENS. Several tokens may have the same length, so several tokens may be &quot;longest&quot;. When that happens, Marpa uses the full set of longest tokens in looking for possible parses. For more about LATM and its alternative, LTM, see the detailed description of the &quot;latm&quot; adverb.</p> <h2>Semantics</h2>
<p>The value of a L0 rule is always the string it matches, and the value of a lexeme from the G1 point of view is the same as its value from the L0 point of view. This means that it makes no sense to specify semantic actions for L0 rules, and that is not allowed.</p>
<p>With the exception of lexeme values, the semantics of the G1 grammar are exactly the same as for ordinary grammars. Actions may be specified for G1 rules and will behave as described in Marpa::R2::Semantics.</p> <h2>Implementation</h2>
<p>The scannerless interface uses two co-operating Marpa grammars, an approach pioneered by Andrew Rodland. There are separate Marpa grammars for the L0 and G1 levels, as well as separate parsers. The details of their interaction are hidden from the user. Typically, the L0 parser finds tokens and passes them up to the G1 parser.</p>
<p>The interface described in this document is surprisingly implementation-agnostic. The author developed the basics of this interface while trying an implementation approach, that used a single Marpa grammar, before changing to the dual grammar implementation.</p> <h2>Copyright and License</h2>
<pre>  Copyright 2022 Jeffrey Kegler
  This file is part of Marpa::R2.  Marpa::R2 is free software: you can
  redistribute it and/or modify it under the terms of the GNU Lesser
  General Public License as published by the Free Software Foundation,
  either version 3 of the License, or (at your option) any later version.
  Marpa::R2 is distributed in the hope that it will be useful,
  but WITHOUT ANY WARRANTY; without even the implied warranty of
  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
  Lesser General Public License for more details.
  You should have received a copy of the GNU Lesser
  General Public License along with Marpa::R2.  If not, see
  http://www.gnu.org/licenses/.
</pre>

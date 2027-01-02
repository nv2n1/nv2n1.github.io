---
title: "Marpa::R2::Deprecated::NAIF(3)"
name: "marpa-r2-deprecated-naif"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marpa-r2-deprecated-naif/"
description: "Marpa::R2::Deprecated::NAIF – Marpa named argument interface (NAIF)"
---

<p>Marpa::R2::Deprecated::NAIF – Marpa named argument interface (NAIF)</p> <h2>THE NAIF INTERFACE IS DEPRECATED</h2>
<p>This document describes the NAIF interface, which is deprecated. PLEASE DO NOT USE IT FOR NEW DEVELOPMENT.</p> <h2>Synopsis</h2>
<pre><code>    use Marpa::R2;
    my $grammar = Marpa::R2::Grammar-&gt;new(
        {   start   =&gt; 'Expression',
            actions =&gt; 'My_Actions',
            default_action =&gt; 'first_arg',
            rules   =&gt; [
                { lhs =&gt; 'Expression', rhs =&gt; [qw/Term/] },
                { lhs =&gt; 'Term', rhs =&gt; [qw/Factor/] },
                { lhs =&gt; 'Factor', rhs =&gt; [qw/Number/] },
                { lhs =&gt; 'Term', rhs =&gt; [qw/Term Add Term/], action =&gt; 'do_add' },
                {   lhs    =&gt; 'Factor',
                    rhs    =&gt; [qw/Factor Multiply Factor/],
                    action =&gt; 'do_multiply'
                },
            ],
        }
    );
    $grammar-&gt;precompute();
    my $recce = Marpa::R2::Recognizer-&gt;new( { grammar =&gt; $grammar } );
    $recce-&gt;read( 'Number', 42 );
    $recce-&gt;read('Multiply');
    $recce-&gt;read( 'Number', 1 );
    $recce-&gt;read('Add');
    $recce-&gt;read( 'Number', 7 );
    sub My_Actions::do_add {
        my ( undef, $t1, undef, $t2 ) = @_;
        return $t1 + $t2;
    }
    sub My_Actions::do_multiply {
        my ( undef, $t1, undef, $t2 ) = @_;
        return $t1 * $t2;
    }
    sub My_Actions::first_arg { shift; return shift; }
    my $value_ref = $recce-&gt;value;
    my $value = $value_ref ? ${$value_ref} : 'No Parse';</code></pre><h2>About this document</h2>
<p>This document contains a top-level overview of, and tutorial for, the named argument inteface (NAIF) for the Marpa parse engine. If you are a new to Marpa, you want to start with the tutorial for the the Scanless interface (SLIF) instead.</p>
<p>The NAIF is a middle level interface. It is more low level than the Scanless interface (SLIF), which uses a domain-specific language. But it is higher level, and provides more features, than the thin interface, which provides direct access to the underlying Libmarpa C library.</p>
<p>The two examples in this document show the typical flows of NAIF Marpa method calls. This document will use these examples to describe the basic features of Marpa in semi-tutorial fashion. More advanced features, and full reference details of all features, can be found in the other Marpa API documents.</p> <h3>The three phases</h3>
<p>A parser needs to:</p>
<ul> <li>Accept a grammar.</li> <li>Read input.</li> <li>Return values from the parses, according to a semantics.</li>
</ul>
<p>In Marpa these three tasks are, for the most part, distinct phases. Grammars are &quot;Marpa::R2::Grammar&quot; objects. The reading of input and the evaluation of the parse according to the semantics is performed by &quot;Marpa::R2::Recognizer&quot; objects.</p> <h2>Example 1: a simple calculator</h2>
<p>The synopsis shows the code for a very simple calculator. It handles only addition and multiplication of integers. This section explains, line by line, how it works.</p> <h3>Marpa::R2::Grammar::new</h3>
<pre>    my $grammar = Marpa::R2::Grammar-&gt;new(
        {   start   =&gt; 'Expression',
            actions =&gt; 'My_Actions',
            default_action =&gt; 'first_arg',
            rules   =&gt; [
                { lhs =&gt; 'Expression', rhs =&gt; [qw/Term/] },
                { lhs =&gt; 'Term', rhs =&gt; [qw/Factor/] },
                { lhs =&gt; 'Factor', rhs =&gt; [qw/Number/] },
                { lhs =&gt; 'Term', rhs =&gt; [qw/Term Add Term/], action =&gt; 'do_add' },
                {   lhs    =&gt; 'Factor',
                    rhs    =&gt; [qw/Factor Multiply Factor/],
                    action =&gt; 'do_multiply'
                },
            ],
        }
    );
</pre>
<p>Marpa grammars are &quot;Marpa::R2::Grammar&quot; objects. They are created with the Marpa::R2::Grammar::new constructor. The arguments to Marpa::R2::Grammar::new are references to hashes of named arguments. In the key/value pairs of these hashes, the hash key is the name of the argument, and the hash value is the value of the named argument.</p>
<p><i>The start named argument</i></p>

<pre>    start =&gt; 'Expression',
</pre>
<p>The &quot;start&quot; named argument is required. Its value is a string containing the name of the grammar's start symbol.</p>
<p><i>Named arguments for the semantics</i></p>

<pre>            actions =&gt; 'My_Actions',
            default_action =&gt; 'first_arg',
</pre>
<p>The &quot;actions&quot; and &quot;default_action&quot; named arguments specify semantics. Their argument values are strings, which acquire their semantics during evaluation.</p>
<p>Evaluation will be described later. Peeking ahead, &quot;actions&quot; provides the name of a Perl package where Marpa will look for its <b>actions</b>. The &quot;default_action&quot; named argument will be interpreted as an <b>action name</b> in that package. This action name will resolve to an action -- a Perl closure that implements semantics. The action specified by &quot;default_action&quot; is used as the action for rules with no action of their own.</p>
<p><i>The rules named argument</i></p>

<pre>    rules =&gt; [
        { lhs =&gt; 'Expression', rhs =&gt; [qw/Term/] },
        { lhs =&gt; 'Term',       rhs =&gt; [qw/Factor/] },
        { lhs =&gt; 'Factor',     rhs =&gt; [qw/Number/] },
        { lhs =&gt; 'Term', rhs =&gt; [qw/Term Add Term/], action =&gt; 'do_add' },
        {   lhs    =&gt; 'Factor',
            rhs    =&gt; [qw/Factor Multiply Factor/],
            action =&gt; 'do_multiply'
        },
    ],
</pre>
<p>The value of the &quot;rules&quot; named argument is a reference to an array of <b>rule descriptors</b>. In this example, all the rule descriptors are in the &quot;long&quot; form -- they are references to hashes of <b>rule properties</b>. In each key/value pair of a rule descriptor hash, the key is the name of a rule property, and the hash value is the value of that rule property.</p>
<p>The lhs property</p>
<p>The value of the &quot;lhs&quot; rule property must be a string containing the name of the rule's left hand side symbol. Every Marpa rule must have a left hand side symbol.</p>
<p>The rhs property</p>
<p>The value of the &quot;rhs&quot; property is a reference to an array of strings containing names of the rule's right hand symbols, in order. This array may be zero length, in which case this is an <b>empty rule</b> -- a rule with no symbols on the right hand side. There are no empty rules in this example.</p>
<p>The action property</p>
<p>The value of the &quot;action&quot; rule property is a string. Peeking ahead, each &quot;action&quot; property string will be interpreted as an action name. This action name will be resolved to a Perl closure that implements the rule's semantics.</p> <h3>Marpa::R2::Grammar::precompute</h3>
<pre>    $grammar-&gt;precompute();
</pre>
<p>Before a Marpa grammar object can be used by a Marpa recognizer, it must be <b>precomputed</b>. Precomputation compiles data structures that the recognizer will need.</p> <h3>Marpa::R2::Recognizer::new</h3>
<pre>    my $recce = Marpa::R2::Recognizer-&gt;new( { grammar =&gt; $grammar } );
</pre>
<p>&quot;Marpa::R2::Deprecated::NAIF::Recognizer::new&quot; creates a new recognizer. Its arguments are references to hashes of named arguments. In this example the only named argument is the required argument: &quot;&quot;grammar&quot;&quot;. The value of the &quot;grammar&quot; named argument must be a precomputed Marpa grammar.</p> <h3>Marpa::R2::Recognizer::read</h3>
<pre>    $recce-&gt;read( 'Number', 42 );
    $recce-&gt;read('Multiply');
    $recce-&gt;read( 'Number', 1 );
    $recce-&gt;read('Add');
    $recce-&gt;read( 'Number', 7 );
</pre>
<p>The &quot;Marpa::R2::Deprecated::NAIF::Recognizer::read&quot; method takes two arguments, a <b>token name</b> and a <b>token value</b>. The token name must be the name of a valid terminal symbol in the grammar. By default symbols are valid as terminal symbols, if and only if they do NOT occur on the LHS of any rule.</p>
<p>The <b>token value</b> must be a Perl scalar, but otherwise its form and semantics are entirely up to the application. If the token value is never used, it can be omitted. In the calculator example, the values of the &quot;&quot;Add&quot;&quot; and &quot;&quot;Multiply&quot;&quot; tokens are never used, and are allowed to default to an undefined value.</p> <h3>Marpa::R2::Recognizer::value</h3>
<pre>    my $value_ref = $recce-&gt;value;
    my $value = $value_ref ? ${$value_ref} : 'No Parse';
</pre>
<p>The &quot;Marpa::R2::Deprecated::NAIF::Recognizer::value&quot; method returns a reference to the parse result's value, if there was a parse result. If there was no parse result, &quot;Marpa::R2::Deprecated::NAIF::Recognizer::value&quot; returns &quot;undef&quot;.</p> <h3>Resolving the semantics</h3>
<p>The first thing &quot;Marpa::R2::Deprecated::NAIF::Recognizer::value&quot; needs to do is to resolve the semantics. <b>Resolving the semantics</b> means mapping the action names into actions. <b>Actions</b> are Perl closures which directly implement semantics. In this example, the &quot;actions&quot; named argument is specified. &quot;actions&quot; is a Perl package name. Marpa will look for actions in that package.</p>

<pre>    actions =&gt; 'My_Actions',
</pre>

<pre>    { lhs =&gt; 'Factor', rhs =&gt; [qw/Factor Multiply Factor/], action =&gt; 'do_multiply' },
</pre>
<p>For example, the &quot;action&quot; property for the above rule is &quot;&quot;do_multiply&quot;&quot; and the &quot;actions&quot; named argument to the grammar was &quot;&quot;My_Actions&quot;&quot;. So Marpa looks for a closure whose fully qualified name is &quot;My_Actions::do_multiply&quot;, which it finds:</p>

<pre>    sub My_Actions::do_multiply {
        my ( undef, $t1, undef, $t2 ) = @_;
        return $t1 * $t2;
    }
</pre>
<p>Rules do not always have &quot;action&quot; properties. That is the case with these rules in this example:</p>

<pre>    { lhs =&gt; 'Expression', rhs =&gt; [qw/Term/] },
    { lhs =&gt; 'Term', rhs =&gt; [qw/Factor/] },
    { lhs =&gt; 'Factor', rhs =&gt; [qw/Number/] },
</pre>
<p>The rules in the above display have no action names. When a rule has no action name, Marpa will fall back to trying to use the default action, as described next.</p>

<pre>    default_action =&gt; 'first_arg',
</pre>
<p>The &quot;default_action&quot; named argument is resolved in the same way as are the &quot;action&quot; properties of the rules. In this example, default_action is specified as &quot;&quot;first_arg&quot;&quot; and resolves to &quot;My_Actions::first_arg&quot;.</p> <h3>Actions</h3>
<pre>    sub My_Actions::first_arg { shift; return shift; }
</pre>

<pre>    sub My_Actions::do_add {
        my ( undef, $t1, undef, $t2 ) = @_;
        return $t1 + $t2;
    }
</pre>
<p>Value actions are Perl closures used as callbacks. Value actions are called when nodes in a parse tree are evaluated. A value action receives one or more arguments. The first argument to a value action is always a per-parse-tree object, which the callbacks can use as a scratchpad. In these examples, the per-parse-tree object is not used.</p>
<p>For a non-empty rule, the second and any subsequent arguments to the callback are the values, in lexical order, of the symbols on the right hand side of the rule. If the action is for an empty rule, the per-parse-tree object will be its only argument.</p>
<p>Every value action is expected to return a value. With one exception, this value is passed up to a parent node as an argument. The exception is the value for the start rule. The return value for the start rule becomes the parse result.</p>
<p>Rules with no action specified for them take their semantics from the &quot;default_action&quot; named argument. If there is no default action for a grammar, rules with no action specified for them return a Perl &quot;undef&quot;.</p> <h2>Example 2: an ambiguous parse</h2>
<p>This is the same calculator as before, rewritten to be ambiguous. Rather than give multiplication precedence over addition, the rewritten calculator allows any order of operations. In this example, the actions (&quot;My_Actions::do_add&quot;, etc.) and the @tokens array remain the same as before.</p>
<p>Eliminating precedence makes the grammar shorter, but it also means there can be multiple parse trees, and that the different parse trees can have different parse results. In this application we decide, for each input, to return every one of the parse results.</p>

<pre>    use Marpa::R2;
    my $ambiguous_grammar = Marpa::R2::Grammar-&gt;new(
        {   start   =&gt; 'E',
            actions =&gt; 'My_Actions',
            rules   =&gt; [
                [ 'E', [qw/E Add E/],      'do_add' ],
                [ 'E', [qw/E Multiply E/], 'do_multiply' ],
                [ 'E', [qw/Number/],       ],
            ],
            default_action =&gt; 'first_arg',
        }
    );
    $ambiguous_grammar-&gt;precompute();
    my $ambiguous_recce =
        Marpa::R2::Recognizer-&gt;new( { grammar =&gt; $ambiguous_grammar } );
    $ambiguous_recce-&gt;read( 'Number', 42 );
    $ambiguous_recce-&gt;read('Multiply');
    $ambiguous_recce-&gt;read( 'Number', 1 );
    $ambiguous_recce-&gt;read('Add');
    $ambiguous_recce-&gt;read( 'Number', 7 );
    my @values = ();
    while ( defined( my $ambiguous_value_ref = $ambiguous_recce-&gt;value() ) ) {
        push @values, ${$ambiguous_value_ref};
    }
</pre> <h3>Short form rule descriptors</h3>
<pre>    rules =&gt; [
        [ 'E', [qw/E Add E/],      'do_add' ],
        [ 'E', [qw/E Multiply E/], 'do_multiply' ],
        [ 'E', [qw/Number/], ],
    ],
</pre>
<p>The rule descriptors in the ambiguous example demonstrate the &quot;short&quot; or array form of rule descriptors. Array form rule descriptors are references to arrays. Here the elements are, in order, the &quot;lhs&quot; property, the &quot;rhs&quot; property, and the &quot;action&quot; property.</p> <h3>Marpa::R2::Recognizer::value</h3>
<pre>    my @values = ();
    while ( defined( my $ambiguous_value_ref = $ambiguous_recce-&gt;value() ) ) {
        push @values, ${$ambiguous_value_ref};
    }
</pre>
<p>When called more than once, the &quot;Marpa::R2::Deprecated::NAIF::Recognizer::value&quot; method iterates through the parse results. For each call, it returns a reference to the parse result. At the end of the iteration, after all parse results have been returned, &quot;Marpa::R2::Deprecated::NAIF::Recognizer::value&quot; returns &quot;undef&quot;. If there were no parse results, &quot;Marpa::R2::Deprecated::NAIF::Recognizer::value&quot; returns &quot;undef&quot; the first time that it is called.</p> <h2>Errors and exceptions</h2>
<p>As a general rule, methods in the Marpa NAIF API do not return errors. When there are errors, Marpa NAIF API methods throw an exception.</p> <h2>Inheritance</h2>
<p>Classes in the Marpa API are not designed to be inherited.</p> <h2>The Marpa:: namespace</h2>
<p>The &quot;Marpa::&quot; top-level namespace is reserved. For extensions to Marpa, one appropriate place is the &quot;MarpaX::&quot; namespace. This practice helps avoid namespace collisions, and follows a CPAN standard, as exemplified by the &quot;DBIx::&quot; &quot;LWPx::&quot; and &quot;MooseX::&quot; which are for extensions of, respectively, DBI, LWP and Moose.</p> <h2>Other documents</h2>
<p>This document gives a semi-tutorial overview of the entire Marpa NAIF API. For full details on Marpa's grammar objects and their methods, see the Marpa::R2::Deprecated::NAIF::Grammar document. For full details on Marpa's recognizer objects and their methods, see the Marpa::R2::Deprecated::NAIF::Recognizer document.</p>
<p>Marpa::R2::Vocabulary is intended as a quick refresher in parsing terminology, emphasizing how the standard terms are used in the Marpa context. the NAIF's standard semantics are fully described in the Marpa::R2::Deprecated::NAIF::Semantics document. Techniques for tracing and for debugging your Marpa grammars are described in the Marpa::R2::Deprecated::NAIF::Tracing document and the Marpa::R2::Deprecated::NAIF::Progress document. For those with a theoretical bent, my sources, and other useful references, are described in Marpa::R2::Advanced::Bibliography.</p> <h2>Support</h2>
<p>Marpa::R2 comes without warranty. Support is provided on a volunteer basis through the standard mechanisms for CPAN modules. The Support document has details.</p> <h2>Copyright and License</h2>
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

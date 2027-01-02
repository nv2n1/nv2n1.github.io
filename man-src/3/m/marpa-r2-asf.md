---
title: "Marpa::R2::ASF(3)"
name: "marpa-r2-asf"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marpa-r2-asf/"
description: "Marpa::R2::ASF – Marpa's abstract syntax forests (ASF's)"
---

<p>Marpa::R2::ASF - Marpa's abstract syntax forests (ASF's)</p> <h2>Synopsis</h2>
<p>We want to "diagram" the following sentence.</p><pre><code>    my $sentence = 'a panda eats shoots and leaves.';</code></pre><p>Here's the result we are looking for. It is in Penntag form:</p><pre><code>    (S (NP (DT a) (NN panda))
       (VP (VBZ eats) (NP (NNS shoots) (CC and) (NNS leaves)))
       (. .))
    (S (NP (DT a) (NN panda))
       (VP (VP (VBZ eats) (NP (NNS shoots))) (CC and) (VP (VBZ leaves)))
       (. .))
    (S (NP (DT a) (NN panda))
       (VP (VP (VBZ eats)) (VP (VBZ shoots)) (CC and) (VP (VBZ leaves)))
       (. .))</code></pre><p>Here is the grammar.</p><pre><code>    :default ::= action =&gt; [ values ] bless =&gt; ::lhs
    lexeme default = action =&gt; [ value ] bless =&gt; ::name
    S   ::= NP  VP  period  bless =&gt; S
    NP  ::= NN              bless =&gt; NP
        |   NNS          bless =&gt; NP
        |   DT  NN          bless =&gt; NP
        |   NN  NNS         bless =&gt; NP
        |   NNS CC NNS  bless =&gt; NP
    VP  ::= VBZ NP          bless =&gt; VP
        | VP VBZ NNS        bless =&gt; VP
        | VP CC VP bless =&gt; VP
        | VP VP CC VP bless =&gt; VP
        | VBZ bless =&gt; VP
    period ~ '.'
    :discard ~ whitespace
    whitespace ~ [\s]+
    CC ~ 'and'
    DT  ~ 'a' | 'an'
    NN  ~ 'panda'
    NNS  ~ 'shoots' | 'leaves'
    VBZ ~ 'eats' | 'shoots' | 'leaves'</code></pre><p>Here's the code. It actually does two traversals, one that produces the full result as shown above, and another which "prunes" the forest down to a single tree.</p><pre><code>    my $panda_grammar = Marpa::R2::Scanless::G-&gt;new(
        { source =&gt; \$dsl, bless_package =&gt; 'PennTags', } );
    my $panda_recce = Marpa::R2::Scanless::R-&gt;new( { grammar =&gt; $panda_grammar } );
    $panda_recce-&gt;read( \$sentence );
    my $asf = Marpa::R2::ASF-&gt;new( { slr=&gt;$panda_recce } );
    my $full_result = $asf-&gt;traverse( {}, \&amp;full_traverser );
    my $pruned_result = $asf-&gt;traverse( {}, \&amp;pruning_traverser );</code></pre><p>The code for the full traverser is in an appendix. The pruning code is simpler. Here it is:</p><pre><code>    sub penn_tag {
       my ($symbol_name) = @_;
       return q{.} if $symbol_name eq 'period';
       return $symbol_name;
    }
    sub pruning_traverser {
    # This routine converts the glade into a list of Penn-tagged elements.  It is called recursively.
        my ( $glade, $scratch ) = @_;
        my $rule_id     = $glade-&gt;rule_id();
        my $symbol_id   = $glade-&gt;symbol_id();
        my $symbol_name = $panda_grammar-&gt;symbol_name($symbol_id);
        # A token is a single choice, and we know enough to fully Penn-tag it
        if ( not defined $rule_id ) {
            my $literal  = $glade-&gt;literal();
            my $penn_tag = penn_tag($symbol_name);
            return "($penn_tag $literal)";
        }
        my $length = $glade-&gt;rh_length();
        my @return_value = map { $glade-&gt;rh_value($_) } 0 .. $length - 1;
        # Special case for the start rule
        return ( join q{ }, @return_value ) . "\n" if $symbol_name eq '[:start]';
        my $join_ws = q{ };
        $join_ws = qq{\n   } if $symbol_name eq 'S';
        my $penn_tag = penn_tag($symbol_name);
        return "($penn_tag " . ( join $join_ws, @return_value ) . ')';
    }</code></pre><p>Here is the "pruned" output:</p><pre><code>    (S (NP (DT a) (NN panda))
       (VP (VBZ eats) (NP (NNS shoots) (CC and) (NNS leaves)))
       (. .))</code></pre><h2>About this document</h2>
<p>This document describes the abstract syntax forests (ASF's) of Marpa's SLIF interface. An ASF is an efficient and practical way to represent multiple abstract syntax trees (AST's).</p> <h2>Constructor</h2> <h3><b>new()</b></h3>
<pre>    my $asf = Marpa::R2::ASF-&gt;new( { slr =&gt; $slr } );
    die 'No ASF' if not defined $asf;
</pre>
<p>Creates a new ASF object. Must be called with a list of one or more hashes of named arguments. Currently only one named argument is allowed, the &quot;slr&quot; argument, and that argument is required. The value of the &quot;slr&quot; argument must be a SLIF recognizer object.</p>
<p>Returns the new ASF object, or &quot;undef&quot; if there was a problem.</p> <h2>Accessor</h2> <h3><b>grammar()</b></h3>
<pre>    my $grammar     = $asf-&gt;grammar();
</pre>
<p>Returns the SLIF grammar associated with the ASF. This can be convenient when using SLIF grammar methods while examining an ASF. All failures are thrown as exceptions.</p> <h2>The traverser method</h2> <h3><b>traverse()</b></h3>
<pre>    my $full_result = $asf-&gt;traverse( {}, \&amp;full_traverser );
</pre>
<p>Performs a traversal of the ASF. Returns the value of the traversal, which is computed as described below. It requires two arguments. The first is a per-traversal object, which must be a Perl reference. The second argument must be a reference to a traverser function, Discussion of how to write a traverser follows. The traverse() method may be called repeatedly for an ASF, with the same traverser, or with different ones.</p> <h2>How to write a traverser</h2>
<p>The process of writing a traverser will be familiar if you have experience with traversing trees. The traverser may be called at every node of the forest. (These nodes are called <b>glades</b>.) The traverser must return a value, which may not be an &quot;undef&quot;. The value returned by the traverser becomes the value of the glade. The value of the topmost glade (called the <b>peak</b>) becomes the value of the traversal, and will be the value returned by the traverse() method.</p>
<p>The traverser is always invoked once for the peak. The traverser is also invoked once for any glade whose value is required. It may or may not be invoked for other glades. The traverser is never invoked twice for the same glade. If more than one attempt to made to retrieve the value of a glade, the traverser will only be invoked for the first one -- all subsequent attempts will return a memoized value.</p>
<p>The traverser is always invoked with two arguments. The first argument will be a <b>glade object</b>. Methods of the glade object are used to find information about the glade, and to move around in it.</p>
<p>The second of the two arguments to a traverser is the per-traversal object, which will be shared by all calls in the traversal. The per-traversal object may be used as a &quot;scratch pad&quot; for information that it is not convenient to pass via return values. Prefer the per-traversal object to the use of globals.</p>
<p>&quot;Moving around&quot; in a glade means visiting its <b>parse alternatives</b>. (Parse alternatives are usually called <b>alternatives</b>, when the meaning is clear.) If a glade has exactly one alternative, it is called a <b>trivial glade</b>. When invoked, the traverser points at the first alternative. Alternatives after the first may be visited using the next() glade method.</p>
<p>Parse alternatives may be either token alternatives or rule alternatives. Rule and token alternatives may be distnguished with the rule_id() glade method, which returns &quot;undef&quot; if and only if the glade is positioned at a token alternative.</p>
<p>As a special case, a glade representing a nulled symbol is always a trivial glade, containing only one token alternative. This means that a nulled symbol is always treated as a token in this context, even when it actually is the LHS symbol of a nulled rule.</p>
<p>At all alternatives, the span() and the literal() glade methods are of use. The symbol_id() glade method is also always of use, although its meaning varies. At token alteratives, the symbol_id() method returns the ID of the token symbol. At rule alteratives, the symbol_id() method returns the ID of the LHS symbol of the rule.</p>
<p>At rule alternatives, the rh_length() and the rh_value() glade methods are of use. The rh_length() method returns the length of the RHS, and the rh_value() method returns the value of one of the RHS children, as determined using the traverser.</p>
<p>At the peak of the ASF, the symbol will be named '&quot;[:start]&quot;'. This case often requires special treatment. Note that it is entirely possible for the peak glade to be non-trivial.</p> <h2>Glade methods</h2>
<p>These are methods of the glade object. Glade objects are passed as arguments to the traversal routine, and are only valid within its scope.</p> <h3><b>literal()</b></h3>
<pre>    my $literal = $glade-&gt;literal();
</pre>
<p>Returns the <b>glade literal</b>, a string in the input which corresponds to this glade. The glade literal remains constant inside a glade. The literal() method accepts no arguments.</p> <h3><b>span()</b></h3>
<pre>    my ( $start, $length ) = $glade-&gt;span();
    my $end = $start + $length - 1;
</pre>
<p>Returns the <b>glade span</b>, two numbers which describe the location which corresponds to this glade. The first number will be the start of the span, as an offset in the input stream. The second number will be its length. The glade span remains constant within a glade. The span() method accepts no arguments.</p>
<p>The &quot;end&quot; character of the span, when defined, may be calculated as its start plus its length, minus one. Applications should note that glades representing nulled symbols are special cases. They will have a length of zero and, properly speaking, their literals are zero length and do not have defined first (start) and last (end) characters.</p> <h3><b>symbol_id()</b></h3>
<pre>    my $symbol_id   = $glade-&gt;symbol_id();
</pre>
<p>Returns the <b>glade symbol</b>. For a token alternative, the glade symbol is the token symbol. For a rule alternative, the glade symbol is the LHS symbol of the rule. The symbol ID remains constant within a glade. The symbol_id() method accepts no arguments.</p> <h3><b>rule_id()</b></h3>
<pre>    my $rule_id     = $glade-&gt;rule_id();
</pre>
<p>Returns the ID of the rule for the current alternative. The ID will be a non-negative number, or &quot;undef&quot;. (Note that, for alternatives in this interface, both zero and &quot;undef&quot; are considered valid rule IDs.) Returns &quot;undef&quot; if and only if the current alternative is a token alternative. The rule_id() method accepts no arguments.</p> <h3><b>rh_length()</b></h3>
<pre>    my $length = $glade-&gt;rh_length();
</pre>
<p>Returns the number of RHS children of the current rule. On success, this will always be an integer greater than zero. The rh_length() method accepts no arguments. It is a fatal error to call rh_length() for a glade that currently points to a token alternative.</p> <h3><b>rh_value()</b></h3>
<pre>    my $child_value = $glade-&gt;rh_value($rh_ix);
</pre>
<p>Requires exactly one argument, $rh_ix, which must be the zero-based index of a RHS child of the current rule instance. Returns the value of the child at index $rh_ix of the current rule instance. For convenient iteration, returns &quot;undef&quot; if the value of the $rh_ix is greater than or equal to the RHS length. It is a fatal error to call rh_value() for a glade that currently points to a token alternative.</p> <h3><b>rh_values()</b></h3>
<pre>    my @return_value = $glade-&gt;rh_values();
</pre>
<p>Returns the RHS children of the current rule. The rh_values() method accepts no arguments. It is a fatal error to call rh_values() for a glade that currently points to a token alternative.</p> <h3><b>all_choices()</b></h3>
<pre>    my @results = $glade-&gt;all_choices();
</pre>
<p>all_choices() expects to be called by a traverser which always return its parse results as a reference to an array of choices. all_choices() returns the Cartesian product of the lists of choices at the current position.</p>
<p>For example, suppose there were 3 child values, and</p>
<ul> <li>&quot;A&quot; was the only choice for the first child value;</li> <li>&quot;B&quot;, &quot;C&quot; and &quot;D&quot; were the 3 choices for the value of the second child; and</li> <li>&quot;E&quot; was the only choice for the third child value.</li>
</ul>
<p>We would then expect the traverser to return parse results that were references to arrays of the choices:</p>

<pre>    [A]
    [B,C,D]
    [E]
</pre>
<p>and the result of all_choices() would be their Cartesian product:</p>

<pre>    [A,B,E]
    [A,C,E]
    [A,D,E]
</pre>
<p>If a parse result is not an unblessed array, all_choices() will treat it as if it was the only choice for that child value. That is, if the parse result is &quot;X&quot;, where &quot;X&quot; is not an unblessed array, then effect would be the same as if &quot;[ X ]&quot;, a reference to an array whose only element is &quot;X&quot;, had been the parse result.</p> <h3><b>next()</b></h3>
<pre>    last CHOICE if not defined $glade-&gt;next();
</pre>
<p>Points the glade at the next alternative. If there is no next alternative, returns &quot;undef&quot;. On success, returns a defined value. One of the values returned on success may be the integer zero, so applications using this method to control an interation should be careful to check for a Perl defined value, and not for a Perl true value.</p>
<p>In addition, because the rule_id() method remains constant only within a symch, and the next() method may change the current symch, rule_id() method must always be called to obtain the current rule ID in a &quot;while&quot; loop that is controlled by the next() method.</p> <h2>Details</h2>
<p>This section contains additional explanations, not essential to understanding the rest of this document. Often they are formal or mathematical. While some people find these helpful, others find them distracting, which is why they are segregated here.</p> <h3>Symches and factorings</h3>
<p><b>Symch</b> and <b>factoring</b> are terms which are useful for some advanced applications. For the purposes of this document, the reader can consider the term &quot;factoring&quot; as a synonym for &quot;parse alternative&quot;. A symch is either a rule symch or a token alternative. A rule symch is a series of rule alternatives (factorings) which share the same rule ID and the same glade. A glade's token alternative is a symch all by itself. The term <b>symch</b> is shorthand for &quot;symbolic choice&quot;.</p>
<p>The value that each glade accessor returns can be classified as</p>
<ul> <li>remaining constant inside a glade;</li> <li>remaining constant within a symch; or</li> <li>potentially varying with each factoring.</li>
</ul>
<p>The values of the literal(), span(), and symbol_id() methods remain constant inside each glade. The rule_id() method remains constant within a symch -- in fact, the rule ID and the glade define a symch. (Recall that for alternatives in the ASF interface, &quot;undef&quot; is considered a rule ID.) The values of the rh_length() method and the values of the rh_value() method method may vary with each alternative (factoring).</p>
<p>When moving through a glade using the next() method, alternatives within the same symch are visited as a group. More precisely, let the &quot;current rule ID&quot; be defined as the rule ID of the alternative at which the glade is currently pointing. The next() glade method guarantees that, before any alternative with a rule ID different from the current rule ID is visited, all of the so-far-unvisited alternatives that share the current rule ID will be visited.</p> <h2>Appendix: full traverser code</h2>
<p>This code is not fully generalized. Applications will often not be able to use it exactly as is. Instead, this full_traverser(), and the pruning_traverser(), are intended to be used as templates. An application adopting this full_traverser() will often want to introduce some pruning, as well as some processing of each child value. For example, the volumes of data processed is often quite large, and an application may wish to compact each child value in some way.</p>

<pre>    sub full_traverser {
        # This routine converts the glade into a list of Penn-tagged elements.
        # It is called recursively.
        my ( $glade, $scratch ) = @_;
        my $rule_id     = $glade-&gt;rule_id();
        my $symbol_id   = $glade-&gt;symbol_id();
        my $symbol_name = $panda_grammar-&gt;symbol_name($symbol_id);
        # A token is a single choice, and we know enough to fully Penn-tag it
        if ( not defined $rule_id ) {
            my $literal  = $glade-&gt;literal();
            my $penn_tag = penn_tag($symbol_name);
            return [&quot;($penn_tag $literal)&quot;];
        } ## end if ( not defined $rule_id )
        # Our result will be a list of choices
        my @return_value = ();
      CHOICE: while (1) {
            # The results at each position are a list of choices, so
            # to produce a new result list, we need to take a Cartesian
            # product of all the choices
            my $length = $glade-&gt;rh_length();
            my @results = ( [] );
            for my $rh_ix ( 0 .. $length - 1 ) {
                my @new_results = ();
                for my $old_result (@results) {
                    my $child_value = $glade-&gt;rh_value($rh_ix);
                    for my $new_value ( @{$child_value} ) {
                        push @new_results, [ @{$old_result}, $new_value ];
                    }
                }
                @results = @new_results;
            } ## end for my $rh_ix ( 0 .. $length - 1 )
            # Special case for the start rule
            if ( $symbol_name eq '[:start]' ) {
                return [ map { join q{}, @{$_} } @results ];
            }
            # Now we have a list of choices, as a list of lists.  Each sub list
            # is a list of Penn-tagged elements, which we need to join into
            # a single Penn-tagged element.  The result will be to collapse
            # one level of lists, and leave us with a list of Penn-tagged
            # elements
            my $join_ws = q{ };
            $join_ws = qq{\n   } if $symbol_name eq 'S';
            push @return_value, map {
                    '('
                  . penn_tag($symbol_name) . q{ }
                  . ( join $join_ws, @{$_} ) . ')'
            } @results;
            # Look at the next alternative in this glade, or end the
            # loop if there is none
            last CHOICE if not defined $glade-&gt;next();
        } ## end CHOICE: while (1)
        # Return the list of Penn-tagged elements for this glade
        return \@return_value;
    }
</pre> <h2>Copyright and License</h2>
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

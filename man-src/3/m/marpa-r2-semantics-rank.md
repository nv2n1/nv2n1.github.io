---
title: "Marpa::R2::Semantics::Rank(3)"
name: "marpa-r2-semantics-rank"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marpa-r2-semantics-rank/"
description: "Marpa::R2::Semantics::Rank – How ranks are computed"
---

<p>Marpa::R2::Semantics::Rank – How ranks are computed</p> <h2>Synopsis</h2>
<pre><code>    my $source = &lt;&lt;'END_OF_SOURCE';
      :discard ~ ws; ws ~ [\s]+
      :default ::= action =&gt; ::array
      Top ::= List action =&gt; main::group
      List ::= Item3 rank =&gt; 3
      List ::= Item2 rank =&gt; 2
      List ::= Item1 rank =&gt; 1
      List ::= List Item3 rank =&gt; 3
      List ::= List Item2 rank =&gt; 2
      List ::= List Item1 rank =&gt; 1
      Item3 ::= VAR '=' VAR action =&gt; main::concat
      Item2 ::= VAR '='     action =&gt; main::concat
      Item1 ::= VAR         action =&gt; main::concat
      VAR ~ [\w]+
    END_OF_SOURCE
    my @tests = (
        [ 'a',                 '(a)', ],
        [ 'a = b',             '(a=b)', ],
        [ 'a = b = c',         '(a=)(b=c)', ],
        [ 'a = b = c = d',     '(a=)(b=)(c=d)', ],
        [ 'a = b c = d',       '(a=b)(c=d)' ],
        [ 'a = b c = d e =',   '(a=b)(c=d)(e=)' ],
        [ 'a = b c = d e',     '(a=b)(c=d)(e)' ],
        [ 'a = b c = d e = f', '(a=b)(c=d)(e=f)' ],
    );
    my $grammar = Marpa::R2::Scanless::G-&gt;new( { source =&gt; \$source } );
    for my $test (@tests) {
        my ( $input, $output ) = @{$test};
        my $recce = Marpa::R2::Scanless::R-&gt;new(
            {
                grammar        =&gt; $grammar,
                ranking_method =&gt; 'high_rule_only'
            }
        );
        $recce-&gt;read( \$input );
        my $value_ref = $recce-&gt;value();
        if ( not defined $value_ref ) {
            die 'No parse';
        }
        push @results, ${$value_ref};
    }
    sub flatten {
        my ($array) = @_;
        # say STDERR 'flatten arg: ', Data::Dumper::Dumper($array);
        my $ref = ref $array;
        return [$array] if $ref ne 'ARRAY';
        my @flat = ();
      ELEMENT: for my $element ( @{$array} ) {
            my $ref = ref $element;
            if ( $ref ne 'ARRAY' ) {
                push @flat, $element;
                next ELEMENT;
            }
            my $flat_piece = flatten($element);
            push @flat, @{$flat_piece};
        }
        return \@flat;
    }
    sub concat {
        my ( $pp, @args ) = @_;
        # say STDERR 'concat: ', Data::Dumper::Dumper(\@args);
        my $flat = flatten( \@args );
        return join '', @{$flat};
    }
    sub group {
        my ( $pp, @args ) = @_;
        # say STDERR 'comma_sep args: ', Data::Dumper::Dumper(\@args);
        my $flat = flatten( \@args );
        return join '', map { +'(' . $_ . ')'; } @{$flat};
    }</code></pre><h2>Description</h2>
<p>This document describes rule ranking. Rule ranking plays a role in parse ordering, which is described in a separate document.</p> <h2>Lexeme locations and fenceposts</h2>
<p>The lexeme locations are an ordered set of sets of lexemes. Numbering of lexeme locations is 0-based.</p>
<p>It is also useful to use an idea of locations <b>between</b> lexeme locations -- This is the classic &quot;fencepost&quot; issue -- sometimes you want to count sections of fence, and in other cases it is more convenient to count fenceposts.</p>
<p>Let the lexeme locations be from 0 to &quot;N&quot;. If &quot;I&quot; is greater than 1 and less than &quot;N&quot;, then lexeme fencepost &quot;I&quot; is before lexeme location &quot;I&quot; and after lexeme location &quot;I-1&quot;. lexeme fencepost 0 is before lexeme location 0. lexeme fencepost &quot;N&quot; is after lexeme location &quot;N&quot;</p>
<p>The above implies that</p>
<ul> <li>If there are &quot;N&quot; lexeme locations, there are &quot;N+1&quot; lexeme fenceposts.</li> <li>lexeme location &quot;I&quot; is always between lexeme fencepost &quot;I&quot; and lexeme fencepost &quot;I+1&quot;.</li>
</ul>
<p>Lexeme locations and fenceposts are closely related to G1 locations.</p> <h2>Dotted Rules</h2>
<p>To understand this document, it is important to understand what a dotted rule is. An acquaintance with dotted rules is also important in understanding Marpa's progress reports. Dotted rules are thoroughly described in the progress report documentation. This section repeats the main ideas from the perspective of this document.</p>
<p>Recall that a rule is a <b>LHS</b> (left hand side) and a <b>RHS</b> (right hand side). The <b>LHS</b> is always exactly one symbol. The <b>RHS</b> is zero or more symbols. Consider the following example of a rule, given in the syntax of Marpa's DSL.</p>

<pre>    S ::= A B C
</pre>
<p>Dotted rules are used to track the progress of a parse through a rule. They consist of a rule and a <b>dot position</b>, which marks the point in the RHS which scanning has reached. It is called the <b>dot position</b> because, traditionally, the position is represented by a dot. The symbol before the dot is called the <b>predot symbol</b>.</p>
<p>The following is an example of a dotted rule. (The dot of a dotted rule is not part of Marpa's DSL but, when it is useful for illustration, we will use it in the notation in this document.)</p>

<pre>    S ::= A B . C
</pre>
<p>In this rule, <b>B</b> is the <b>predot symbol</b>.</p>
<p>When the dot is after the last symbol of the RHS, the dotted rule is called a <b>completion</b>. Here is the completion for the above rule:</p>

<pre>    S ::= A B C .
</pre>
<p>In this completion example, the symbol <b>C</b> is the predot symbol.</p>
<p>When the dot is before the first symbol of the RHS, the rule is called a <b>prediction</b>. Here is the prediction of the rule we've been using for our examples:</p>

<pre>    S ::= . A B C
</pre>
<p>In predictions, there is no predot symbol.</p> <h2>Choicepoints</h2>
<p>Informally a <b>choicepoint</b> is a place where the parser can decide among one or more <b>parse choices</b>. A choicepoint can be thought of either a set of parse choices, or as the tuple of the properties which all the parse choices for the choicepoint must have in common.</p>
<p>For a choicepoint to work, all the choices must have enough in common that each of them could be replaced with any other. Thought of as a tuple of properties, a choicepoint is a triple: &quot;(dp, start, current)&quot;. In this triple,</p>
<ul> <li>&quot;dp&quot; is a dotted rule. The predot symbol of &quot;dp&quot; is the <b>predot symbol</b> of the choicepoint -- if &quot;dp&quot; is a prediction, there is no predot symbol. The rule of &quot;dp&quot; is the <b>rule</b> of the choicepoint. The dot position of &quot;dp&quot; is the <b>dot position</b> of the choicepoint.</li> <li>&quot;start&quot; is the lexeme location where the dotted rule begins. &quot;start&quot; is sometimes called the <b>origin</b> of the choicepoint.</li> <li>&quot;current&quot; is the lexeme location corresponding to the dot in &quot;dp&quot;. &quot;current&quot; is sometimes called the &quot;current location&quot; of the choicepoint.</li>
</ul>
<p>The choicepoint is a prediction choicepoint if &quot;dp&quot; is a prediction. The choicepoint is a token choicepoint if it is not a prediction choicepoint and the predot symbol of &quot;dp&quot; is a token symbol. The choicepoint is a rule choicepoint if it is not a prediction choicepoint and the predot symbol of &quot;dp&quot; is the LHS of a rule. (Token symbols are never the LHS of a rule, and vice versa.)</p> <h2>Parse choices</h2>
<p>As mentioned, a choicepoint can be seen as a set of one or more <b>parse choices</b>. From the point of view of the individual parse trees, the traversal is top-down and left-to-right.</p>
<p>Often, there is only one parse choice. When there is only one parse choice, the choicepoint is said to be <b>trivial</b>. Prediction and token choicepoints are always trivial. If all of the choicepoints of a parse are trivial, the parse is unambiguous.</p>
<p>Every rule choicepoint, and therefore every non-trivial choicepoint, has a set of parse choices associated with it. For a rule choicepoint, each parse choice is a duple: &quot;(predecessor, cause)&quot;, where &quot;cause&quot; and &quot;predecesor&quot; are also choicepoints. The first element of the duple is the <b>predecessor choicepoint</b>, or <b>predecessor</b>, of the parse choice. The second element of the duple is the <b>cause choicepoint</b>, or <b>cause</b> of the parse choice.</p>
<p>Let &quot;res&quot; be a rule choicepoint and let &quot;(pred, cuz)&quot; be one of the parse choices of &quot;res&quot;. Then we say that &quot;res&quot; is the <b>result</b> of &quot;cuz&quot; and &quot;pred&quot;; and we say that &quot;cuz&quot; is one of the <b>causes</b> of &quot;res&quot;.</p>
<p>The predecessor of a parse choice represents a portion of the parse that &quot;leads up to&quot; the cause. The predecessor of a parse choice plays no role in ranking decisions, and this document will mostly ignore predecessors.</p> <h2>Causes</h2>
<p>Since it is a choicepoint, a cause choicepoint must also be a triple. Let the result of &quot;cuz&quot; be &quot;res&quot;. Let the triple for for &quot;cuz&quot; be &quot;(cuz-dp, cuz-origin, cuz-current)&quot;. Let the triple for for &quot;res&quot; be &quot;(res-dp, res-origin, res-current)&quot;.</p>
<p>If &quot;res&quot; is the result of &quot;cuz&quot;, then</p>
<ul> <li>&quot;cuz-current&quot; is always the same as &quot;res-current&quot;. In other words, the current location of &quot;cuz&quot; is the same as the current location of &quot;res&quot;.</li> <li>&quot;cuz-origin&quot; is before &quot;res-current&quot;. In other words, the origin of &quot;cuz&quot; is before the current location of &quot;res&quot;.</li> <li>&quot;cuz-origin&quot; is at or after &quot;res-origin&quot;. In other words, the origin of &quot;cuz&quot; is at or after the origin of &quot;res&quot;. While it is not always properly between &quot;res-origin&quot; and &quot;res-current&quot;, &quot;cuz-origin&quot; is always in the range bounded by &quot;res-origin&quot; on one side, and by &quot;res-current&quot; on the other. &quot;cuz-origin&quot; can therefore be thought of as &quot;in the middle&quot; of the parse choice. For this reason, &quot;cuz-origin&quot; is often called the <b>middle location</b> of the parse choice.</li> <li>The dotted rule of &quot;cuz&quot; will be a completion.</li> <li>The LHS of the dotted rule of &quot;cuz&quot; will be the predot symbol of &quot;res&quot;.</li>
</ul>
<p>Summing up the above, the causes of a rule choicepoint vary only by middle position and rule RHS. The causes of a rule choicepoint always share the same current lexeme location and rule LHS, and their dotted rules are always completions.</p> <h2>Rank is by Cause</h2>
<p>The rank of a parse choice is that of its cause. The rank of a cause is the rank of its rule. Therefore, the rank of a parse choice is the rank of the rule of its cause. That last sentence is the most important sentence of this document, so we will repeat it:</p>

<pre>    The rank of a parse choice is
    the rank of the rule of its cause.
</pre> <h2>Motivation</h2>
<p>By the definition of the previous section, the rule of the choicepoint itself plays no direct role in ranking. Instead, the ranking is based on the rules of one of the choicepoint's child nodes. At first, this may seem unnecessarily roundabout, and even counter-intuitive, but on reflection, it will make sense.</p>
<p>Ranking cannot be based directly on the rank of the choicepoint's rule because every parse choice for that choicepoint shares the choicepoint's rule. We have not examined the internal structure of predecessors, but ranking is not based on them for the same reason: the rule of a predecessor is always the same as the rule of its result choicepoint, and therefore the rule of its predecessor is the same for every parse choice of a choicepoint.</p>
<p>On the other hand, the causes of parse choices can and often do differ in their rules. Therefore ranking is based on the rules of the causes of a choicepoint.</p>
<p>Note that ranking is only by <b>direct</b> causes. It might reasonably be asked, why not, at least in the case of a tie, look at causes of causes. Or why not resolve ties by looking at causes of predecessors?</p>
<p>Marpa's built-in rule ranking was chosen to be the most powerful system that could be implemented with effectively zero cost. Ranking by direct causes uses only information that is quickly and directly available, so that its runtime cost is probably not measurable.</p>
<p>Complexity was also an issue. If indirect causes are taken into account, we would need to specify which causes, and under what circumstances they are used. Only causes of causes? Or causes of predecessors? Depth-first, or breadth-first? Only in case of ties, or using a more complex metric? To arbitrary depth, or using a traversal that is cut off at some point?</p>
<p>Ranking by direct causes only means the answer to all of these questions is as simple as it can be. Once we get into analyzing the synopsis grammar in detail, the importance of simplicity will become clear.</p>
<p>To be sure, there are apps whose requirements justify extra overhand and extra complexity. For these apps, Marpa's ASF's allow full generality in ranking.</p> <h2>Examples</h2>
<p>Our examples in this document will look at the ranked grammar in the synopsis, and at minor variations of it.</p> <h3>Longest highest, version 1</h3>
<p>We will first consider the example as it is given in the synopsis:</p>

<pre>  :discard ~ ws; ws ~ [\s]+
  :default ::= action =&gt; ::array
  Top ::= List action =&gt; main::group
  List ::= Item3 rank =&gt; 3
  List ::= Item2 rank =&gt; 2
  List ::= Item1 rank =&gt; 1
  List ::= List Item3 rank =&gt; 3
  List ::= List Item2 rank =&gt; 2
  List ::= List Item1 rank =&gt; 1
  Item3 ::= VAR '=' VAR action =&gt; main::concat
  Item2 ::= VAR '='     action =&gt; main::concat
  Item1 ::= VAR         action =&gt; main::concat
  VAR ~ [\w]+
</pre>
<p><i>Longest highest ranking</i></p>
<p>The DSL in the synopsis ranks its items &quot;longest highest&quot;. Here &quot;items&quot; are represented by the symbols, &quot;&lt;Item3&gt;&quot;, &quot;&lt;Item2&gt;&quot; and &quot;&lt;Item1&gt;&quot;. The &quot;longest&quot; choice is considered to be the one with the most lexemes. Working this idea out for this grammar, we see that the items should rank, from highest to lowest: &quot;&lt;Item3&gt;&quot;, &quot;&lt;Item2&gt;&quot; and &quot;&lt;Item1&gt;&quot;.</p>
<p><i>The non-trivial choicepoints</i></p>
<p>Several examples and their results are shown in the synopsis. If you study the grammar, you will see that the non-trivial choicepoints will be for the dotted rules:</p>

<pre>    Top ::= List .
    List ::= List . Item3
    List ::= List . Item2
    List ::= List . Item1
</pre>
<p>The above are all of the potential dotted rules for <b>result</b> choicepoints.</p>
<p><i>The cause choicepoints</i></p>
<p>In all of these dotted rules, the predot symbol is &quot;&lt;List&gt;&quot;. Recall that cause choicepoints are always completions. Since the predot symbol of all the non-trivial choicepoints is &quot;&lt;List&gt;&quot;, the dotted rule of a cause of the non-trivial choicepoints may be any of</p>

<pre>    List ::= Item1 .
    List ::= Item2 .
    List ::= Item3 .
    List ::= List Item1 .
    List ::= List Item2 .
    List ::= List Item3 .
</pre>
<p>In fact, if we study the grammar more closely, we will see that the only possible ambiguity is in the sequence of items, and that ambiguities always take the form &quot;&quot;(v=)(v)&quot;&quot; versus &quot;&quot;(v=v)&quot;&quot;. Therefore the only causes of non-trivial parse choices are</p>

<pre>    List ::= Item3 .
    List ::= Item1 .
    List ::= List Item3 .
    List ::= List Item1 .
</pre>
<p><i>The first non-trivial choicepoints</i></p>
<p>Further study of the grammar shows that the first non-trivial choice must be between two parse choices with these cause choicepoints:</p>

<pre>    List ::= Item3 .
    List ::= Item1 .
</pre>
<p>The rule &quot;List ::= Item3&quot; has rank 3, and it obviously outranks the rule &quot;List ::= Item1&quot;, which has rank 1. Our example uses &quot;high_rank_only&quot; ranking, and our example therefore will leave only this choice:</p>

<pre>    List ::= Item3 .
</pre>
<p>With only one choice left, the resulting choicepoint becomes trivial, and, as defined above, that remaining choice is &quot;longest&quot;, and therefore the correct one for the &quot;longest highest&quot; ranking.</p>
<p><i>The second and subsequent non-trivial choicepoints</i></p>
<p>We've looked at only the first non-trivial choice for our example code. Again examining the grammar, we see that the second and subsequent non-trivial choices will all be between parse choices whose causes have these two dotted rules:</p>

<pre>    List ::= List Item3 .
    List ::= List Item1 .
</pre>
<p>The rule &quot;List ::= List Item3&quot; has rank 3, and it obviously outranks the rule &quot;List ::= List Item1&quot;, which has rank 1. Our example uses &quot;high_rank_only&quot; ranking, and our example therefore will leave only this choice:</p>

<pre>    List ::= List Item3 .
</pre>
<p><i>Conclusion</i></p>
<p>We have now shown that our example will reduce all choicepoints to a single choice, one which is consistent with &quot;longest highest&quot; ranking. Since all choicepoints are reduced to a single choice, the ranked grammar in unambiguous.</p>
<p>This analysis made a lot of unstated assumptions. Below, there is a &quot;Proof of correctness&quot;. It deals with this same example, but proceeds much more carefully.</p> <h3>Shortest highest, version 1</h3>
<p>Here we see the grammar of the synopsis, reworked for a &quot;shortest highest&quot; ranking. &quot;Shortest highest&quot; is the reverse of &quot;longest highest&quot;.</p>

<pre>  :discard ~ ws; ws ~ [\s]+
  :default ::= action =&gt; ::array
  Top ::= List action =&gt; main::group
  List ::= Item3 rank =&gt; 1
  List ::= Item2 rank =&gt; 2
  List ::= Item1 rank =&gt; 3
  List ::= List Item3 rank =&gt; 1
  List ::= List Item2 rank =&gt; 2
  List ::= List Item1 rank =&gt; 3
  Item3 ::= VAR '=' VAR action =&gt; main::concat
  Item2 ::= VAR '='     action =&gt; main::concat
  Item1 ::= VAR         action =&gt; main::concat
  VAR ~ [\w]+
</pre>
<p>Here are what the results will look like for &quot;shortest highest&quot;.</p>

<pre>    my @tests = (
        [ 'a',                 '(a)', ],
        [ 'a = b',             '(a=)(b)', ],
        [ 'a = b = c',         '(a=)(b=)(c)', ],
        [ 'a = b = c = d',     '(a=)(b=)(c=)(d)', ],
        [ 'a = b c = d',       '(a=)(b)(c=)(d)' ],
        [ 'a = b c = d e =',   '(a=)(b)(c=)(d)(e=)' ],
        [ 'a = b c = d e',     '(a=)(b)(c=)(d)(e)' ],
        [ 'a = b c = d e = f', '(a=)(b)(c=)(d)(e=)(f)' ],
    );
</pre>
<p>The reader who wants an example of a ranking scheme to work out for themselves may find this one suitable. The reasoning will very similar to that for the &quot;longest highest&quot; example, just above.</p> <h3>Longest highest, version 2</h3>
<p>The previous examples have shown the rule involved in parse ranking in &quot;spelled out&quot; form. In fact, a more compact form of the grammar can be used, as shown below for &quot;longest highest&quot; ranking.</p>

<pre>  :discard ~ ws; ws ~ [\s]+
  :default ::= action =&gt; ::array
  Top ::= List action =&gt; main::group
  List ::= Item rank =&gt; 1
  List ::= List Item rank =&gt; 0
  Item ::= VAR '=' VAR rank =&gt; 3 action =&gt; main::concat
  Item ::= VAR '='     rank =&gt; 2 action =&gt; main::concat
  Item ::= VAR         rank =&gt; 1 action =&gt; main::concat
  VAR ~ [\w]+
</pre> <h3>Shortest highest, version 2</h3>
<p>This is the grammar for &quot;shortest highest&quot;, in compact form:</p>

<pre>  :discard ~ ws; ws ~ [\s]+
  :default ::= action =&gt; ::array
  Top ::= List action =&gt; main::group
  List ::= Item rank =&gt; 0
  List ::= List Item rank =&gt; 1
  Item ::= VAR '=' VAR rank =&gt; 1 action =&gt; main::concat
  Item ::= VAR '='     rank =&gt; 2 action =&gt; main::concat
  Item ::= VAR         rank =&gt; 3 action =&gt; main::concat
  VAR ~ [\w]+
</pre>
<p>Again, the reader looking for simple examples to work out for themselves may want to rework the argument given above for the &quot;spelled out&quot; examples for the compact examples.</p> <h2>Alternatives to Ranking</h2> <h3>Reimplementation as pure BNF</h3>
<p>It is generally better, when possible, to write a language as BNF, instead of using ranking. The advantage of using BNF is that you can more readily determine exactly what language it is that you are parsing: Ranked grammars make look easier to analyze at first glance, but the more you look at them the more tricky you realize they are.</p>
<p>These &quot;pure BNF&quot; reimplementations rely on an observation used in the detailed proof of the ranked BNF example: The parse string becomes easier to analyze when you see it as a sequence of &quot;var-bounded&quot; substrings, where &quot;var-bounded&quot; means the substring is delimited by the start of the string, the end of the string, or the fencepost between two &quot;&lt;VAR&gt;&quot; lexemes.</p>
<p><i>Longest highest as pure BNF</i></p>
<p>Here is the &quot;longest highest&quot; example, reimplemented as BNF:</p>

<pre>  :discard ~ ws; ws ~ [\s]+
  :default ::= action =&gt; ::array
  Top            ::= Max_Boundeds action =&gt; main::group
  Top            ::= Max_Boundeds Unbounded action =&gt; main::group
  Top            ::= Unbounded action =&gt; main::group
  Max_Boundeds   ::= Max_Bounded+
  Max_Bounded    ::= Eq_Finals Var_Final3
  Max_Bounded    ::= Var_Final
  Unbounded      ::= Eq_Finals
  Eq_Finals      ::= Eq_Final+
  Var_Final      ::= Var_Final3 | Var_Final1
  Var_Final3     ::= VAR '=' VAR action =&gt; main::concat
  Eq_Final       ::= VAR '='     action =&gt; main::concat
  Var_Final1     ::= VAR         action =&gt; main::concat
  VAR ~ [\w]+
</pre>
<p><i>Shortest highest as pure BNF</i></p>
<p>We can also reimplement the &quot;shortest highest&quot; example as BNF. One of the advantages of a BNF (re)implementation, is that it often clarifies the grammar. For example in this case, we note that the DSL rule</p>

<pre>  Var_Final3     ::= VAR '=' VAR action =&gt; main::concat
</pre>
<p>is, in fact, never used. We therefore omit it:</p>

<pre>  :discard ~ ws; ws ~ [\s]+
  :default ::= action =&gt; ::array
  Top            ::= Max_Boundeds action =&gt; main::group
  Top            ::= Max_Boundeds Unbounded action =&gt; main::group
  Top            ::= Unbounded action =&gt; main::group
  Max_Boundeds   ::= Max_Bounded+
  Max_Bounded    ::= Eq_Finals Var_Final
  Max_Bounded    ::= Var_Final
  Unbounded      ::= Eq_Finals
  Eq_Finals      ::= Eq_Final+
  Eq_Final       ::= VAR '='     action =&gt; main::concat
  Var_Final      ::= VAR         action =&gt; main::concat
  VAR ~ [\w]+
</pre> <h3>Abstract Syntax Forests (ASFs)</h3>
<p>Ranking can also be implemented using Marpa's abstract syntax forests. ASFs are likely to be less efficient than the built in ranking, but they are a more general and powerful solution.</p> <h2>Comparison with PEG</h2>
<p>For those familiar with PEG, Marpa's ranking may seem familiar. In fact, Marpa's ranking can be seen as a &quot;better PEG&quot;.</p>
<p>A PEG specification looks like a BNF grammar. It is a common misconception that a PEG specification implements the same language that it would if interpreted as pure, unranked BNF. This is the case only when the grammar is <b>LL</b>(1) -- in other words, rarely in practical use.</p>
<p>Typically, a PEG implementer thinks their problem out in BNF, perhaps ordering the PEG rules to resolve a few of the choices, and then twiddles the PEG specification until the test suite passes. This results in a parser whose behavior is to a large extent unknown.</p>
<p>Marpa with ranking allows a safer form of PEG-style parsing. Both Marpa's DSL and PEG allow the implementer to specify any context-free grammar, but Marpa parses all context-free grammars correctly, while PEG only correctly parses a small subset of the context-free grammars and fakes the rest.</p>
<p>In Marpa, the implementer of a ranked grammar can work systematically. He can first write a &quot;superset grammar&quot;, and then &quot;sculpt&quot; it using ranks until he has exactly the language he wants. At all points, the superset grammar will act as a &quot;safety net&quot;. That is, ranking or no ranking, Marpa returns no parse trees that are not specified by the BNF grammar.</p>
<p>This &quot;sculpted superset&quot; is more likely to result in a satisfactory solution than the PEG approach. The PEG specification, re-interpreted as pure BNF, will usually only parse a subset of what the implementer needs, and the implementer must use ranks to &quot;stretch&quot; the grammar to describe what he has in mind.</p>
<p>Ranking is not as predictable as specifying BNF. The &quot;safety net&quot; provided by Marpa's &quot;sculpted superset&quot; guards against over-liberal parsing. This is important: over-liberal parsing can be a security loophole, and bugs caused by over-liberal parsing have been the topic of security advisories.</p>
<p>Determining the exact language parsed by a ranked grammar in PEG is extremely hard -- a small specialist literature has looked at this subject. Most implementers don't bother trying -- when the test suite passes, they consider the PEG implementation complete.</p>
<p>Ranking's effect is more straightforward in Marpa. Above, we showed very informally that the example in our synopsis does what it claims to do -- that the parses returned are actually, and only, those desired. A more formal proof is given below.</p>
<p>Since Marpa parses all context-free grammars, and Marpa parses most unambiguous grammars in linear time, Marpa often parses your language efficiently when it is implemented as pure BNF, without rule ranking. As one example, the ranked grammar in the synopsis can be reimplemented as pure unranked BNF. Where it is possible to convert your ranked grammar to a pure BNF grammar, that will usually be the best and safest choice.</p> <h2>Details</h2>
<p>This section contains additional explanations, not essential to understanding the rest of this document. Often they are formal or mathematical. While some people find these helpful, others find them distracting, which is why they are segregated here.</p> <h3>Earley parsing</h3>
<p>In this section we assume that the reader is comfortable reading and analyzing BNF. We will often use the basic theorem of Earley parsing. As a reminder, the theorem states that an instance of a dotted rule is present in a parse, if and only if that instance is valid for the input so far. More formally:</p>
<p><b>(EARLEY)</b>: Let &quot;G&quot; be a grammar. Let &quot;Syms&quot; be the set of symbols in &quot;G&quot; and let exactly one of the symbols in &quot;Syms&quot; be distinguished as the &quot;start symbol&quot;. Call the &quot;start symbol&quot;, &quot;&lt;Start&gt;&quot;.</p>
<p>Let &quot;Terms&quot; be a subset of &quot;Syms&quot; called the &quot;terminals&quot; of &quot;G&quot;. Let &quot;W&quot; be a string of symbols from &quot;Terms&quot;. Let &quot;W[i]&quot; be the &quot;i&quot;'th terminal of &quot;W&quot;, so that the first terminal of &quot;W&quot; is &quot;W[1]&quot;.</p>
<p>Where &quot;alpha&quot; and &quot;beta&quot; are sequences of symbols in &quot;Syms&quot;, let &quot;alpha =&gt; beta&quot; mean that &quot;alpha&quot; derives &quot;beta&quot; in grammar &quot;G&quot; in zero or more steps.</p>
<p>In this theorem, let &quot;alpha&quot;, &quot;beta&quot;, &quot;gamma&quot;, &quot;delta&quot; be sequences of zero or more symbols in &quot;Syms&quot;.</p>
<p>Theorem: These two statement sets are equivalent:</p>
<p>Statement set 1 is true if and only if we have all of the following:</p>
<p>1a. &quot;eitem&quot; is an instance of a dotted rule, which we will treat as a triple: &quot;dp, origin, current&quot;. In the literature, a triple of this form is also called an &quot;Earley item&quot;.</p>
<p>1b. &quot;dp&quot; is the dotted rule &quot;&lt;A&gt; ::= beta . gamma&gt;&quot;.</p>
<p>Statement set 2 is true if and only if we have all of the following:</p>
<p>2a. &quot;alpha =&gt; W[1] ... W[origin]&quot;</p>
<p>2b. &quot;beta =&gt; W[origin+1] .. W[current]&quot;</p>
<p>2c. &quot;&lt;Start&gt; =&gt; alpha &lt;A&gt; delta&quot;</p>
<p>The proof is omitted. It can be found in Jay Earley's thesis, in his original paper, and in Aho and Ullmann's 1972 textbook.</p> <h3>Proof of correctness</h3>
<p>Let &quot;G&quot; be the grammar in the Marpa DSL synopsis, Let &quot;W&quot; be a string, and let &quot;ps-pure&quot; be the set of parses allowed by &quot;G&quot;, treated as if it was pure unranked BNF. Let &quot;ps-ranked&quot; be the set of parses allowed by the &quot;G&quot; after ranking is taken into account.</p>
<p>We will say string &quot;W&quot; is valid if and only if &quot;ps-pure&quot; is non-empty. We will say that a parse set is &quot;unambiguous&quot; if and only if it contains at most one parse.</p>
<p>In the less formal discussion above, we took an intuitive approach to the idea of &quot;longest highest&quot;, one which made the unstated assumption that optimizing for &quot;longest highest&quot; locally would also optimize globally. Here we make our idea of &quot;longest highest&quot; explicit and justify it.</p>
<p>What &quot;longest highest&quot; means locally is reasonably obvious -- if &quot;item3&quot; has more lexemes than &quot;item1&quot;, then &quot;item3&quot; is &quot;longer&quot; than &quot;item1&quot;. It is less clear what it means globally. Items might overlap, so that optimizing locally might make the parse as a whole suboptimal.</p>
<p>We will define a &quot;longest highest&quot; parse of &quot;W&quot; as one of the parses of &quot;W&quot; with the fewest &quot;items&quot;. This is based on the observations that &quot;W&quot; is fixed in length; and that, if items are longer, fewer of them will fit into &quot;W&quot;.</p>
<p>More formally, let &quot;p&quot; be a parse, and let &quot;ps&quot; be a parse set. Let Items(p) be the number of items in &quot;p&quot;. Let Items(ps), be the minimum number of items of any parse in &quot;ps&quot;. Then, if &quot;lh&quot; is a parse in &quot;ps&quot; and if, for every parse &quot;p&quot; in parse set &quot;ps&quot;, &quot;Items(lh) &lt;= Items(p)&quot;, we say that &quot;lh&quot; is a &quot;longest highest&quot; parse.</p>
<p>To conveniently represent token strings we will represent them as literal strings where &quot;&quot;v&quot;&quot; stands for a &quot;&lt;VAR&gt;&quot; lexemes and equal signs represent themselves. For example, we might represent the token string</p>

<pre>    &lt;VAR&gt; = &lt;VAR&gt;
</pre>
<p>as the string</p>

<pre>    v=v
</pre>
<p><b>Theorem</b>: If &quot;W&quot; is a valid string, &quot;ps-ranked&quot; contains exactly one parse, and that parse is the &quot;longest highest&quot; parse.</p>
<p><b>Proof</b>: Recall that a Marpa &quot;high_rank_only&quot; parse first parses according to the pure unranked BNF, and then prunes the parse using ranking.</p>
<p><b>Part 1</b>: We will first examine &quot;ps-pure&quot;, the parse set which results from the pure BNF phase.</p>
<p><b>(1) &quot;Item&quot;</b>: An &quot;item&quot; will means an instance of one of the symbols &quot;Item1&quot;, &quot;Item2&quot; or &quot;Item3&quot;. When we want to show a token string's division into items, we will enclose them in parentheses. For example &quot;&quot;(v=)(v=)(v)&quot;&quot; will indicate that the token string is divided into 3 items; and &quot;&quot;(v=)(v=v)&quot;&quot; will represent the same token string divided into 2 items.</p>
<p><b>(2) &quot;Factoring&quot;</b>: Analyzing the grammar &quot;G&quot;, we see that it is a sequence of items, and that &quot;G&quot; is ambiguous for a string &quot;W&quot; if and only if that string divides into items in more than one way. We will call a division of &quot;W&quot; into items a &quot;factoring&quot;.</p>
<p><b>(3) &quot;Independence&quot;</b>: Let &quot;seq1&quot; and &quot;seq2&quot; be two factorings of &quot;W&quot; into items. Let &quot;first&quot; and &quot;last&quot; be two lexeme locations such that &quot;first &lt;= last&quot;.</p>
<p>Let &quot;sub1&quot; be a subsequence of one or more items of &quot;seq1&quot; that starts at &quot;first&quot; and ends at &quot;last&quot;. Similarly, let &quot;sub2&quot; be a subsequence of one or more items of &quot;seq2&quot; that starts at &quot;first&quot; and ends at &quot;last&quot;. Let &quot;seq3&quot; be the result of replacing &quot;sub1&quot; in &quot;seq1&quot; with &quot;sub2&quot;. Then, because &quot;G&quot; is a context free grammar, &quot;seq3&quot; is also a factoring of &quot;W&quot;.</p>
<p>As an example, Let &quot;W&quot; be &quot;v=vv=v&quot;, let &quot;seq1&quot; be &quot;(v=v)(v=v)&quot; and let &quot;seq2&quot; be &quot;(v=)(v)(v=)(v)&quot;. Let &quot;first&quot; be 4 and &quot;last&quot; be 6, so that &quot;sub1&quot; is &quot;(v=v)&quot; and &quot;sub2&quot; is &quot;(v=)(v)&quot;. Then &quot;seq3&quot; is &quot;(v=v)(v=)(v)&quot;. We claimed that &quot;seq3&quot; must be a factoring of &quot;W&quot;, and we can see that our claim is correct.</p>
<p><b>(4)</b>: Recall the discussion of lexeme fenceposts. We will say that a lexeme fencepost &quot;fp&quot; is a &quot;factoring barrier&quot; if it is not properly contained in any item. More formally, let First(it1) be first lexeme location of an item &quot;it1&quot;, and let Last(it1) be last lexeme location of &quot;it1&quot;. Let &quot;i&quot; be a lexeme fencepost &quot;i&quot; such that, for every item &quot;it&quot;, either &quot;i &lt;= First(it)&quot; or &quot;i &gt; Last(it)&quot;. Then lexeme fencepost &quot;i&quot; is a factoring barrier.</p>
<p><b>(5)</b>: Where &quot;|W|&quot; is the length of &quot;W&quot;, we can see from (4) that fencepost &quot;|W|&quot; is a factoring barrier.</p>
<p><b>(6)</b>: Also from (4) we see that lexeme fencepost 0 is a factoring barrier.</p>
<p><b>(7)</b>: Let a &quot;subfactoring&quot; be a sequence of items bounded by factoring barriers.</p>
<p><b>(8)</b>: Let a &quot;minimal subfactoring&quot; be a subfactoring which does not properly contain any factoring barriers. From (5) and (6) we can see that &quot;W&quot; can be divided into one or more minimal subfactorings.</p>
<p><b>(9)</b>: We can see from &quot;G&quot; that two &quot;VAR&quot;s never occur together in the same item. This means that wherever we do find two &quot;VAR&quot;s in a row, the lexeme fencepost between them is a factoring barrier.</p>
<p><b>(10)</b>: No item begins with an equal sign (&quot;&quot;=&quot;&quot;). Every item begins with a &quot;&lt;VAR&gt;&quot; token.</p>
<p><b>(11)</b>: Every minimal subfactoring starts with a &quot;&lt;VAR&gt;&quot; token. This is because every subfactoring starts with an item, and from (10).</p>
<p><b>(12)</b>: Every minimal subfactoring start with a &quot;&lt;VAR&gt;&quot; token and alternates equal signs and &quot;&lt;VAR&gt;&quot; lexemes: that is, it has the pattern &quot;&quot;v=v=v= ...&quot;&quot;. This follows from (9) and (11).</p>
<p><b>(13)</b>: We will call a minimal subfactoring &quot;var-bounded&quot; or simply &quot;bounded&quot; if it starts and ends with a &quot;&lt;VAR&gt;&quot; token. By (12), this means that it has the pattern &quot;&quot;v=v=v= ... v&quot;&quot;.</p>
<p><b>(14)</b>: We will call a minimal subfactoring &quot;var-unbounded&quot; or simply &quot;unbounded&quot; if it is not var-bounded. By (12), this means that it has the pattern &quot;&quot;v=v= ... v=&quot;&quot;.</p>
<p><b>(15)</b>: If a &quot;&lt;Item1&gt;&quot; or &quot;&lt;Item3&gt;&quot; occurs in a minimal subfactoring, it is the last item in that subfactoring.</p>
<p>To show (15), assume for a reductio ad absurdam there is a minimal subfactoring with a non-final &quot;&lt;Item1&gt;&quot; or &quot;&lt;Item3&gt;&quot;. Call that subfactoring &quot;f&quot;, and call that item, &quot;it1&quot;.</p>
<p><b>(15a)</b>: Both &quot;&lt;Item1&gt;&quot; and &quot;&lt;Item3&gt;&quot; end with a &quot;&lt;VAR&gt;&quot; token, so that &quot;it1&quot; ends in a &quot;&lt;VAR&gt;&quot; token.</p>
<p><b>(15b)</b>: Since &quot;it1&quot;, by assumption for the reductio, is non-final, there is a next item. Call the next item &quot;it2&quot;.</p>
<p><b>(15c)</b>: By (10), all items start with &quot;&lt;VAR&gt;&quot; lexemes, so that &quot;it2&quot; starts with a &quot;&lt;VAR&gt;&quot; token.</p>
<p><b>(15d)</b>: From (15a) and (15c), we know that &quot;it1&quot; ends with a &quot;&lt;VAR&gt;&quot; token and &quot;it2&quot; starts with a &quot;&lt;VAR&gt;&quot; token, so that there are two &quot;&lt;VAR&gt;&quot; lexemes at the fencepost between &quot;it1&quot; and &quot;it2&quot;.</p>
<p><b>(15e)</b>: From (9) and (15d), there is a factoring barrier at the fencepost between &quot;it1&quot; and &quot;it2&quot;.</p>
<p><b>(15f)</b>: All items, including &quot;it1&quot; and &quot;it2&quot; and of non-zero length so that, from (15e), we know that the fencepost between &quot;it1&quot; and &quot;it2&quot; is properly inside subfactoring &quot;f&quot;.</p>
<p><b>(15g)</b>: From (15f) we see that there is a factoring barrier properly inside &quot;f&quot;. But &quot;f&quot; is assumed for the reductio to be minimal and therefore cannot properly contain a factoring barrier.</p>
<p><b>(15h)</b>: (15g) shows the reductio, and allows us to conclude that, if &quot;f&quot; contains an &quot;&lt;Item1&gt;&quot; or an &quot;&lt;Item3&gt;&quot;, that item must be the final item. This is what we needed to show for (15).</p>
<p><b>(16)</b>: By (3), every minimal subfactoring is independent -- in other words, no ambiguity crosses factoring barriers. So we narrow our consideration of ambiguities to two cases: ambiguities in unbounded minimal subfactorings, and ambiguities in bounded minimal subfactorings.</p>
<p><b>(17)</b>: Every unbounded minimal subfactoring is unambiguous. To show (17), let &quot;u&quot; be an unbounded minimal subfactoring. It follows from the definition of unbounded minimal subfactoring (14), that &quot;u&quot; ends in an equal sign. Both &quot;&lt;Item1&gt;&quot; and &quot;&lt;Item3&gt;&quot; end in &quot;&lt;VAR&gt;&quot; lexemes, so that no &quot;&lt;Item1&gt;&quot; or &quot;&lt;Item3&gt;&quot; can be the last item in &quot;u&quot;. Therefore, by (15), there is no &quot;&lt;Item1&gt;&quot; or &quot;&lt;Item3&gt;&quot; item in &quot;u&quot;. This means that every item in &quot;u&quot; is an &quot;&lt;Item2&gt;&quot; item. This in turn means that &quot;u&quot; is unambiguous, which shows (17).</p>
<p><b>(18)</b>: Every bounded minimal subfactoring parses either as a sequence of &quot;Item2&quot;'s followed by an &quot;Item1&quot;; or as as a sequence of &quot;Item2&quot;'s followed by an &quot;Item3&quot;. This follows from (1), (13) and (15).</p>
<p><b>(19)</b>: From (16), (17) and (18) it follows that every ambiguity between subfactorings is between bounded subfactorings whose divisions into items take the two forms</p>
<p>&quot;&quot;(v=) ... (v=) (v)&quot;&quot;</p>
<p>and</p>
<p>&quot;&quot;(v=) ... (v=v)&quot;&quot;</p>
<p><b>Part 2</b>: We have now shown how pure BNF parsing works for the grammar in the synopsis. We next show the consequences of ranking.</p>
<p><b>(20)</b>: A completed instance of &quot;List ::= Item1&quot; can only be found at lexeme location 1. We know this from &quot;G&quot; and (EARLEY).</p>
<p><b>(21)</b>: A completed instance of &quot;List ::= List Item1&quot; can only be found at lexeme location 2 or after. We know this from &quot;G&quot; and (EARLEY).</p>
<p><b>(22)</b> At most one dotted rule with &quot;Item1&quot; as its last item appears in a cause at any choicepoint. We know this because all choices of a choicepoint must be completions with the same current location, and from (20) and (21).</p>
<p><b>(23)</b>: A completed instance of &quot;List ::= Item3&quot; can only be found at lexeme location 3. We know this from &quot;G&quot; and (EARLEY).</p>
<p><b>(24)</b>: A completed instance of &quot;List ::= List Item3&quot; can only be found at lexeme location 4 or after. We know this from &quot;G&quot; and (EARLEY).</p>
<p><b>(25)</b> At most one dotted rule with &quot;Item3&quot; as its last item appears in a cause at any choicepoint. We know this because all choices of a choicepoint must be completions with the same current location, and from (23) and (24).</p>
<p><b>(26)</b>: Consider the ambiguity shown in (19) and let &quot;current&quot; be the lexeme fencepost at its end. An item also ends at &quot;current&quot; so from &quot;G&quot; and (EARLEY), we know that there is at least one dotted rule instance whose predot symbol is &quot;List&quot; and whose current location is &quot;current&quot;. The choicepoint can have one of these dotted rules:</p>

<pre>     Top ::= List .
     List ::= List . Item3
     List ::= List . Item2
     List ::= List . Item1
</pre>
<p>with location 0 as its origin and &quot;current&quot; as its current location. There may be more than one choicepoint fulfilling these criteria.</p>
<p>Of the choicepoints fulfilling the criteria, we arbitrarily pick one. We call this choicepoint &quot;result&quot;. We will see as we proceed that, while the choicepoints may have different dotted rules, our choice of one of them for &quot;result&quot; makes no difference in the ranking logic. The only properties of the &quot;result&quot; that we will use are dot position, predot symbol, and current location. These properties are the same regardless of which choicepoint we picked for &quot;result&quot;.</p>
<p><b>(27)</b>: Recall that the &quot;middle location&quot; of a choice is always the origin of its cause. From (26) we see that, for every possible rule in &quot;result&quot;, the predot symbol is the first symbol of the dotted rule. This means that the origin of the causes of &quot;result&quot; must be the same as the origin of &quot;result&quot;. From (26) we also know that the origin of &quot;result&quot; is always location 0. Therefore the origin of every one of the causes of &quot;result&quot; must be location 0. Therefore every one of the causes of &quot;result&quot; has the same middle location.</p>
<p><b>(28)</b>: From (26) and (27) we know that, if &quot;cuz&quot; is a cause of &quot;result&quot;, it has an origin at location 0; its current location is &quot;current&quot;; and its LHS is &quot;List&quot;. &quot;cuz&quot; may be any one of</p>

<pre>     List ::= Item3 .
     List ::= Item2 .
     List ::= Item1 .
     List ::= List Item3 .
     List ::= List Item2 .
     List ::= List Item1 .
</pre>
<p><b>(29)</b>: From (19) and (EARLEY) we know that dotted rules ending in &quot;Item2&quot; are not valid choices at location &quot;current&quot;.</p>
<p><b>(30)</b>: From (19), (22), (28) and (EARLEY) we know that exactly one of the following two dotted rules is the cause of a parse choice for &quot;result&quot;:</p>

<pre>     List ::= Item1 .
     List ::= List Item1 .
</pre>
<p><b>(31)</b>: From (19), (25), (28) and (EARLEY) we know that exactly one of the following two dotted rules is the cause of a parse choice for &quot;result&quot;:</p>

<pre>     List ::= Item3 .
     List ::= List Item3 .
</pre>
<p><b>(32)</b>: From (28), (29), (30) and (31) we know that we will have exactly two choices for &quot;result&quot;; that the final symbol of the cause in one will be &quot;Item1&quot;; and that the final symbol of the cause in the other will be &quot;Item3&quot;. From the grammar in the synopsis, we know that the cause ending in &quot;Item1&quot; will have rank 1; and that the cause ending in &quot;Item3&quot; will have rank 3. From this we see, since the ranking method is &quot;high_rank_only&quot;, that the choice whose final symbol is &quot;Item3&quot; will be the only one kept in &quot;P-ranked&quot;. We further see from (19) that this choice will have fewer items than the alternative.</p>
<p><b>(33)</b>: From (19) we know that there is at most one ambiguity per minimal subfactoring. From (16) we know that ambiguity resolutions of a minimal subfactoring are independent of the ambiguity resolutions in other minimal subfactorings. From (32) we know that every subfactoring in &quot;P-ranked&quot; has exactly one factoring, and that that factoring is the one with the fewest items. Therefore, &quot;P-ranked&quot; will contain exactly one parse, and that that parse will be &quot;longest highest&quot;.</p>
<p><b>QED</b>.</p> <h2>Copyright and License</h2>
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

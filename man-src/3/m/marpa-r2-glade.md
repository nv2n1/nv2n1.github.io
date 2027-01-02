---
title: "Marpa::R2::Glade(3)"
name: "marpa-r2-glade"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marpa-r2-glade/"
description: "Marpa::R2::Glade – Low-level interface to Marpa's Abstract Syntax Forests (ASF's)"
---

<p>Marpa::R2::Glade - Low-level interface to Marpa's Abstract Syntax Forests (ASF's)</p> <h2>Synopsis</h2>
<pre><code>  my $grammar = Marpa::R2::Scanless::G-&gt;new(
      {   source =&gt; \(&lt;&lt;'END_OF_SOURCE'),
  :start ::= pair
  pair ::= duple | item item
  duple ::= item item
  item ::= Hesperus | Phosphorus
  Hesperus ::= 'a'
  Phosphorus ::= 'a'
  END_OF_SOURCE
      }
  );
  my $slr = Marpa::R2::Scanless::R-&gt;new( { grammar =&gt; $grammar } );
  $slr-&gt;read( \'aa' );
  my $asf = Marpa::R2::ASF-&gt;new( { slr =&gt; $slr } );
  die 'No ASF' if not defined $asf;
  my $output_as_array = asf_to_basic_tree($asf);
  my $actual_output   = array_display($output_as_array);</code></pre><p>The code for asf_to_basic_tree() represents a user-supplied call using the interface described below. An full example of asf_to_basic_tree(), which constructs a Perl array "tree", is given below. array_display() displays the tree in a compact form. The code for it is also given below. The return value of array_display() is as follows:</p><pre><code>    Glade 2 has 2 symches
      Glade 2, Symch 0, pair ::= duple
          Glade 6, duple ::= item item
              Glade 8 has 2 symches
                Glade 8, Symch 0, item ::= Hesperus
                    Glade 13, Hesperus ::= 'a'
                        Glade 15, Symbol 'a': "a"
                Glade 8, Symch 1, item ::= Phosphorus
                    Glade 1, Phosphorus ::= 'a'
                        Glade 17, Symbol 'a': "a"
              Glade 7 has 2 symches
                Glade 7, Symch 0, item ::= Hesperus
                    Glade 22, Hesperus ::= 'a'
                        Glade 24, Symbol 'a': "a"
                Glade 7, Symch 1, item ::= Phosphorus
                    Glade 9, Phosphorus ::= 'a'
                        Glade 26, Symbol 'a': "a"
      Glade 2, Symch 1, pair ::= item item
          Glade 8 revisited
          Glade 7 revisited</code></pre><h2>About this document</h2>
<p>This document describes the low-level interface to Marpa's abstract syntax forests (ASF's). It assumes that you are already familiar with the high-level interface. This low-level interface allows the maximum flexiblity in building the forest, but requires the application to do much of the work.</p> <h2>Ambiguity: factoring versus symches</h2>
<p>An abstract syntax forest (ASF) is similar to an abstract syntax tree (AST), but it has an additional ability -- it can represent an ambiguous parse. Ambiguity in a parse can come in two forms, and Marpa's ASF's treat the distinction as important. An ambiguity can be a symbolic choice (a symch), or a factoring. Symbolic choices are the kind of ambiguity that springs first to mind -- a choice between rules, or a choice between a rule and token. Factorings involve only one rule, but the RHS symbols of that rule divide the input up (&quot;factor it&quot;) in different ways. I'll give examples below.</p>
<p>Symches and factorings are treated separately, because they behave very differently:</p>
<ul> <li>Symches are less common than factorings.</li> <li>Factorings are frequently not of interest; symches are almost always of major interest.</li> <li>Symches usually have just a few alternatives; the possible number of factorings easily grows into the thousands.</li> <li>In the worst case, the number of symches is a constant that depends on size of the grammar. In the worst case, the number of factorings grows exponentially with the length of the string being factored.</li> <li>The constant limiting the number of symches will almost always be of manageable size. The number of factorings can grow without limit.</li>
</ul> <h3>An example of a symch</h3>
<p>Hesperus is Venus's traditional name as an evening star, and Phosphorus (aka Lucifer) is its traditional name as a morning star. For the grammar,</p>

<pre>    :start ::= planet
    planet ::= hesperus
    planet ::= phosphorus
    hesperus ::= venus
    phosphorus ::= venus
    venus ~ 'venus'
</pre>
<p>and the input string '&quot;venus&quot;', the forest would look like</p>

<pre>    Symbol #0 planet has 2 symches
      Symch #0.0
      GL2 Rule 0: planet ::= hesperus
        GL3 Rule 2: hesperus ::= venus
          GL4 Symbol venus: &quot;venus&quot;
      Symch #0.1
      GL2 Rule 1: planet ::= phosphorus
        GL5 Rule 3: phosphorus ::= venus
          GL6 Symbol venus: &quot;venus&quot;
</pre>
<p>Notice the tags of the form &quot;&quot;GLn&quot;&quot;, where <i>n</i> is an integer. These identify the glade. Glades will be described in detail below.</p>
<p>The rules allow the string '&quot;venus&quot;' to be parsed as either one of two planets: '&quot;hesperus&quot;' or '&quot;phosphorus&quot;', depending on whether rule 0 or rule 1 is used. The choice, at glade 2, between rules 0 and 1, is a symch.</p> <h3>An example of a factoring</h3>
<p>For the grammar,</p>

<pre>    :start ::= top
    top ::= b b
    b ::= a a
    b ::= a
    a ~ 'a'
</pre>
<p>and the input '&quot;aaa&quot;', a successful parse will always have two &quot;b&quot;'s. Of these two &quot;b&quot;'s one will always be short, deriving a string of length 1: '&quot;a&quot;'. The other will always be long, deriving a string of length 2: '&quot;aa&quot;'. But they can be in either order, which means that the two &quot;b&quot;'s can divide up the input stream in two different ways: long string first; or short string first.</p>
<p>These two different ways of dividing the input stream using the rule</p>

<pre>    top ::= b b
</pre>
<p>are called a <b>factoring</b>. Here's Marpa's dump of the forest:</p>

<pre>    GL2 Rule 0: top ::= b b
      Factoring #0
        GL3 Rule 2: b ::= a
          GL4 Symbol a: &quot;a&quot;
        GL5 Rule 1: b ::= a a
          GL6 Symbol a: &quot;a&quot;
          GL7 Symbol a: &quot;a&quot;
      Factoring #1
        GL8 Rule 1: b ::= a a
          GL9 Symbol a: &quot;a&quot;
          GL10 Symbol a: &quot;a&quot;
        GL11 Rule 2: b ::= a
          GL12 Symbol a: &quot;a&quot;
</pre> <h2>The structure of a forest</h2>
<p>The terminology I use for ASF's pictures an ASF as a forest on a mountain. This mountain forest has glades, and there are paths between the glades. The term &quot;glade&quot; comes from the idea of a glade as a distinct place in a forest that is open to light.</p>
<p>The paths between glades have a direction -- they are always thought of as running one-way: downhill. If a path connects two glades, the one uphill is called an upglade and the one downhill is called a downglade.</p>
<p>There is a glade at the top of mountain called the &quot;peak&quot;. The peak has no upglades.</p> <h2>The glade hierarchy</h2>
<p>The glade hierarchy is directed graph whose nodes are glades. Internally, glade nodes have an 3-level internal structure made up of</p>
<ul> <li>one or more symches, which contain</li> <li>zero or more factorings, which contain</li> <li>one or more downglades.</li>
</ul>
<p>When discussing symches and factorings inside the internal structure of a glade <i>G</i>, <i>G</i> will be called the <b>containing glade</b>.</p>
<p>If <i>G</i> is a glade, the downglades in the internal structure will be the child nodes of <i>G</i> in the directed graph of glades. There may not be any downglades, in which case <i>G</i> will be a terminal in the directed graph of glades.</p> <h3>Glades</h3>
<p>Each glade node represents an instance of a symbol in one of the possible parse trees. This means that each glade has a symbol (called the &quot;glade symbol&quot;), and an &quot;input span&quot;. An input span is an input start location, and a length in characters. Because it has a start location and a length, a span also specifies an end location in the input.</p> <h3>Symches</h3>
<p>Every glade contains one or more symches. If a glade has only one symch, that symch is said to be <b>unique</b>. A symch is either a <b>token symch</b> or a <b>rule symch</b>. For a token symch, the glade symbol is the token symbol. For a rule symch, the glade symbol is the LHS of the rule.</p> <h3>Token symches</h3>
<p>At most one of the symches in a glade can be a token symch. Token symches have no children. In the internal structure of a glade, they are terminals. If a glade has a unique symch, and that symch is a token symch, that glade will be a terminal in the glade hierarchy.</p> <h3>Rule symches</h3>
<p>There can be many rule symches in a glade -- one for every rule with the glade symbol on its LHS. As the name suggests, every rule symch has a rule associated with it. In every rule symch, the LHS of its rule will always be the same as the glade symbol of the glade that contains the rule symch.</p> <h3>Factorings</h3>
<p>Every rule symch has one or more <b>factorings</b>, or <b>factors</b>, as children. A rule symch is said to <b>contain</b> its child factorings. Each factoring is the RHS of the parent symch's rule, mapped to a unique set of G1 locations. The term &quot;factoring&quot; is traditional in the literature and is meant to suggest that a factoring is a way of &quot;dividing up&quot; the input span of the containing glade among its RHS symbols.</p>
<p>If a rule symch has only one factoring, that factoring is said to be <b>unique</b>. Because the number of factorings can get out of hand, factorings may be omitted. A symch which omits factorings is said to be <b>truncated</b>. By default, every symch is truncated down to its first 42 factorings.</p> <h3>Downglades</h3>
<p>Every factoring has one or more downglades as children. The number of downglades will be <i>L</i>, where <i>L</i> is the length of the RHS of the parent symch's rule. (The parent symch will always be a rule symch.) Each of <i>L</i> RHS symbols will be located at a specific G1 span, and will therefore be a <b>symbol instance</b>. This symbol instance will be the symbol instance of a glade, and that glade will be the downglade.</p>
<p>Within a glade, symches, factorings and downglades are tracked using zero-based indexes. Since the internal structure of a glade has a 3-level structure, within a given containing glade <i>G</i>, any downglade can be uniquely identified as &quot;($symch_ix, $factor_ix, $downglade_ix)&quot;, where $symch_ix is a zero-based symch index, $factor_ix is a zero-based factoring index, and $downglade_ix is a zero-based downglade index.</p> <h2>The glade ID</h2>
<p>Each glade has a glade ID. This can be relied on to be a non-negative integer. A glade ID may be zero. Glade ID's are obtained from the &quot;<b>peak()</b>&quot; and &quot;<b>factoring_downglades()</b>&quot; methods.</p> <h2>Techniques for traversing ASF's</h2> <h3>Memoization</h3>
<p>When traversing a forest, you should take steps to avoid traversing the same glades twice. You can do this by memoizing the result of each glade, perhaps using its glade ID to index an array. When a glade is visited, the array can be checked to see if its result has been memoized. If so, the memoized result should be used.</p>
<p>This memoization eliminates the need to revisit the downglades of an already visited glade. It does not eliminate multiple visits to a glade, but it does eliminate retraversal of the glades downhill from it. In practice, the improvement in speed can be stunning. It will often be the difference between an program which is unuseably slow even for very small inputs, and one which is extremely fast even for large inputs.</p>
<p>Repeated subtraversals happen when two glades share the same downglades, something that occurs frequently in ASF's. Additionally, some day the SLIF may allow cycles. Memoization will prevent a cycle from causing an infinite loop.</p>
<p>The example in this POD includes a memoization scheme which is very simple, but adequate for most purposes. The main logic of its memoization is shown here.</p>

<pre>        my ( $asf, $glade, $seen ) = @_;
        return bless [&quot;Glade $glade revisited&quot;], 'My_Revisit'
            if $seen-&gt;[$glade];
        $seen-&gt;[$glade] = 1;
</pre>
<p>Putting memoization in one of the very first drafts of your code will save you time and trouble.</p> <h2>Forest method</h2> <h3><b>peak()</b></h3>
<pre>    my $peak = $asf-&gt;peak();
</pre>
<p>Returns the glade ID of the peak. This may be zero. All failures are thrown as exceptions.</p> <h2>Glade methods</h2> <h3><b>glade_literal()</b></h3>
<pre>        my $literal = $asf-&gt;glade_literal($glade);
</pre>
<p>Returns the literal substring of the input associated with the glade. Every glade is associated with a span -- a start location in the input, and a length. On failure, throws an exception.</p>
<p>The literal is determined by the range. This works as expected if your application reads the input characters one-by-one, in order and without gaps except for characters that are normally discarded, such as whitespace. (We will call applications which read in this fashion, <b>monotonic</b>.) Most applications are monotonic, and yours is, unless you've taken special pains to make it otherwise. Computation of literal substrings for non-monotonic applications is addressed in &quot;Literals and G1 spans&quot; in Marpa::R2::Scanless::R.</p> <h3><b>glade_span()</b></h3>
<pre>    my ( $glade_start, $glade_length ) = $asf-&gt;glade_span($glade_id);
</pre>
<p>Returns the span of the input associated with the glade. Every glade is associated with a span -- a start location in the input, and a length. On failure, throws an exception.</p>
<p>The span will be as expected if your application reads the input characters one-by-one in order. (We will call applications which read in this fashion, <b>monotonic</b>.) Most applications are monotonic, and yours is, unless you've taken special pains to make it otherwise. Computation of literal substrings for non-monotonic applications is addressed in &quot;Literals and G1 spans&quot; in Marpa::R2::Scanless::R.</p> <h3><b>glade_symch_count()</b></h3>
<pre>    my $symch_count = $asf-&gt;glade_symch_count($glade);
</pre>
<p>Requires a glade ID as its only argument. Returns the number of symches contained in the glade specified by the argument. On failure, throws an exception.</p> <h3><b>glade_symbol_id()</b></h3>
<pre>    my $symbol_id    = $asf-&gt;glade_symbol_id($glade);
    my $display_form = $grammar-&gt;symbol_display_form($symbol_id);
</pre>
<p>Requires a glade ID as its only argument. Returns the symbol ID of the &quot;glade symbol&quot; for the glade specified by the argument. On failure, throws an exception.</p> <h2>Symch methods</h2> <h3><b>symch_rule_id()</b></h3>
<pre>    my $rule_id = $asf-&gt;symch_rule_id( $glade, $symch_ix );
</pre>
<p>Requires two arguments: a glade ID and a zero-based symch index. These specify a symch. If the symch specified is a rule symch, returns the rule ID. If it is a token symch, returns -1.</p>
<p>Returns a Perl undef, if the glade exists, but the symch index is too high. On other failure, throws an exception.</p> <h3><b>symch_is_truncated()</b></h3>
<p>[ To be written. ]</p> <h3><b>symch_factoring_count()</b></h3>
<pre>    my $factoring_count =
        $asf-&gt;symch_factoring_count( $glade, $symch_ix );
</pre>
<p>Requires two arguments: a glade ID and a zero-based symch index. These specify a symch. Returns the count of factorings if the specified symch is a rule symch. This count will always be one or greater. Returns zero if the specified symch is a token symch.</p>
<p>Returns a Perl undef, if the glade exists, but the symch index is too high. On other failure, throws an exception.</p> <h2>Factoring methods</h2> <h3><b>factoring_downglades()</b></h3>
<pre>    my $downglades =
        $asf-&gt;factoring_downglades( $glade, $symch_ix,
        $factor_ix );
</pre>
<p>Requires three arguments: a glade ID, the zero-based index of a symch and the zero-based index of a factoring. These specify a factoring. On success, returns a reference to an array. The array contains the glade IDs of the downglades in the factoring specified.</p>
<p>Returns a Perl undef, if the glade and symch exist, but the factoring index is too high. On other failure, throws an exception. In particular, exceptions are thrown if the symch is for a token; and if the glade exists, but the symch index is too high.</p> <h2>Methods for reporting ambiguity</h2>
<pre>    if ( $recce-&gt;ambiguity_metric() &gt; 1 ) {
        my $asf = Marpa::R2::ASF-&gt;new( { slr =&gt; $recce } );
        die 'No ASF' if not defined $asf;
        my $ambiguities = Marpa::R2::Internal::ASF::ambiguities($asf);
        # Only report the first two
        my @ambiguities = grep {defined} @{$ambiguities}[ 0 .. 1 ];
        $actual_value = 'Application grammar is ambiguous';
        $actual_result =
            Marpa::R2::Internal::ASF::ambiguities_show( $asf, \@ambiguities );
        last PROCESSING;
    } ## end if ( $recce-&gt;ambiguity_metric() &gt; 1 )
</pre> <h3><b>ambiguities()</b></h3>
<pre>    my $ambiguities = Marpa::R2::Internal::ASF::ambiguities($asf);
</pre>
<p>Returns a reference to an array of ambiguity reports in the ASF. The first and only argument must be an ASF object. The array returned will be be zero length if the parse was not ambiguous. Ambiguity reports are as described below.</p>
<p>While the ambiguities() method can be called to determine whether or not ambiguities exist, it is the more expensive way to do it. The $slr-&gt;<b>ambiguity_metric()</b> method tests an already-existing boolean and is therefore extremely fast. If you are simply testing for ambiguity, use the ambiguity_metric() method instead. If you can save time when you know that a parse is unambiguous, you may want to test for ambiguity with the ambiguity_metric() method before calling the ambiguities() method.</p> <h3><b>ambiguities_show()</b></h3>
<pre>  $actual_result =
    Marpa::R2::Internal::ASF::ambiguities_show( $asf, \@ambiguities );
</pre>
<p>Returns a string which contains a description of the ambiguities in its arguments. Takes two arguments, both required. The first is an ASF, and the second is a reference to an array of ambiguities, in the format returned by the <b>ambiguities()</b> method.</p>
<p>Major applications will often have their own customized ambiguity formatting routine, one which can formulate error messages based, not just on the names of the rules and symbols, but on knowledge of the role that the rules and symbols play in the application. This method is intended for applications which do not have their own customized ambiguity handling. For those which do, it can be used as a fallback for handling those reports that the customized method does not recognize or that do not need special handling. The format of the returned string and is subject to change, and is intended for reading by humans only.</p> <h2>Ambiguity reports</h2>
<p>The ambiguity reports returned by the ambiguities() method are of two kinds: symch reports and factoring reports. Only ambiguities uppermost on a path are reported -- in other words, an ambiguity is not reported if it is downhill and does not have a higher altitude. (Because of cycles, it is possible for a downhill glade to be at a higher altitude.) Within glade, all of the factorings are considered downhill from, and of equal altitude to the symches, so that if a glade has a symch ambiguity, there will be no factoring ambiguity reports for that glade.</p>
<p>Typically, when there is more than one kind of ambiguity in an input span, only one is of real interest, and symch ambiguities are usually of more interest than factorings. And if one ambiguity is uphill from another, the downhill ambiguity is usually a side effect of the uphill one and of little interest.</p> <h3>Symch reports</h3>
<p>A symch report is issued whenever, in a top-down traversal of the ASF, a glade is encountered which has more than one symch. A symch report takes the form</p>

<pre>   [ 'symch', $glade ]
</pre>
<p>where $glade is the ID of the glade with the symch ambiguity. With this and the accessor methods in this document, an application can report full details of the symch ambiguity.</p> <h3>Factoring reports</h3>
<p>A factoring report identifies a sequence of RHS symbols which has more than one factoring. Factoring reports identify not just a rule, but specific subsequences within the RHS which are multiply factored -- <b>multifactored stretches</b>. Marpa goes down to the symbol level, because a Marpa RHS can be very long. Marpa's sequence rules, especially, can have long stretches where the symbols are in sync with each other, broken by other stretches where they are out of sync. (A detailed definition of multifactored stretches is below.)</p>
<p>A factoring report takes the form</p>

<pre>    [ 'factoring', $glade, $symch_ix, $rhs_ix1, $factor_ix2, $rhs_ix2 ];
</pre>
<p>where $glade is the ID of the glade with the factoring ambiguity, and $symch_ix is the index of the symch involved. The multifactored stretch is described by two &quot;identifying downglades&quot;. Both downglades are at the beginning of the stretch, and both will have the same input start location. The identifying downglades will differ in length.</p>
<p>The first of the two identifying factors has a factoring index of 0, and its downglade index is $rhs_ix1. The second identifying factor has a factoring index of $factor_ix2, and its downglade index is $rhs_ix2.</p>
<p>The identifying downglades will usually be enough for error reporting, which is the usual application of these reports. A multifactored stretch can be extremely large. Full details of it can be found by following up on the information in the factoring report using the accessor methods described in this document.</p> <h2>The code for the synopsis</h2> <h3>The <b>asf_to_basic_tree()</b> code</h3>
<pre>  sub asf_to_basic_tree {
      my ( $asf, $glade ) = @_;
      my $peak = $asf-&gt;peak();
      return glade_to_basic_tree( $asf, $peak, [] );
  } ## end sub asf_to_basic_tree
  sub glade_to_basic_tree {
      my ( $asf, $glade, $seen ) = @_;
      return bless [&quot;Glade $glade revisited&quot;], 'My_Revisit'
          if $seen-&gt;[$glade];
      $seen-&gt;[$glade] = 1;
      my $grammar     = $asf-&gt;grammar();
      my @symches     = ();
      my $symch_count = $asf-&gt;glade_symch_count($glade);
      SYMCH: for ( my $symch_ix = 0; $symch_ix &lt; $symch_count; $symch_ix++ ) {
          my $rule_id = $asf-&gt;symch_rule_id( $glade, $symch_ix );
          if ( $rule_id &lt; 0 ) {
              my $literal      = $asf-&gt;glade_literal($glade);
              my $symbol_id    = $asf-&gt;glade_symbol_id($glade);
              my $display_form = $grammar-&gt;symbol_display_form($symbol_id);
              push @symches,
                  bless [qq{Glade $glade, Symbol $display_form: &quot;$literal&quot;}],
                  'My_Token';
              next SYMCH;
          } ## end if ( $rule_id &lt; 0 )
          # ignore any truncation of the factorings
          my $factoring_count =
              $asf-&gt;symch_factoring_count( $glade, $symch_ix );
          my @symch_description = (&quot;Glade $glade&quot;);
          push @symch_description, &quot;Symch $symch_ix&quot; if $symch_count &gt; 1;
          push @symch_description, $grammar-&gt;rule_show($rule_id);
          my $symch_description = join q{, }, @symch_description;
          my @factorings = ($symch_description);
          for (
              my $factor_ix = 0;
              $factor_ix &lt; $factoring_count;
              $factor_ix++
              )
          {
              my $downglades =
                  $asf-&gt;factoring_downglades( $glade, $symch_ix,
                  $factor_ix );
              push @factorings,
                  bless [ map { glade_to_basic_tree( $asf, $_, $seen ) }
                      @{$downglades} ], 'My_Rule';
          } ## end for ( my $factor_ix = 0; $factor_ix &lt; $factoring_count...)
          if ( $factoring_count &gt; 1 ) {
              push @symches,
                  bless [
                  &quot;Glade $glade, symch $symch_ix has $factoring_count factorings&quot;,
                  @factorings
                  ],
                  'My_Factorings';
              next SYMCH;
          } ## end if ( $factoring_count &gt; 1 )
          push @symches, bless [ @factorings[ 0, 1 ] ], 'My_Factorings';
      } ## end SYMCH: for ( my $symch_ix = 0; $symch_ix &lt; $symch_count; ...)
      return bless [ &quot;Glade $glade has $symch_count symches&quot;, @symches ],
          'My_Symches'
          if $symch_count &gt; 1;
      return $symches[0];
  } ## end sub glade_to_basic_tree
</pre> <h3>The <b>array_display()</b> code</h3>
<p>Because of the blessings in this example, a standard dump of the output array is too cluttered for comfortable reading. The following code displays the output from asf_to_basic_tree() in a more compact form. Note that this code makes no use of Marpa, and works for all Perl arrays. It is included for completeness, and as a simple example of array traversal.</p>

<pre>    sub array_display {
        my ($array) = @_;
        my ( undef, @lines ) = @{ array_lines_display($array) };
        my $text = q{};
        for my $line (@lines) {
            my ( $indent, $body ) = @{$line};
            $indent -= 6;
            $text .= ( q{ } x $indent ) . $body . &quot;\n&quot;;
        }
        return $text;
    } ## end sub array_display
    sub array_lines_display {
        my ($array) = @_;
        my $reftype = Scalar::Util::reftype($array) // '!undef!';
        return [ [ 0, $array ] ] if $reftype ne 'ARRAY';
        my @lines = ();
        ELEMENT: for my $element ( @{$array} ) {
            for my $line ( @{ array_lines_display($element) } ) {
                my ( $indent, $body ) = @{$line};
                push @lines, [ $indent + 2, $body ];
            }
        } ## end ELEMENT: for my $element ( @{$array} )
        return \@lines;
    } ## end sub array_lines_display
</pre> <h2>Details</h2>
<p>This section contains details not essential to understanding the main topic of this document. These details include restatements of what is said above in more formal terms, and formal statements of concepts that have been left to the intuition. Some readers find these details helpful, while others find them distracting. Segregating these details here serves the needs of both.</p> <h3>An alternative way of defining glade terminology</h3>
<p>Here's a way of defining some of the above terms which is less intuitive, but more precise. First, define the <b>glade length</b> from glades A to glade B in an ASF as the number of glades on the shortest path from A to B, not including glade A. (Recall that paths are directional.) If there is no path between glades A and B, the glade length is undefined. Glade B is a <b>downglade</b> of glade A, and glade A is an <b>upglade</b> of glade B, if and only if the glade length from A to B is 1.</p>
<p>A glade A is <b>uphill</b> with respect to glade B, and a glade B is <b>downhill</b> with respect to glade A, if and only if the glade length from A to B is defined.</p>
<p>A <b>peak</b> of an ASF is a node without upglades. By construction of the ASF, there is only one peak. The <b>distance-to-peak</b> of a glade &quot;A&quot; is the glade length from the peak to glade &quot;A&quot;. Glade &quot;A&quot; is said to have a higher <b>altitude</b> than glade &quot;B&quot; if the distance-to-peak of glade &quot;A&quot; is less than that of glade &quot;B&quot;. Glade &quot;A&quot; has a lower <b>altitude</b> than glade &quot;B&quot; if the distance-to-peak of glade &quot;A&quot; is greater than that of glade &quot;B&quot;. Glade &quot;A&quot; has the same <b>altitude</b> as glade &quot;B&quot; if the distance-to-peak of glade &quot;A&quot; is equal to that of glade &quot;B&quot;.</p> <h3>Cycles</h3>
<p>In the current SLIF implementation, a forest is a directed acyclic graph (DAG). (In the mathematical literature a DAG is also called a &quot;tree&quot;, but that use is confusing in the present context.) The underlying Marpa algorithm allows parse trees with cycles, and someday the SLIF probably will as well. When that happens, ASF's will no longer be &quot;acyclic&quot; and therefore will be directed graphs (DG's) but not DAG's. This document talks about ASF's as if that day had already come -- it assumes that the ASF's might contain cycles.</p>
<p>In an ASF that contains one or more cycles, the concepts of uphill and downhill become much less useful for describing the relative positions of glades. For example, if glade A cycles back to itself through glade B, then</p>
<ul> <li>Glade A will be uphill from glade B, and</li> <li>Glade B will be uphill from glade A; so that</li> <li>Glade B will be downhill from glade A, and</li> <li>Glade A will be downhill from glade B; and</li> <li>Glade A will be both downhill and uphill from itself; and</li> <li>Glade B will be both downhill and uphill from itself.</li>
</ul>
<p>ASF's will always be constructed so that the peak has no upglades. Because of this, the peak can never be part of a cycle. This means that altitude will always be well defined in the sense that, for any two glades &quot;A&quot; and &quot;B&quot;, one and only one of the following statements will be true:</p>
<ul> <li>Glade &quot;A&quot; is lower in altitude than glade &quot;B&quot;.</li> <li>Glade &quot;A&quot; is higher in altitude than glade &quot;B&quot;.</li> <li>Glade &quot;A&quot; is equal in altitude to glade &quot;b&quot;.</li>
</ul> <h3>Token symches</h3>
<p>In the current SLIF implementation, a symbol is always either a token or the LHS of a rule. This means that any glade that contains a token symch cannot contain any rule symches. It also means that any glade that contains a rule symch will not contain a token symch.</p>
<p>However, the underlying Marpa algorithm allows LHS terminals, and someday the SLIF probably will as well. This document is written as if that day has already come, and describes glades as if they could contain both rule symches and a token symch.</p> <h3>Maximum symches per glade</h3>
<p>Above, the point is made that the number of symches in a glade, even in the worst case, is a very manageable number. For a particular case, it is not hard to work out the exact maximum. Here are the details.</p>
<p>There can be at most one token symch. There can be only rule symch for every rule. In addition, all rules in a glade must have the glade symbol as their LHS. Let the number of rules with the glade symbol on their LHS be &quot;r&quot;. The maximum number of symches in a glade is &quot;r+1&quot;.</p> <h3>Multifactored stretches</h3>
<p>Marpa locates factoring ambiguities, not just by rule, but by subsequences of symbols within a RHS. It finds <b>multifactored stretches</b>, input spans where the sequence of symbols can have multiple factorings. Sequence rules can have a very long RHS. If ambiguity reporting is to be precise, it is necessary to narrow down factoring ambiguities to the specific input spans where they occur.</p>
<p>Marpa tries to break up each ambiguously factored RHS into as many multifactored stretches as possible. Nonetheless, there will be cases in which a multifactored stretch encompasses the entire RHS of a rule.</p>
<p>The main body of this document worked with an intuitive &quot;know one when I see one&quot; idea of multifactored stretches. In this section we will give an exact definition. First, we will need some preliminary definitions.</p>
<p>Consider the case of a arbitrary, ambiguous rule symch. The ambiguous rule symch can be seen as a set of factorings. We need a way to identify individual downglades within each factoring of the set. Within a factoring, there is a one-to-one correspondence between downglade and locations in the string of symbols that is the RHS. Therefore downglades can be identified uniquely as &quot;glade_id, symch_ix, factor_ix, rhs_ix&quot;, where &quot;glade_id&quot; is a unique identifier of the glade, &quot;symch_ix&quot; is a zero-based symch index, &quot;factor_ix&quot; is a zero-based factoring index, and &quot;rhs_ix&quot; is a zero-based index identifying a symbol location in the RHS string.</p>
<p>In much of what follows, we will assume we are talking about a specific glade and rule symch, which is understood in context, so that we can take &quot;factor_ix, rhs_ix&quot; as uniquely identifying a downglade. We will call &quot;factor_ix, rhs_ix&quot; a downglade duple.</p>
<p>Let <i>N</i> be the number of factorings in the rule symch of interest. Since we are dealing with a specific rule symch, we also have a specific rule that is of interest. Call the length of the RHS of that rule, &quot;rhs_length&quot;. For every &quot;factor_ix&quot;, the values of &quot;rhs_ix&quot; will be in the range &quot;0 ... rhs_length-1&quot;.</p>
<p>Each downglade &quot;factor_ix, rhs_ix&quot; corresponds one-to-one to a G1 span. This means that there is a total function &quot;G1_start(factor_ix, rhs_ix)&quot; from a downglade to a G1 start location; and that there is a total function &quot;G1_length(factor_ix, rhs_ix)&quot; from a downglade to a G1 length.</p>
<p>A <b>symch location set</b> is a set of <i>N</i> downglade duples such there is exactly one element &quot;factor_ix, rhs_ix&quot; in the set for each &quot;0 &lt;= factor_ix &lt; N&quot;. In other words, a symch location set is a total function from the factor indexes to the RHS indexes.</p>
<p>A <b>symch alignment</b> is a symch location set whose elements shares a common G1 start location. A symch alignment is synced if its elements share a common G1 length as well. A symch alignment is unsynced if it is not synced.</p>
<p>More formally, if we represent the symch location set function as &quot;SLS&quot;, &quot;SLS&quot; is a symch alignment if and only if there is some constant G1 location <i>pos</i> such that, for all &quot;factor_ix&quot; such that &quot;0 &lt;= factor_ix &lt; N&quot;, &quot;G1_start(factor_ix, SLS(factor_ix)) = pos&quot;. We say the &quot;pos&quot; is the location of the symch alignment. &quot;SLS&quot; is a synced symch alignment if and only if it is a symch aligment and there is some constant number <i>L</i> such &quot;G1_length(factor_ix, SLS(factor_ix)) = L&quot;.</p>
<p>Of special interest is the <b>initial symch location set</b>. The initial symch location set is the symch position all of whose RHS indexes are 0. Equivalently, it is the constant function &quot;ISLS&quot; where &quot;ISLS(factor_ix)=0&quot; for all &quot;factor_ix&quot; such that &quot;0 &lt;= factor_ix &lt; N&quot;. The initial symch location set is always a symch alignment, and is called the <b>initial symch alignment</b>.</p>
<p>We are now in a position to define a <b>multifactored stretch</b> for a specific rule symch. Call a G1 location an <b>anchor</b> if it is the location of a synced symch alignment or, as a special case, if it is one past the last location of the G1 stream. We say that a G1 span is <b>anchored</b> if its start and end G1 locations are anchors. A <b>multifactored stretch</b> is an anchored G1 span which contains only one anchored G1 location. (Recall that, by the definition of a span, the end location of a span is not contained in the span.)</p>
<p>As a consequence of its definition, the start location of a multifactored stretch will always be an anchor, and the only anchored location in the multifactored stretch will be its start location. (Again, by definition, the end location of the stretch is not contained in the stretch.)</p>
<p>Multifactored stretches are aligned and anchored in terms of G1 locations, and <b>not</b> in terms of input stream locations or RHS indexes. It may be useful, however, to look at syncing and alignment from other points of view. This is done in the next two sections.</p>
<p><i>Alignment and input stream locations</i></p>
<p>Because G1 spans map to input stream spans, symch location sets that are aligned or synced in G1 terms will be aligned or synced from the input stream point of view as well. But, if the input is not monotonic, the opposite is not necessarily the case. Because several G1 locations can share an input stream location, symch location sets that seem aligned or synced from the input stream point of view may not be considered aligned or synced from the G1 location point.</p>
<p><i>Alignment and RHS indexes</i></p>
<p>Symch location sets that are aligned from the G1 location point will typically not be aligned from the point of the RHS indexes. Non-aligned RHS indexes are particularly likely for long sequence rules, where the RHS is a long string containing many repetitions of a single symbol.</p> <h2>Copyright and License</h2>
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

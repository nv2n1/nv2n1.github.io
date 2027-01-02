---
title: "Marpa::R2::Scanless::G(3)"
name: "marpa-r2-scanless-g"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marpa-r2-scanless-g/"
description: "Marpa::R2::Scanless::G – Scanless interface grammars"
---

<p>Marpa::R2::Scanless::G - Scanless interface grammars</p> <h2>Synopsis</h2>
<pre><code>    my $grammar = Marpa::R2::Scanless::G-&gt;new(
        {
            source          =&gt; \(&lt;&lt;'END_OF_SOURCE'),
    :default ::= action =&gt; do_first_arg
    :start ::= Script
    Script ::= Expression+ separator =&gt; comma action =&gt; do_script
    comma ~ [,]
    Expression ::=
        Number
        | '(' Expression ')' action =&gt; do_parens assoc =&gt; group
       || Expression '**' Expression action =&gt; do_pow assoc =&gt; right
       || Expression '*' Expression action =&gt; do_multiply
        | Expression '/' Expression action =&gt; do_divide
       || Expression '+' Expression action =&gt; do_add
        | Expression '-' Expression action =&gt; do_subtract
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
    );</code></pre><h2>About this document</h2>
<p>This page is the reference for the grammar objects of Marpa's Scanless interface.</p> <h2>Constructor</h2>
<p>The new() method is the constructor for Scanless grammars. An example of its use is above. The new() constructor accepts a hash of named arguments. The following named arguments are allowed:</p> <h3>bless_package</h3>
<p>Specifies the name of a Perl package. The package is used for blessing node values into a Perl class, in conjunction with the &quot;bless&quot; adverb. &quot;bless_package&quot; should not be confused with the SLIF's &quot;semantics_package&quot; recognizer setting. The two are not closely related.</p> <h3>source</h3>
<p>The value of the &quot;source&quot; named argument must be a reference to a string which contains a description of the grammar. The string's format is a domain-specific language, described in its own document.</p> <h3>trace_file_handle</h3>
<p>The value is a file handle. Trace output and warning messages go to the trace file handle. By default the trace file handle is &quot;STDERR&quot;.</p> <h3>Discouraged named arguments</h3>
<p><i>action_object</i></p>
<p>Use of this argument is discouraged in favor of the &quot;semantics_package&quot; named argument of the SLIF recognizer. Like the &quot;semantics_package&quot; named argument, it sets the semantic package. Unlike the &quot;semantics_package&quot; named argument, it is a fatal error if used together with an explicit per-parse argument of the SLIF recognizer's value() method. It is also a fatal error to try to use the &quot;semantics_package&quot; and &quot;action_object&quot; arguments together.</p>
<p><i>default_action</i></p>
<p>Use of this argument is deprecated in favor of using the &quot;action&quot; adverb in a default pseudo-rule. Specifies the &quot;default_action&quot; named argument that will be used for the G1 grammar. For details of on possible default action values and how they are used, see &quot;action&quot; adverb.</p> <h2>Mutators</h2> <h3><b>parse()</b></h3>
<pre>    my $grammar   = Marpa::R2::Scanless::G-&gt;new( { source =&gt; \$dsl } );
    my $input     = '42 * 1 + 7';
    my $value_ref = $grammar-&gt;parse( \$input, 'My_Actions' );
</pre>
<p>This very-high level method is a &quot;one shot&quot; way of producing a parse value from a grammar and an input stream. The features this method provides are those most often wanted in the &quot;first cut&quot; of a parser.</p>
<p>As the parser grows, users are likely to find their application has outgrown this method. It is recommended, rather than spend a lot of time exploring ways to adapt this method to expanding needs, that users be quick to abandon it in favor of the lower level calls. As an example of how to make this transition, the tutorial in Marpa::R2 is reimplemented using low-level calls in Marpa::R2::Tutorial2.</p>
<p>The parse() method takes one or more arguments. The first argument, which is required, is a ref to an input string. Optionally, the second argument may be a string specifying the package name for the semantics. The remaining arguments (including the second argument if it exists, but is not a string) must be references to hashes of named arguments. These hash references will be passed, as is, to the constructor for the recognizer.</p>
<p>This method returns a reference to the only parse value, if there is exactly one parse value. If there is no parse, or if the parse is ambiguous, parse() throws an exception.</p> <h3><b>set()</b></h3>
<pre>    $grammar-&gt;set( { trace_file_handle =&gt; $trace_fh } );
</pre>
<p>This method allows the named arguments to be changed after an SLIF grammar is created. Currently, the only argument that may be changed in &quot;trace_file_handle&quot;.</p> <h2>Accessors</h2> <h3><b>rule_expand()</b></h3>
<pre>    my ($lhs_id, @rhs_ids) = $grammar-&gt;rule_expand($rule_id);
    $text .= &quot;Rule #$rule_id: $lhs_id ::= &quot; . (join q{ }, @rhs_ids) . &quot;\n&quot;;
</pre>

<pre>    my ($lhs_id, @rhs_ids) = $grammar-&gt;rule_expand($rule_id, 'L0');
    $text .= &quot;L0 Rule #$rule_id: $lhs_id ::= &quot; . (join q{ }, @rhs_ids) . &quot;\n&quot;;
</pre>
<p>&quot;Expands&quot; a rule ID into symbol ID's. An array of symbol ID's is returned. The ID of the LHS symbol is the first element, and the remaining elements are the ID's of the RHS symbols, in order. Returns an empty array if the rule does not exist.</p>
<p>The first argument is the ID of the rule to be &quot;expanded&quot;. The second, optional, argument is the name of a subgrammar. Currently there are L0 and G1 subgrammars. The default subgrammar is G1.</p> <h3><b>rule_ids()</b></h3>
<pre>    do_something($_) for $grammar-&gt;rule_ids();
</pre>

<pre>    do_something($_) for $grammar-&gt;rule_ids('L0');
</pre>
<p>Returns a list of the rule ID's as an array. Takes one, optional, argument: the name of a subgrammar. Currently there are L0 and G1 subgrammars. The default subgrammar is G1.</p> <h3><b>rule_name()</b></h3>
<pre>    push @rule_names, $grammar-&gt;rule_name($_) for $grammar-&gt;rule_ids();
</pre>
<p>Given a rule ID, returns the rule name. A rule name is as defined by the &quot;name&quot; adverb. If no rule name was defined, the rule name is the name of the LHS symbol.</p> <h3><b>rule_show()</b></h3>
<pre>    my $rule_description = $grammar-&gt;rule_show($rule_id);
</pre>

<pre>    my $rule_description = $grammar-&gt;rule_show($rule_id, 'L0');
</pre>
<p>For a rule ID, returns a string describing that rule in a form which is useful for tracing and debugging, but subject to change. Returns a Perl undef if the rule does not exist.</p>
<p>The first argument is the ID of the rule to be displayed. The second, optional, argument is the name of a subgrammar. Currently there are L0 and G1 subgrammars. The default subgrammar is G1.</p> <h3><b>start_symbol_id()</b></h3>
<pre>    my $start_id = $grammar-&gt;start_symbol_id();
</pre>
<p>Returns the ID of the start symbol. Note that there is no method to return the ID of the start rule, because there may be no unique start rule.</p> <h3><b>symbol_description()</b></h3>
<pre>    my $description = $grammar-&gt;symbol_description($symbol_id)
        // '[No description]';
    $text .= &quot;symbol number: $symbol_id  description $description\n&quot;;
</pre>

<pre>    my $description = $grammar-&gt;symbol_description( $symbol_id, 'L0' )
        // '[No description]';
    $text .= &quot;L0 symbol number: $symbol_id  description $description\n&quot;;
</pre>
<p>Given a symbol ID, returns a description of the symbol. The description may not be defined. Currently internal symbols tend to have descriptions, while symbols explicitly specified by the user in the DSL are treated as self-explanatory. The description is intended for humans to read, and is subject to change.</p>
<p>The first argument is the symbol ID. A second, optional, argument is the subgrammar. Currently there are L0 and G1 subgrammars. The default subgrammar is G1. Returns a Perl &quot;undef&quot; if the symbol does not exist, or if it has no description.</p> <h3><b>symbol_display_form()</b></h3>
<pre>    my $display_form = $grammar-&gt;symbol_display_form($symbol_id);
    $text
        .= &quot;symbol number: $symbol_id  name in display form: $display_form\n&quot;;
</pre>

<pre>    my $display_form = $grammar-&gt;symbol_display_form( $symbol_id, 'L0' );
    $text
        .= &quot;L0 symbol number: $symbol_id  name in display form: $display_form\n&quot;;
</pre>
<p>Given a symbol ID, returns the &quot;display form&quot; of the symbol. This is the symbol in a form thought most suitable for display in messages, etc. The display form is always defined. The display form of a symbol is not useable as a name -- it is not necessarily unique, and is subject to change.</p>
<p>The first argument is the symbol ID. A second, optional, argument is the subgrammar. Currently there are L0 and G1 subgrammars. The default subgrammar is G1. Returns a Perl &quot;undef&quot; if the symbol does not exist.</p> <h3><b>symbol_dsl_form()</b></h3>
<pre>    my $dsl_form = $grammar-&gt;symbol_dsl_form($symbol_id)
        // '[No name in DSL form]';
    $text .= &quot;symbol number: $symbol_id  DSL form: $dsl_form\n&quot;;
</pre>

<pre>    my $dsl_form = $grammar-&gt;symbol_dsl_form( $symbol_id, 'L0' )
        // '[No name in DSL form]';
    $text .= &quot;L0 symbol number: $symbol_id  DSL form: $dsl_form\n&quot;;
</pre>
<p>Given a symbol ID, returns the &quot;DSL form&quot; of the symbol. This is the name of the symbol in a form similar to the way it is specified by the user in the DSL. If the symbol has an explicit name, the symbol's DSL form is the same as its explicit name. If the symbol does not have an explicit name, the method may return a Perl &quot;undef&quot;, or it may return a DSL name invented by Marpa and intended to be suggestive. The DSL form of a symbol is not intended for use as a symbol name -- it is not necessarily unique, is not always defined, and it is subject to change.</p>
<p>The first argument is the symbol ID. A second, optional, argument is the subgrammar. Currently there are L0 and G1 subgrammars. The default subgrammar is G1. Returns a Perl &quot;undef&quot; if the symbol does not exist, or if it has no DSL form.</p> <h3><b>symbol_ids()</b></h3>
<pre>    do_something($_) for $grammar-&gt;symbol_ids();
</pre>

<pre>    do_something($_) for $grammar-&gt;symbol_ids('L0');
</pre>
<p>Returns a list of the symbol ID's as an array. Takes one, optional, argument: the name of a subgrammar. Currently there are L0 and G1 subgrammars. The default subgrammar is G1.</p> <h3><b>symbol_name()</b></h3>
<pre>    my $name = $grammar-&gt;symbol_name($symbol_id);
    $text .= &quot;symbol number: $symbol_id  name: $name\n&quot;;
</pre>

<pre>    my $name = $grammar-&gt;symbol_name( $symbol_id, 'L0' );
    $text .= &quot;L0 symbol number: $symbol_id  name: $name\n&quot;;
</pre>
<p>Given a symbol ID, returns the name of the symbol. For every symbol ID, this method's return value will be defined and will be unique to that symbol ID, so that it is suitable for use as a symbol name. If a symbol has an explicit name, the return value will be the symbol's explicit name. If there is no explicit name, it will be an internal name. Internal names are subject to change.</p>
<p>The first argument is the symbol ID. A second, optional, argument is the subgrammar. Currently there are L0 and G1 subgrammars. The default subgrammar is G1. Returns a Perl &quot;undef&quot; if the symbol does not exist.</p> <h2>Trace methods</h2> <h3><b>show_rules()</b></h3>
<pre>    my $show_rules_output = $grammar-&gt;show_rules();
</pre>

<pre>    $show_rules_output .= $grammar-&gt;show_rules(3, 'L0');
</pre>
<p>The show_rules() method returns a descripton of the rules for a subgrammar, by default G1. It is useful for understanding the rules as they appear in trace and debugging outputs. To allow for improvements in Marpa::R2, the output of show_rules() is subject to change.</p>
<p>The first optional argument can be a numeric verbosity level. The default verbosity is 1, which is adequate for most purposes. A verbosity of 2 prints additional information useful for those new to SLIF tracing and debugging. A verbosity of 3 prints additional information for experts.</p>
<p>The second, optional, argument is the name of a subgrammar. Currently there are L0 and G1 subgrammars.</p> <h3><b>show_symbols()</b></h3>
<pre>    $show_symbols_output .= $grammar-&gt;show_symbols(3);
</pre>

<pre>    $show_symbols_output .= $grammar-&gt;show_symbols(3, 'L0');
</pre>
<p>The show_symbols() method returns a descripton of the symbols for a subgrammar, by default G1. It is useful for understanding the symbols as they appear in trace and debugging outputs. To allow for improvements in Marpa::R2, the output of show_symbols() is subject to change.</p>
<p>The first argument can be a numeric verbosity level. The default verbosity is 1, which is adequate for most purposes. A verbosity of 2 prints additional information useful for those new to SLIF tracing and debugging. A verbosity of 3 prints additional information for experts.</p>
<p>The second, optional, argument is the name of a subgrammar. Currently there are L0 and G1 subgrammars.</p> <h2>Discouraged methods</h2>
<p>Discouraged methods are those that continue to be supported, but whose use is discouraged for one reason or another.</p> <h3><b>g0_rule()</b></h3>
<pre>    my @g0_rule_ids = $grammar-&gt;g0_rule_ids();
    for my $g0_rule_id (@g0_rule_ids) {
        $g0_rules_description .= &quot;$g0_rule_id &quot;
            . ( join q{ }, map {&quot;&lt;$_&gt;&quot;} $grammar-&gt;g0_rule($g0_rule_id) ) . &quot;\n&quot;;
    }
</pre>
<p>Please prefer &quot;<b>rule_expand()</b>&quot;, together with &quot;<b>symbol_name()</b>&quot; or &quot;<b>symbol_display_form()</b>&quot;. Given a L0 rule ID as its argument, returns an array containing the names of the symbols of that rule. The g0_rule() method returns a Perl false if no L0 rule with that rule ID exists. If the L0 rule ID exists, g0_rule() returns a list of one or more symbol names. The first symbol name will be that of the rule's LHS symbol. The rest of the list will be the names of the rule's RHS symbols, in order.</p> <h3><b>g0_rule_ids()</b></h3>
<pre>    my @g0_rule_ids = $grammar-&gt;g0_rule_ids();
    for my $g0_rule_id (@g0_rule_ids) {
        $g0_rules_description .= &quot;$g0_rule_id &quot;
            . ( join q{ }, map {&quot;&lt;$_&gt;&quot;} $grammar-&gt;g0_rule($g0_rule_id) ) . &quot;\n&quot;;
    }
</pre>
<p>Please prefer &quot;<b>rule_expand()</b>&quot;. Returns a list of the L0 rule ID's.</p> <h3><b>g1_rule_ids()</b></h3>
<pre>    my @g1_rule_ids = $grammar-&gt;g1_rule_ids();
    for my $g1_rule_id (@g1_rule_ids) {
        $g1_rules_description .= &quot;$g1_rule_id &quot;
            . ( join q{ }, map {&quot;&lt;$_&gt;&quot;} $grammar-&gt;rule($g1_rule_id) ) . &quot;\n&quot;;
    }
</pre>
<p>Please prefer &quot;<b>rule_expand()</b>&quot;. Returns a list of the G1 rule ID's.</p> <h3><b>rule()</b></h3>
<pre>    my @g1_rule_ids = $grammar-&gt;g1_rule_ids();
    for my $g1_rule_id (@g1_rule_ids) {
        $g1_rules_description .= &quot;$g1_rule_id &quot;
            . ( join q{ }, map {&quot;&lt;$_&gt;&quot;} $grammar-&gt;rule($g1_rule_id) ) . &quot;\n&quot;;
    }
</pre>
<p>Please prefer &quot;<b>rule_expand()</b>&quot;, together with &quot;<b>symbol_name()</b>&quot; or &quot;<b>symbol_display_form()</b>&quot;. Given a G1 rule ID as its argument, returns an array containing the names of the symbols of that rule. The rule() method returns a Perl false if no G1 rule with that rule ID exists. If the rule ID exists, rule() returns a list of one or more symbol names. The first symbol name will be that of the rule's LHS symbol. The rest of the list will be the names of the rule's RHS symbols, in order. The SLIF's rule() method is useful in combination with the SLIF's of the progress method, whose output identifies rules by rule ID.</p> <h2>Copyright and License</h2>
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

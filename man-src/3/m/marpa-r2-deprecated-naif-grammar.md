---
title: "Marpa::R2::Deprecated::NAIF::Grammar(3)"
name: "marpa-r2-deprecated-naif-grammar"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marpa-r2-deprecated-naif-grammar/"
description: "Marpa::R2::Deprecated::NAIF::Grammar – NAIF grammars"
---

<p>Marpa::R2::Deprecated::NAIF::Grammar – NAIF grammars</p> <h2>THE NAIF INTERFACE IS DEPRECATED</h2>
<p>This document describes the NAIF interface, which is deprecated. PLEASE DO NOT USE IT FOR NEW DEVELOPMENT.</p> <h2>Synopsis</h2>
<pre><code>    my $grammar = Marpa::R2::Grammar-&gt;new(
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
    $grammar-&gt;precompute();</code></pre><h2>Description</h2>
<p>This document describes grammars for Marpa's named argument interface (NAIF). If you are a beginner, or are not sure which interface you are interested in, or do not know what the NAIF interfaces is, you probably are looking for the document on grammars for the SLIF interface.</p>
<p>To create a Marpa grammar object, use the &quot;new&quot; method. Rules and symbols may be specified when the grammar is created.</p>
<p>To change a Marpa grammar object, use the &quot;set&quot; method. New rules may be added until a grammar is precomputed.</p>
<p>A grammar cannot be used for parsing until it is precomputed. To precompute a Marpa grammar object, use the &quot;precompute&quot; method. After precomputation, no new rules may added and most other changes are forbidden.</p> <h3>Symbol names</h3>
<p>Marpa reserves, for its internal use, all symbol names ending with one of these four symbols: the right square bracket (&quot;&quot;]&quot;&quot;), the right parenthesis (&quot;&quot;)&quot;&quot;), the right angle bracket (&quot;&quot;&gt;&quot;&quot;), and the right curly bracket (&quot;&quot;}&quot;&quot;). Any other valid Perl string is an acceptable symbol name.</p> <h3>Terminal symbols</h3>
<p>Marpa defines a <b>terminal</b> as a symbol which is valid as an input token symbol. By default, the terminals are those symbols who do not appear on the LHS of any rule.</p>
<p>Marpa will allow any non-nulling symbol to be a terminal, even those which appear on the LHS of one or more rules. To allow (or disallow) use of a symbol as a terminal, the application can use the &quot;terminals&quot; named argument, and the &quot;terminal&quot; property. An attempt to use a nulling symbol as a terminal is a fatal error.</p> <h3>Sequence rules</h3>
<p>It is very common in a grammar for one symbol to produce a repeating sequence. Marpa allows a shorthand for this: sequence rules. The RHS of a sequence rule will be repeated, as specified by the &quot;min&quot; rule property. In sequence rules the RHS must always be one symbol in length, and that symbol may not be a nullable symbol.</p>
<p>A rule is a sequence rule if the &quot;min&quot; rule property is defined. &quot;min&quot; can be 0 or 1, and specifies the minimum number of times that the sequence is allowed to repeat. As of this writing, the maximum number of repetitions is always infinite.</p>

<pre>    { lhs =&gt; 'sequence', rhs =&gt; ['item'], min =&gt; 0, action =&gt; 'do_sequence' }
</pre>
<p>A &quot;min&quot; of zero indicates a sequence that repeats zero or more times. This is the equivalent of using the star quantifier (&quot;&quot;*&quot;&quot;) in the standard regular expression notation.</p>

<pre>    { lhs =&gt; 'sequence', rhs =&gt; ['item'], min =&gt; 1, action =&gt; 'do_sequence' }
</pre>
<p>A &quot;min&quot; of one indicates a sequence that repeats one or more times. This is the equivalent of using the plus quantifier (&quot;&quot;+&quot;&quot;) in the standard regular expression notation.</p>
<p>Sequences can have a separator, specified with the &quot;separator&quot; rule property. By default, separation is Perl-style: trailing separators are allowed. In &quot;&quot;proper&quot;&quot; separation, a separator must actually separate two sequence items and therefore is not allowed after the last item of a sequence. If you prefer &quot;&quot;proper&quot;&quot; separation, you can set the &quot;proper&quot; rule property.</p>
<p><i>Advantages of sequence rules</i></p>
<p>You are never forced to use sequence rules, but it's usually better if you do. When a sequence is written as a sequence rule, Marpa optimizes it.</p>
<p>When a sequence is written using non-sequence rules, the semantics typically wind up being spread over two or three Perl closures. The semantic action for a sequence rule is a single Perl closure. Putting the semantics into a single Perl closure often results in simpler and more natural code. See the section on sequences in the semantics document.</p>
<p><i>Caveats</i></p>
<p>Marpa throws an exception if you try to use a nullable symbol as the right hand side of a sequence rule, or as the separator for a sequence rule. The ban on nullables in sequences only applies to sequences when they are written using sequence rules. Nothing prevents you from specifying a sequence of nullables using non-sequence rules. But usually there is no good reason to do this, and sequences of nullables can be highly ambiguous which, for efficiency reasons, makes them a good thing to avoid.</p>
<p>To keep things simple, the right hand side of a sequence rule must be a single symbol. Of course, applications will often want to repeat sequences of multiple symbols. That is easy to do indirectly:</p>

<pre>    { lhs =&gt; 'sequence', rhs =&gt; [qw(item)], min =&gt; 0, action =&gt; 'do_sequence' },
    { lhs =&gt; 'item', rhs =&gt; [qw(part1 part2)], action =&gt; 'do_item' },
</pre> <h2>Constructor</h2> <h3><b>new()</b></h3>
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
<p>&quot;Marpa::R2::Deprecated::NAIF::Grammar::new&quot; returns a new Marpa grammar object or throws an exception. The arguments to &quot;Marpa::R2::Deprecated::NAIF::Grammar::new&quot; are references to hashes of named arguments. In each key/value pair of this hash, the hash key is the argument name and the hash value is the value of the named argument. The available named arguments are described below.</p> <h2>Mutators</h2> <h3><b>precompute()</b></h3>
<pre>    $grammar-&gt;precompute();
</pre>
<p>The &quot;precompute&quot; method compiles data structures that the recognizer will need. It returns the grammar object or throws an exception.</p> <h3><b>set()</b></h3>
<pre>    $grammar-&gt;set( { trace_file_handle =&gt; $trace_fh } );
</pre>
<p>The arguments to the &quot;set&quot; method are references to hashes of named arguments. The available named arguments are described below. &quot;set&quot; either returns true or throws an exception.</p> <h2>Accessors</h2> <h3><b>check_terminal()</b></h3>
<p>Returns a Perl true when its argument is the name of a terminal symbol. Otherwise, returns a Perl false. Not often needed, but a lexer may find this the most convenient way to determine if a symbol is a terminal.</p> <h3><b>rule()</b></h3>
<pre>    my ( $lhs, @rhs ) = $grammar-&gt;rule($rule_id);
</pre>
<p>Given a rule ID as its argument, returns an array containing the symbols of the rule. The rule() method returns a Perl false if no rule with that rule ID exists. If the rule ID exists, the rule's LHS symbol is the first symbol in the array, and rest of the array contains the rule's RHS symbols in order. Situations where Rule ID's are encountered include callbacks and use of the progress method.</p> <h3><b>rule_ids()</b></h3>
<pre>    my @rule_ids = $grammar-&gt;rule_ids();
</pre>
<p>Returns an array containing the valid rule IDs. Situations where Rule ID's are encountered include callbacks and use of the progress method.</p> <h2>Trace accessors</h2> <h3><b>show_problems()</b></h3>
<pre>    print $grammar-&gt;show_problems()
        or die &quot;print failed: $ERRNO&quot;;
</pre>
<p>Usually the application does not call this method directly. Returns a string describing any serious but non-fatal problems a grammar had in the precomputation phase. A serious problem is one that will prevent parsing. Warnings are not serious problems in this sense. If there were no serious problems, returns a string saying so. This method is not useful before precomputation.</p>
<p>In Marpa, most serious grammar problems are not immediately thrown as exceptions. This is because there can be a number of serious problems in a grammar, particularly one that is large or in an early draft. If each serious problem caused an immediate exception, the user would have to fix them one at a time -- very tedious.</p>
<p>The recognizer throws an exception when the user attempts to create a parse from a grammar with serious problems. When that happens, the string returned by &quot;show_problems&quot; is part of the error message.</p> <h3><b>show_rules()</b></h3>
<pre>    print $grammar-&gt;show_rules()
        or die &quot;print failed: $ERRNO&quot;;
</pre>
<p>Returns a string listing the rules. Each rule is shown with <b>comments</b> which indicate rule properties. &quot;show_rules&quot; is useful in debugging grammars.</p>
<p>Marpa does extensive rewriting of its grammars, and both the original rules and the rewritten rules appear in the &quot;show_rules&quot; list. When a rule is rewritten, the original rule is often not used. In that case, &quot;&quot;!used&quot;&quot; will be one of the comments for the original rule. The &quot;&quot;!used&quot;&quot; comment also marks rules not used for reasons other than rewrites. For example, inaccessible and unproductive rules are also marked &quot;&quot;!used&quot;&quot;.</p>
<p>The &quot;&quot;discard_sep&quot;&quot; comment indicates that the rule discards separators This is only relevant in sequence rules. Other comments indicate whether rules were nullable, unproductive, inaccessible, or empty.</p> <h3><b>show_symbols()</b></h3>
<pre>    print $grammar-&gt;show_symbols()
        or die &quot;print failed: $ERRNO&quot;;
</pre>
<p>Returns a string listing the symbols, along with comments indicating whether they were terminal, nulling, nullable, unproductive or inaccessible. Useful for debugging grammars.</p> <h2>Named arguments</h2> <h3>action_object</h3>
<p>The &quot;action_object&quot; named argument specifies a Perl class name to be used in resolving action names to Perl closures. A &quot;new&quot; constructor must be defined in the &quot;action_object&quot; package. It will be used to create the per-parse-tree variables. The per-parse-tree variable is passed to rule evaluation closures, as their first argument. Details are in the document on semantics.</p> <h3>actions</h3>
<pre>            actions =&gt; 'My_Actions',
</pre>
<p>The &quot;actions&quot; named argument specifies the Perl package that Marpa will use when resolving action names to Perl closures. If both an &quot;actions&quot; named argument and an &quot;action_object&quot; named argument are specified, the package from the &quot;actions&quot; named argument is the only one used to resolve action names. The &quot;actions&quot; package is treated only as a package, and not as a class. Any &quot;new&quot; constructor in the &quot;actions&quot; package is ignored. Details are given in the document on semantics.</p> <h3>default_action</h3>
<pre>            default_action =&gt; 'first_arg',
</pre>
<p>The &quot;default_action&quot; named argument specifies the value action name for rules without an &quot;action&quot; property. Details are given in the document on semantics.</p> <h3>default_empty_action</h3>
<p>The &quot;default_empty_action&quot; named argument specifies the action for empty (zero length) rules which have no action specified explicitly. Details are given in the document on semantics.</p> <h3>inaccessible_ok</h3>
<p>The value must be a reference to an array of symbol names. By default, Marpa warns if a symbol is inaccessible, but the warning is suppressed for any symbol named in the array. Setting the &quot;inaccessible_ok&quot; named argument after grammar precomputation is useless, and itself results in a warning.</p>
<p>Inaccessible symbols are symbols which cannot be derived from the start symbol, and which therefore can never be part of a successful parse. Inaccessible symbols often indicate errors in grammar design. But a user may have plans for these symbols, may wish to keep them as notes, or may simply wish to deal with them later.</p> <h3>infinite_action</h3>
<p>Takes as its value a string specifying what Marpa should do if it discovers that its grammar is infinitely ambiguous. The value must be one of &quot;&quot;fatal&quot;&quot;, &quot;&quot;warn&quot;&quot; or &quot;&quot;quiet&quot;&quot;. A grammar is <b>infinitely ambiguous</b> if there is some input for which it produces an endless number of parses.</p>
<p>If the value is &quot;&quot;fatal&quot;&quot;, Marpa throws an exception when it encounters an infinitely ambiguous grammar. This is the default and will usually be what the user wants. In most cases, an infinitely ambiguous grammar is simply a mistake.</p>
<p>&quot;&quot;quiet&quot;&quot; indicates that the user wants to allow infinitely ambiguous grammars. &quot;&quot;warn&quot;&quot; indicates that the user wants to allow infinitely ambiguous grammars, but wants a warning message to be printed to the trace file handle.</p> <h3>rules</h3>
<p>The value of the &quot;rules&quot; named argument is a reference to an array of <b>rule descriptors</b>. The &quot;rules&quot; named argument may be specified multiple times, adding new rules to the grammar each time. New rules may be added until the grammar is precomputed. The format of rule descriptors is explained below.</p> <h3>source</h3>
<p>The value of the &quot;source&quot; named argument is a reference to string that contains a description of the grammar in BNF format. The format of this string is described in the document on the BNF format. The &quot;source&quot; named argument may only be specified once, and it cannot be used together with the &quot;rules&quot; named argument.</p> <h3>start</h3>
<pre>    start =&gt; 'Expression',
</pre>
<p>The value of the &quot;start&quot; named argument must be a symbol name. It will be used as the start symbol for the grammar. The &quot;start&quot; named argument is required.</p> <h3>symbols</h3>
<p>The value of the &quot;symbols&quot; named arguments must be a reference to a hash. In each key/value pair of this hash, the hash key is the symbol property name and the hash value is the symbol descriptor. Symbol descriptors are described below.</p>
<p>Note that the value of &quot;symbols&quot; named argument is a hash, but the value of the &quot;rules&quot; named argument is an array. This is because symbol names make convenient hash keys. For rules, there is no equally natural choice for a hash key.</p> <h3>terminals</h3>
<p>The value of the &quot;terminals&quot; named argument must be a reference to an array of symbol names. All the symbols in the array will be allowed as terminals. See the discussion of terminals above.</p> <h3>trace_file_handle</h3>
<p>The value is a file handle. Trace output and warning messages go to the trace file handle. By default the trace file handle is &quot;STDERR&quot;.</p> <h3>unproductive_ok</h3>
<p>The value must be a reference to an array of symbol names. By default, Marpa warns if a symbol is unproductive, but the warning is suppressed for any symbol named in the array. Setting the &quot;unproductive_ok&quot; named argument after grammar precomputation is useless, and itself results in a warning.</p>
<p>Unproductive symbols are symbols which can never derive a sentence. (A sentence is a string of zero or more terminals.) That means that unproductive symbols can never be part of a successful parse. Unproductive symbols often indicate errors in grammar design. But a user may have plans for these symbols, may wish to keep them as notes, or may simply wish to deal with them later.</p> <h3>warnings</h3>
<p>The value is a boolean. Warnings are written to the trace file handle. By default, warnings are on. Usually, an application will want to leave them on. If warnings are turned off, turning them back on after grammar precomputation is useless, and itself results in a warning.</p> <h2>Rule descriptors</h2>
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
</pre> <h3>Rule descriptors as hashes</h3>
<p>The long form descriptor of a rule is a reference to a hash of <b>rule properties</b>. In each key/value pair of this hash, the hash key is the rule property name and the hash value is the value of that property.</p> <h3>action</h3>
<p>The value of the &quot;action&quot; rule property is a string which specifies the semantics for the rule. For details, see the document on semantics.</p>
<p>The semantics of nulling symbols are dealt with on a per-symbol basis, rather than a per-rule basis. For this reason the &quot;action&quot; rule property is useless for empty rules. An exception is thrown if an &quot;action&quot; property is defined for an empty rule.</p> <h3>keep</h3>
<p>Separators in sequence rules are usually not semantically significant. By default, Marpa throws away separators during parse tree traversal and before node evaluation time, so that the semantic actions do not see the separators.</p>
<p>If the value of the &quot;keep&quot; rule property is a Perl true, Marpa keeps separators. This allows the semantic actions to examine them. The downside is that the work of distinguishing sequence separators from sequence items is pushed into the semantic actions. For details about the semantics, see the document on semantics.</p> <h3>lhs</h3>
<p>The value of the &quot;lhs&quot; rule property must be a string containing the name of the rule's left hand side symbol. Every Marpa rule must have a left hand side symbol.</p> <h3>min</h3>
<p>&quot;min&quot; must be 0, 1, or undefined. If &quot;min&quot; is 0 or 1, the rule is a <b>sequence rule</b>. If &quot;min&quot; is undefined, the rule is an ordinary <b>BNF rule</b>.</p>
<p>Only one symbol, called the <b>sequence item</b>, is allowed on the right hand side of a sequence rule. The sequence item may not be a nullable symbol. The input will be required to match the sequence item at least &quot;min&quot; times and will be allowed to match the sequence item an unlimited number of times.</p> <h3>null_ranking</h3>
<p>&quot;null_ranking&quot; is ignored unless the recognizer's &quot;ranking_method&quot; named argument is set to something other than its default. The &quot;null_ranking&quot; named argument allows the application to control the order in which rules with nullable symbols are returned by the &quot;value&quot; method. Such rules can match the same input in several ways depending on which symbols are nulled. These different ways of nulling symbols in a rule are called its null variants.</p>
<p>If &quot;null_ranking&quot; is undefined, the order of the null variants will be arbitrary. This is the default, and is acceptable to most applications. For details on using the &quot;null_ranking&quot; named argument, see the document on parse order.</p> <h3>proper</h3>
<p>By default, sequence rules with separators allow trailing separators, Perl-style. If the &quot;proper&quot; rule property is a Perl true, &quot;&quot;proper&quot;&quot; separation is enforced. In proper separation, separation must actually separate sequence items, and trailing separators are not allowed.</p> <h3>rank</h3>
<p>&quot;rank&quot; is ignored unless the recognizer's &quot;ranking_method&quot; named argument is set to something other than its default. The range allowed for &quot;rank&quot; is implementation-defined, but numbers in the range between -134,217,727 and 134,217,727 will always be allowed. &quot;rank&quot; is 0 by default. For details on using the &quot;rank&quot; named argument, see the document on parse order.</p> <h3>rhs</h3>
<p>The value of the &quot;rhs&quot; property is a reference to an array of strings containing the names of the rule's right hand symbols, in order. This array may be zero length, in which case this is an <b>empty rule</b> -- a rule with no symbols on the right hand side. A rule is also empty if there is no &quot;rhs&quot; specifier in its descriptor.</p> <h3>separator</h3>
<p>Any sequence rule may have a &quot;separator&quot; defined. The value must be a symbol name. By default, Marpa allows trailing separators. This is the usual style in Perl. The separator must not be a nullable symbol.</p> <h3>Rule descriptors as arrays</h3>
<pre>    rules =&gt; [
        [ 'E', [qw/E Add E/],      'do_add' ],
        [ 'E', [qw/E Multiply E/], 'do_multiply' ],
        [ 'E', [qw/Number/], ],
    ],
</pre>
<p>Rule descriptors may be given in &quot;short form&quot; -- as a reference to an array. The elements of the array, in order, are the &quot;lhs&quot; property, the &quot;rhs&quot; property, and the &quot;action&quot; property. The last two are optional. Omission of an optional property in a short form descriptor has the same effect that omitting the same optional property would have in the long form.</p> <h3>Duplicate rules</h3>
<p>Marpa throws an exception if a duplicate rule is added. Two BNF rules are considered duplicates if</p>
<ul> <li>Both rules have the same left hand symbol.</li> <li>Both rules have the same right hand symbols in the same order.</li>
</ul>
<p>Sequence rules are even more restricted. The LHS of a sequence rule may not be the LHS of another sequence rule. The LHS of a sequence rule also may not be the LHS of any BNF rule.</p>
<p>This restriction on the LHS of sequence rules is intended to make the definition of duplicate rules intuitive and their detection easy. It does not limit the expressiveness of Marpa grammars, because it is very easy to work around. One workaround to create an intermediate rule of length one, whose RHS is the sequence LHS symbol. The LHS of the intermediate rule can then be used, without restriction, as the LHS of other rules.</p> <h2>Symbol descriptors</h2>
<pre>    symbols =&gt; {
        MinusMinus =&gt; { terminal =&gt; 1 },
        Minus      =&gt; { terminal =&gt; 1 },
        Number     =&gt; { terminal =&gt; 1 },
    },
</pre>
<p>A symbol descriptor is a hash. In the key/value pairs of this hash, the hash key is the symbol property name and the hash value is the value of that property. The available symbol properties are as follows:</p> <h3>terminal</h3>
<p>A boolean. If true, it allows the symbol to be used as a terminal. If false, it disallows use of the symbol as a terminal. For details, see the section on terminals.</p> <h2>Copyright and License</h2>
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

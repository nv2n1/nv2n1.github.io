---
title: "Marpa::R2::Deprecated::NAIF::Semantics(3)"
name: "marpa-r2-deprecated-naif-semantics"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marpa-r2-deprecated-naif-semantics/"
description: "Marpa::R2::Deprecated::NAIF::Semantics – How the NAIF evaluates parses"
---

<p>Marpa::R2::Deprecated::NAIF::Semantics – How the NAIF evaluates parses</p> <h2>THE NAIF INTERFACE IS DEPRECATED</h2>
<p>This document describes the NAIF interface, which is deprecated. PLEASE DO NOT USE IT FOR NEW DEVELOPMENT.</p> <h2>Synopsis</h2>
<pre><code>    my $grammar = Marpa::R2::Grammar-&gt;new(
        {   start          =&gt; 'Expression',
            actions        =&gt; 'My_Actions',
            default_action =&gt; 'first_arg',
            rules          =&gt; [
                { lhs =&gt; 'Expression', rhs =&gt; [qw/Term/] },
                { lhs =&gt; 'Term',       rhs =&gt; [qw/Factor/] },
                { lhs =&gt; 'Factor',     rhs =&gt; [qw/Number/] },
                { lhs =&gt; 'Term', rhs =&gt; [qw/Term Add Term/], action =&gt; 'do_add' },
                {   lhs    =&gt; 'Factor',
                    rhs    =&gt; [qw/Factor Multiply Factor/],
                    action =&gt; 'do_multiply'
                },
            ],
        }
    );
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
    my $value = $value_ref ? ${$value_ref} : 'No Parse';</code></pre><h2>Overview</h2>
<p>This document deals with Marpa's low-level NAIF interface. If you are new to Marpa, or are not sure which interface you are interested in, or do not know what the Named Argment InterFace (NAIF) is, you probably want to look instead at the document on semantics for the SLIF interface.</p>
<p>The NAIF's semantics will be familiar to those who have used traditional methods to evaluate parses. A parse is seen as a parse tree. Nodes on the tree are evaluated recursively, bottom-up. Once the values of all its child nodes are known, a parent node is ready to be evaluated. The value of a parse is the value of the top node of the parse tree.</p>
<p>When a Marpa grammar is created, its semantics is specified indirectly, as <b>action names</b>. To produce the values used in the semantics, Marpa must do three things:</p>
<ul> <li>Determine the action name.</li> <li>Resolve the action name to an action.</li> <li>If the action is a rule evaluation closure, call it to produce the actual result.</li>
</ul>
<p>An action name is either reserved, or resolves to a Perl object. When it resolves to a Perl object, that object is usually a Perl closure -- code. If the Perl object action is code, it is a rule evaluation closure, and will be called to produce the result. When a Perl object action is some other kind of object, its treatment is as described below</p>
<p>An action name and action is also used to create the per-parse-tree variable, as described below.</p> <h2>Nodes</h2> <h3>Token nodes</h3>
<p>For every input token, there is an associated <b>token node</b>. Token nodes are leaf nodes in the parse tree. Tokens always have a <b>token symbol</b>. At lexing time, they can be assigned a <b>token value</b>. If no token value is assigned at lex time, the value of the token is a Perl &quot;undef&quot;.</p> <h3>Rule nodes</h3>
<p>If a node is not a token node, then it is a <b>rule node</b>. Rule nodes are always associated with a rule. It a rule's action is a rule evaluation closure, it is called at Node Evaluation Time.</p>
<p>The rule evaluation closures's arguments will be a per-parse-tree variable followed, if the rule is not nulled, by the values of its child nodes in lexical order. If the rule is nulled, the child node values will be omitted. A rule evaluation closure action is always called in scalar context.</p>
<p>If the action is a constant, it becomes the value of the rule node. If the action is a rule evaluation closure, its return value becomes the value of the node. If there is no action for a rule node, the value of the rule node is a Perl &quot;undef&quot;.</p> <h3>Sequence rule nodes</h3>
<p>Some rules are sequence rules. Sequence rule nodes are also rule nodes. Everything said above about rule nodes applies to sequence rule nodes. Specifically, the arguments to the value actions for sequence rules are the per-parse-tree variable followed by the values of the child nodes in lexical order.</p>
<p>The difference (and it is a big one) is that in an ordinary rule, the right hand side is fixed in length, and that length is known when you are writing the code for the value action. In a sequence rule, the number of right hand side symbols is not known until node evaluation time. The rule evaluation closure of a sequence rule must be capable of dealing with a variable number of arguments.</p>
<p>Sequence semantics work best when every child node in the sequence has the same semantics. When that is not the case, writing the sequence using ordinary non-sequence rules should be considered as an alternative.</p>
<p>By default, if a sequence rule has separators, the separators are thrown away before the value action is called. (Separators are described in the section introducing sequence rules.) This means that separators do not appear in the @_ array of the rule evaluation closure which is the value action. If the value of the &quot;keep&quot; rule property is a Perl true value, separators are kept, and do appear in the value action's @_ array.</p> <h3>Null nodes</h3>
<p>A null node is a special case of a rule node, one where the rule derives the zero-length, or empty string. When the rule node is a null node, the rule evaluation closure will be called with no child value arguments.</p>
<p>When a node is nulled, it must be as a result of a nullable rule, and the action name and action are those associated with that rule. An ambiguity can arise if there is more than one nullable rule with the same LHS, but a different action name. In that case the action name for the null nodes is that of the empty rule.</p>
<p>The remaining case is that of a set of nullable rules with the same LHS, where two or more of the rules have different action names, but none of the rules in the set is an empty rule. When this happens, Marpa throws an exception. To fix the issue, the user can add an empty rule. For more details, see the document on null semantics.</p> <h2>Action context</h2>
<pre>    sub do_S {
        my ($action_object) = @_;
        my $rule_id         = $Marpa::R2::Context::rule;
        my $grammar         = $Marpa::R2::Context::grammar;
        my ( $lhs, @rhs ) = $grammar-&gt;rule($rule_id);
        $action_object-&gt;{text} =
              &quot;rule $rule_id: $lhs ::= &quot;
            . ( join q{ }, @rhs ) . &quot;\n&quot;
            . &quot;locations: &quot;
            . ( join q{-}, Marpa::R2::Context::location() ) . &quot;\n&quot;;
        return $action_object;
    } ## end sub do_S
</pre>
<p>In addition to the per-parse-tree variable and their child arguments, rule evaluation closures also have access to <b>context variables</b>.</p>
<ul> <li>$Marpa::R2::Context::grammar is set to the grammar being parsed.</li> <li>$Marpa::R2::Context::rule is the ID of the current rule. Given the rule ID, an application can find its LHS and RHS symbols using the grammar's rule() method.</li> <li>Marpa::R2::Context::location() returns the start and end locations of the current rule.</li>
</ul> <h2>Bailing out of parse evaluation</h2>
<pre>    my $bail_message = &quot;This is a bail out message!&quot;;
    sub do_bail_with_message_if_A {
        my ($action_object, $terminal) = @_;
        Marpa::R2::Context::bail($bail_message) if $terminal eq 'A';
    }
    sub do_bail_with_object_if_A {
        my ($action_object, $terminal) = @_;
        Marpa::R2::Context::bail([$bail_message]) if $terminal eq 'A';
    }
</pre>
<p>The Marpa::R2::Context::bail() static method is used to &quot;bail out&quot; of the evaluation of a parse tree. It will cause an exception to be thrown. If its first and only argument is a reference, that reference is the exception object. Otherwise, an exception message is created by converting the method's arguments to strings, concatenating them, and prepending them with a message indicating the file and line number at which the Marpa::R2::Context::bail() method was called.</p> <h2>Parse trees, parse results and parse series</h2>
<p>When the semantics are applied to a parse tree, it produces a value called a <b>parse result</b>. Because Marpa allows ambiguous parsing, each parse can produce a <b>parse series</b> -- a series of zero or more parse trees, each with its own parse result. The first call to the the recognizer's &quot;value&quot; method after the recognizer is created is the start of the first parse series. The first parse series continues until there is a call to the the &quot;reset_evaluation&quot; method or until the recognizer is destroyed. Usually, an application is only interested in a single parse series.</p>
<p>When the &quot;reset_evaluation&quot; method is called for a recognizer, it begins a new parse series. The new parse series continues until there is another call to the the &quot;reset_evaluation&quot; method, or until the recognizer is destroyed.</p>
<p>Most applications will find that the order in which Marpa executes its semantics &quot;just works&quot;. A separate document describes that order in detail. The details can matter in some applications, for example, those which exploit side effects.</p> <h2>Finding the action for a rule</h2>
<p>Marpa finds the action for each rule based on rule and symbol properties and on the grammar named arguments. Specifically, Marpa attempts the following, in order:</p>
<ul> <li>Resolving an action based on the &quot;action&quot; property of the rule, if one is defined.</li> <li>If the rule is empty, and the &quot;default_empty_action&quot; named argument of the grammar is defined, resolving an action based on that named argument.</li> <li>Resolving an action based on the &quot;default_action&quot; named argument of the grammar, if one is defined.</li> <li>Defaulting to a Perl &quot;undef&quot; value.</li>
</ul>
<p>Resolution of action names is described below. If the &quot;action&quot; property, the &quot;default_action&quot; named argument, or the &quot;default_empty_action&quot; named argument is defined, but does not resolve successfully, Marpa throws an exception. Marpa prefers to &quot;fast fail&quot; in these cases, because they usually indicate a mistake that the application's author will want to correct.</p> <h2>Resolving action names</h2>
<p>Action names come from these sources:</p>
<ul> <li>The &quot;default_action&quot; named argument of Marpa's grammar.</li> <li>The &quot;default_empty_action&quot; named argument of Marpa's grammar.</li> <li>The &quot;action&quot; property of Marpa's rules.</li> <li>The &quot;new&quot; constructor in the package specified by the &quot;action_object&quot; named argument of the Marpa grammar.</li>
</ul> <h3>Reserved action names</h3>
<p>Action names that begin with a double colon (&quot;&quot;::&quot;&quot;) are reserved. At present only the &quot;::undef&quot; reserved action is documented for use outside of the DSL-based interfaces.</p>
<p><i>::undef</i></p>
<p>A constant whose value is a Perl &quot;undef&quot;. Perl is unable to distinguish reliably between a non-existent value and scalars with an &quot;undef&quot; value. This makes it impossible to reliably distinguish resolutions to a Perl &quot;undef&quot; from resolution problems. The &quot;&quot;::undef&quot;&quot; reserved action name should be preferred for indicating a constant whose value is a Perl &quot;undef&quot;.</p> <h3>Explicit resolution</h3>
<p>The recognizer's &quot;closures&quot; named argument allows the user to directly control the mapping from action names to actions. The value of the &quot;closures&quot; named argument is a reference to a hash whose keys are action names and whose hash values are references. Typically (but not always) these will be &quot;CODE&quot; refs.</p>
<p>If an action name is the key of an entry in the &quot;closures&quot; hash, it resolves to the closure referenced by the value part of that hash entry. Resolution via the &quot;closures&quot; named argument is called <b>explicit resolution</b>.</p>
<p>When explicit resolution is the only kind of resolution that is wanted, it is best to pick a name that is very unlikely to be the name of a Perl object. Many of Marpa::HTML's action names are intended for explicit resolution only. In Marpa::HTML those action names begin with an exclamation mark (&quot;!&quot;), and that convention is recommended.</p> <h3>Fully qualified action names</h3>
<p>If explicit resolution fails, Marpa transforms the action name into a <b>fully qualified</b> Perl name. An action name that contains a double colon (&quot;&quot;::&quot;&quot;) or a single quote (&quot;&quot;'&quot;&quot;) is considered to be a fully qualified name. Any other action name is considered to be a <b>bare action name</b>.</p>
<p>If the action name to be resolved is already a fully qualified name, it is not further transformed. It will be resolved in the form it was received, or not at all.</p>
<p>For bare action names, Marpa tries to qualify them by adding a package name. If the &quot;actions&quot; grammar named argument is defined, Marpa uses it as the package name. Otherwise, if the &quot;action_object&quot; grammar named argument is defined, Marpa uses it as the package name. Once Marpa has fully qualified the action name, Marpa looks for a Perl object with that name.</p>
<p>Marpa will not attempt to resolve an action name that it cannot fully qualify. This implies that, for an action name to resolve successfully, one of these five things must be the case:</p>
<ul> <li>The action name is one of the reserved action names.</li> <li>The action name resolves explicitly.</li> <li>The action name is fully qualified to begin with.</li> <li>The &quot;actions&quot; named argument is defined.</li> <li>The &quot;action_object&quot; named argument is defined.</li>
</ul>
<p>Marpa's philosophy is to require that the programmer be specific about action names. This can be an inconvenience, but Marpa prefers this to silently executing unintended code.</p>
<p>If the user wants to leave the rule evaluation closures in the &quot;main&quot; namespace, she can specify &quot;main&quot; as the value of the &quot;actions&quot; named argument. But it can be good practice to keep the rule evaluation closures in their own namespace, particularly if the application is not small.</p> <h3>Types of Perl actions</h3>
<p>Actions resolve in three ways: to reserved actions, to Perl rule evaluation closures and to Perl variable actions. The following are tried, in order.</p>
<ul> <li>If an action name begins with a double colon (&quot;&quot;::&quot;&quot;), it will resolve to a reserved action, or not at all.</li> <li>If the fully qualified form of an action name is the name of a Perl subroutine in the symbol table, the action name resolves to the Perl subroutine. That subroutine then becomes a Perl rule evaluation closure.</li> <li>If the fully qualified form of an action name is the name of a Perl scalar variable in the symbol table, the action name resolves to the Perl variable. Note that, for this purpose, a Perl reference variable is considered as one type of Perl scalar.</li> <li>Other kinds of Perl objects in the symbol table that match the fully qualified name, such as arrays and hashes, are ignored. Note that, while resolution to arrays and hashes is not allowed, resolution to references to arrays and hashes is permitted.</li>
</ul>
<p>Resolution to a Perl rule evaluation closure or to a Perl variable may came from explicit resolution. Explicit resolution always takes place via a reference, and requires an extra level of indirection. For resolution to a rule evaluation closure, the closure must be provided in the form of a reference to the closure. For resolution to a Perl variable, the variable has to be provided in the form of a reference to the variable. If the Perl variable is a reference, that means adding another level of indirection.</p> <h3>Modifying Perl variable actions</h3>
<p>When resolution is to a Perl variable, it is possible to modify the value of the variable. In practice, this will usually be a bad idea. The Perl variable reference actions should be treated as read-only constants, and never modified.</p>
<p>This is because multiple resolutions to a Perl variable will always point to the same contents. Any modification to those contents will be seen by other users of that Perl variable. In other words, the modification will have global effect. For this reason modifying the referents of reference actions is almost always bad practice at the least, and is often an error.</p>
<p>For example, assume that actions are in a package named &quot;My_Nodes&quot;, which contains a hash reference named &quot;empty_hash&quot;,</p>

<pre>        package My_Nodes;
        our $empty_hash = {};
</pre>
<p>It can be tempting, in building objects which are hashes, to start with a leaf node whose action is &quot;empty_hash&quot; and to add contents to it as the object is passed up the evaluation tree. But $empty_hash points to a single hash object. This single hash object will shared by all nodes, with all nodes seeing each other's changes. Worse, all Marpa parsers which use the same &quot;My_Nodes&quot; namespace will share the same hash object. An application which needs an action which produces an empty hash should have the action resolve to a Perl rule evaluation closure that returns &quot;{}&quot;.</p> <h3>Visibility and resolution</h3>
<p>When Perl closures and variables are used for the semantics, they must be visible in the scope where the semantics are <b>resolved</b>. The action names are usually <b>specified</b> with the grammar, but action <b>resolution</b> takes place in the recognizer's &quot;value&quot; method. This can sometimes be a source of confusion. For example, if a Perl closure is visible when the action is specified, but goes out of scope before the action name is resolved, resolution will fail.</p> <h2>The per-parse-tree variable</h2>
<p>In the Tree Setup Phase, Marpa creates a per-parse-tree variable. This becomes the first argument of the rule evaluation closures for the rule nodes. If the grammar's &quot;action_object&quot; named argument is not defined, the per-parse-tree variable is initialized to an empty hash ref.</p>
<p>Most data for the value actions of the rules will be passed up the parse tree. The actions will see the values of the rule node's child nodes as arguments, and will return their own value to be seen as an argument by their parent node. The per-parse-tree variable can be used for data which does not conveniently fit this model.</p>
<p>The lifetime of the per-parse-tree variable extends into the Tree Traversal Phase. During the Tree Traversal Phase, Marpa's internals never alter the per-parse-tree variable -- it is reserved for use by the application.</p> <h3>Action object constructor</h3>
<p>If the grammar's &quot;action_object&quot; named argument has a defined value, that value is treated as the name of a class. The <b>action object constructor</b> is the &quot;new&quot; method in the &quot;action_object&quot; class.</p>
<p>The action object constructor is called in the Tree Setup Phase. The return value of the action object constructor becomes the per-parse-tree variable. It is a fatal error if the grammar's &quot;action_object&quot; named argument is defined, but does not name a class with a &quot;new&quot; method.</p>
<p>Resolution of the action object constructor is resolution of the <b>action object constructor name</b>. The action object constructor name is formed by concatenating the literal string &quot;&quot;::new&quot;&quot; to the value of the &quot;action_object&quot; named argument.</p>
<p>All standard rules apply when resolving the action object constructor name. In particular, bypass via explicit resolution applies to the action object constructor. If the action object constructor name is a hash key in the evaluator's &quot;closures&quot; named argument, then the value referred to by that hash entry becomes the action object constructor.</p>
<p>If a grammar has both the &quot;actions&quot; and the &quot;action_object&quot; named arguments defined, all action names <b>except</b> for the action object constructor will be resolved in the &quot;actions&quot; package or not at all. The action object constructor is always in the &quot;action_object&quot; class, if it is anywhere.</p> <h2>Parse order</h2>
<p>If a parse is ambiguous, all parses are returned, with no duplication. By default, the order is arbitrary, but it is also possible to control the order. Details are in the document on parse order.</p> <h2>Infinite loops</h2>
<p>Grammars with infinite loops (cycles) are generally regarded as useless in practical applications, but Marpa allows them. Marpa can accurately claim to support <b>every grammar</b> that can be written in BNF.</p>
<p>If a grammar with cycles is ambiguous, it can produce cycle-free parses and parses with finite-length cycles, as well as parses with infinite length cycles. Marpa will parse with grammars that contain cycles, and Marpa's evaluator will iterate through the values from the grammar's cycle-free parses. For those who want to know more, the details are in a separate document.</p> <h2>Copyright and License</h2>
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

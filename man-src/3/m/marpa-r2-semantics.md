---
title: "Marpa::R2::Semantics(3)"
name: "marpa-r2-semantics"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marpa-r2-semantics/"
description: "Marpa::R2::Semantics – How the SLIF evaluates parses"
---

<p>Marpa::R2::Semantics – How the SLIF evaluates parses</p> <h2>Synopsis</h2>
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
<p>This document describes the semantics for Marpa's primary interface, the SLIF.</p> <h2>What is semantics?</h2>
<p>A parser is an algorithm that takes a string of symbols (tokens or characters) and finds a structure in it. Traditionally, that structure is a tree.</p>
<p>Rarely is an application interested only in the tree. Usually the idea is that the string &quot;means&quot; something: the idea is that the string has a <b>semantics</b>. Traditionally and most often, the tree is an intermediate step in producing a value, a value which represents the &quot;meaning&quot; or &quot;semantics&quot; of the string.</p>
<p>&quot;Evaluating&quot; a tree means finding its semantics. The rest of this document describes Marpa's methods for evaluating trees. Those of you who have dealt with other traditional parsers, such as yacc and bison, will find Marpa's approach familiar.</p> <h2>Instances</h2>
<p>At the start of evaluation, semantics is associated with instances of rule alternatives or of lexemes. An <b>instance</b> is an occurrence in terms of G1 locations. Every instance has two locations: a start location and an end location.</p>
<p>A rule alternative is the LHS of a rule, together with one of its RHS alternatives. Unless a rule is a prioritized rule, it has exactly one rule alternative.</p>
<p>Prioritized rules very often only have one rule alternative, in which case they are called trivial prioritized rules. But prioritized rules may have many rule alternatives.</p>
<p>When a rule has only one rule alternative, or when context makes it clear what is meant, a rule alternative is often simply called a rule. In particular, a <b>rule alternative instance</b> is almost always called simply a <b>rule instance</b>.</p> <h2>Nodes</h2>
<p>In a parse tree, nodes are points where the tree branches or terminates. Tree terminations are also called terminals or &quot;leaves&quot;.</p>
<p>Every rule instance in a Marpa parse is represented by a branch point (or &quot;node&quot;) in the tree. The topmost node of a tree is its &quot;root node&quot;. (Trees are easiest to draw upside down, so traditionally in programming, the top of a tree is its root.)</p>
<p>A node, or branch point, &quot;branches&quot; into zero or more &quot;child nodes&quot;. The node just above a child node, the one from which the child node branches out, is called its parent node.</p>
<p>If the node is for a non-quantified rule instance, the parent node is the LHS of the rule, and the child nodes are the RHS of the rule alternative. If the node is for a quantified rule, the parent node is the LHS of the quantified rule, and the child nodes are the items of the sequence of symbols on the right hand side. If the node is for a lexeme, the node represents the lexeme's symbol and there will be no child nodes.</p>
<p>A parent node can have zero or more children. Rule instances with zero children are nulled rule instances, and are &quot;leaf nodes&quot;. Leaf nodes are also called <b>terminals</b>. In Marpa's parse trees, every terminal is either a lexeme or a nulled rule instance.</p>
<p>In Marpa, evaluation only takes place within the structural (G1) subgrammar, and the descriptions of the behaviors of rule and lexeme instances below applies only to the G1 subgrammar. L0 rule alternatives and terminal symbols do not become nodes in the parse tree, and are never evaluated.</p> <h2>The order of node evaluation</h2>
<p>The nodes of a Marpa parse tree are evaluated recursively, left-to-right and bottom-up. This means that, when a parent node is evaluated, the values of all child nodes are known and available for use by the semantics. The final value of a parse is the value of the top node of the parse tree.</p> <h2>Parse trees</h2>
<p>The calls of the value() method by a SLIF recognizer produce a series of zero or more parses trees, called a <b>parse series</b>. A recognizer will have only one parse series, unless it calls the series_restart() method.</p>
<p>There may be zero parses in a parse series, because there may be no valid parse of a virtual input. There may be more than one parse in a parse series, because Marpa allows ambiguous parsing. Full details about the life cycle of a Marpa recognizer, including a full treatment of parse series can be found in another document.</p> <h2>Nulled subtrees</h2>
<p>A nulled subtree is a subtree of the parse tree formed by a nulled node and its direct and indirect child nodes. (All these child nodes will also be nulled nodes.) Before evaluation, Marpa prunes all nulled subtrees back to their topmost nulled node. Of all the ways of dealing with nulled subtrees, this is the simplest and Marpa's users have found it a natural approach. More detail on the semantics of nulled symbols and subtrees can be found in a separate document.</p> <h2>Actions and how Marpa finds them</h2>
<p>The way in which the SLIF finds the value of a node is called that node's <b>action</b>. Actions can be explicit or implicit. An explicit action is one that is explicitly specified by the application, in one of the ways to be described below. A node's implicit action is the one it performs if it has no explicit action.</p> <h3>Lexeme actions</h3>
<p>The implicit action for a lexeme is to return its literal value in the input stream, as a string. An explicit default action name for lexemes may be set using the the lexeme default statement. A lexeme action cannot be a Perl closure action -- it must be one of the built-in actions that are appropriate for lexemes.</p> <h3>Rule actions</h3>
<p>The implicit action for a rule instance is to return a Perl &quot;undef&quot;. An explicit action for a RHS alternative can be specified using the &quot;action&quot; adverb for the its RHS alternative. A default explicit action for RHS alternatives can be specified with a default pseudo-rule.</p> <h3>Nulled symbol actions</h3>
<p>As mentioned, nulled subtrees are pruned back to their topmost symbol. Lexemes are never nulled, so a nulled symbol is always the LHS of a rule instance, and the action is determined from the rule alternative, as just described.</p>
<p>A complication arises if the symbol appears on the LHS of more than one nullable rule alternative. Because the symbol is nulled, the input is no help in determining which rule alternative to use. The rule alternative whose semantics are used for a nulled symbol is determined as follows:</p>
<ul> <li>If all nullable rule alternatives have the same semantics, that semantics is used.</li> <li>If one of the nullable rule alternatives is empty (that is, has a zero-length RHS), then the empty alternative's semantics are used.</li> <li>In the remaining case, two or more of the rule alternatives have different action names, but none of the alternatives has a zero-length RHS. When this happens, Marpa throws an exception. One easy way to fix the issue, is to add an empty rule with the intended semantics.</li>
</ul>
<p>In determining whether the semantics of two nullable rule alternatives are &quot;the same&quot;, the blessing is taken into account. Two rule alternatives are considered to have different semantics if they are blessed differently. The SLIF's null semantics are described in more detail in a separate document.</p> <h2>Blessings</h2>
<p>Part of a rule alternative's or lexeme's action may be a blessing. A blessing is the name of a Perl package. In the case of a rule evaluation closure, the argument containing its child values will be blessed into that package.</p>
<p>Not all actions are rule evaluation closures. An action may be, for example, an array descriptor action. In cases where the action is not a rule evaluation closure, the value of the action will be blessed into that package.</p>
<p>Only Perl objects pointed to by references can be blessed. It is a fatal error to try to use a blessing with an inappropriate action.</p>
<p>Implicitly (that is, if no blessing was explicitly specified), an action is not blessed. The implicit action itself cannot be blessed -- an attempt to do so is a fatal error.</p>
<p>Explicit blessings are made using the &quot;bless&quot; adverb. The &quot;bless&quot; adverb is allowed</p>
<ul> <li>for RHS alternatives;</li> <li>for lexemes;</li> <li>for the default lexeme statement;</li> <li>and for the default pseudo-rule.</li>
</ul>
<p>An L0 RHS alternative cannot have a &quot;bless&quot; adverb.</p>
<p>The value of a &quot;bless&quot; adverb is called a <b>blessing</b>. If the blessing is a Perl word (a string of alphanumerics or underscores), the name of the class will be formed by prepending the value of the &quot;bless_package&quot; named argument, followed by a double colon (&quot;&quot;::&quot;&quot;).</p>
<p>If the blessing begins with a double colon (&quot;&quot;::&quot;&quot;), it is a reserved blessing. The reserved blessings are as follows:</p>
<dl> 
<dt>&quot;::undef&quot;</dt> 
<dd>The RHS alternatives or lexemes will not be blessed. When this document states that a RHS alternative or lexeme has a blessing of &quot;::undef&quot;, it means exactly the same thing as when it states that a RHS alternative or lexeme will not be blessed. For both RHS alternatives and lexemes, the implicit blessing is &quot;::undef&quot;.</dd> 
<dt>&quot;::lhs&quot;</dt> 
<dd>The RHS alternative is blessed into a class whose name is based on the LHS of the RHS alternative. A blessing of &quot;::lhs&quot; is not allowed for a lexeme. <p>The class will be the name of the LHS with whitespace changed to an underscore. (As a reminder, the whitespace in symbol names will have been normalized, with leading and trailing whitespace removed, and all other whitespace sequences changed to a single ASCII space.) When a &quot;::lhs&quot; blessing value applies to a rule alternative, it is a fatal error if the LHS contains anything other than alphanumerics and whitespace. In particular, the LHS cannot already contain an underscore (&quot;&quot;_&quot;&quot;). The &quot;::lhs&quot; blessing is most useful in a default pseudo-rule.</p> </dd> 
<dt>&quot;::name&quot;</dt> 
<dd>The lexeme is blessed into a class whose name is based on the name of the lexeme. The &quot;::name&quot; blessing is not allowed for a RHS alternative. <p>The class is derived from the symbol name in the same way, and subject to the same restrictions, as described above for deriving a class name from the LHS of a rule alternative. The &quot;::name&quot; reserved blessing is most useful in the lexeme default statement.</p> </dd>
</dl>
<p>If any rule alternative or lexeme of a SLIF grammar has a blessing other than &quot;::undef&quot;, a &quot;bless_package&quot; is required, and failure to specify one results in a fatal error.</p> <h2>Explicit actions</h2>
<p>There are four kinds of explicit action names:</p>
<ul> <li>Array descriptors</li> <li>Reserved action names</li> <li>Perl identifiers</li> <li>Perl names</li>
</ul>
<p>An explicit action is either a built-in action or a Perl closure action. Array descriptors and reserved action names are <b>built-in actions</b>. The other actions are <b>Perl closure actions</b>.</p> <h2>Array descriptor actions</h2>
<pre>    lexeme default = action =&gt; [ start, length, value ]
        bless =&gt; ::name latm =&gt; 1
</pre>
<p>If an action is enclosed in square brackets, it is an <b>array descriptor</b>, and the value of the lexeme or rule alternative will be an array. Inside the array descriptor is a comma separated list of zero or more array item descriptors. The <b>array item descriptors</b> are keywords that describe how the array is to be filled out.</p>
<p>If the array descriptor is an empty pair of square brackets (&quot;&quot;[]&quot;&quot;), then there are zero array item descriptors, and the value will be an empty array. Otherwise the array item descriptors are interpreted as lists and those lists are used to fill out the array.</p>
<dl> 
<dt>&quot;g1len&quot;</dt> 
<dd>The &quot;g1len&quot; array item descriptor puts a single-element list into the array. That one element will be the length of the rule or lexeme instance, in G1 locations.</dd> 
<dt>&quot;g1length&quot;</dt> 
<dd>THE &quot;g1length&quot; ARRAY ITEM DESCRIPTOR IS DEPRECATED. It exists for hostirical reasons. The &quot;g1length&quot; array item descriptor puts a single-element list into the array. That one element is &quot;g1len&quot; plus one.</dd> 
<dt>&quot;g1start&quot;</dt> 
<dd>The &quot;g1start&quot; array item descriptor puts a single-element list into the array. That one element will be the G1 start location of the rule or lexeme instance. Together the &quot;g1length&quot; and &quot;g1start&quot; array item descriptors describe a G1 location span. <p>Typical applications will prefer to use the &quot;start&quot; and &quot;length&quot; array item descriptors, which report their results in terms of physical input stream locations, instead of G1 locations. G1 locations are useful in special cases, for example with application which do not scan monotonically forward in the physical input, but instead jump backwards in it. G1 locations are described in detail in another document.</p> </dd> 
<dt>&quot;length&quot;</dt> 
<dd>The &quot;length&quot; array item descriptor puts a single-element list into the array. That one element will be the length of the rule or lexeme instance. Length is in characters.</dd> 
<dt>&quot;lhs&quot;</dt> 
<dd>The &quot;lhs&quot; array item descriptor puts a single-element list into the array. That one element will be the LHS symbol ID of the rule. Because of historical reasons, for a lexeme instance, it will the symbol ID, but for a nulling symbol it will be a Perl &quot;undef&quot;.</dd> 
<dt>&quot;name&quot;</dt> 
<dd>The &quot;name&quot; array item descriptor puts a single-element list into the array. This will always be a string. For a rule whose name is defined, that one element will be the rule name. For an unnamed rule, it will be the name of the LHS symbol. For a lexeme, it will be the symbol name of the lexeme. For a nulling symbol it will be the name of that symbol.</dd> 
<dt>&quot;rule&quot;</dt> 
<dd>The &quot;rule&quot; array item descriptor puts a single-element list into the array. For a rule, that one element will be the rule ID. In other cases, that one element will be a Perl &quot;undef&quot;.</dd> 
<dt>&quot;start&quot;</dt> 
<dd>The &quot;start&quot; array item descriptor puts a single-element list into the array. That one element will be the start location of the rule or lexeme instance. The start location is an offset in the input string. The elements of the &quot;length&quot; and &quot;start&quot; item descriptors are defined such that the end location is always start location plus length.</dd> 
<dt>&quot;symbol&quot;</dt> 
<dd>The &quot;symbol&quot; array item descriptor puts a single-element list into the array. This will always be the name of a symbol. For a rule, it will be the name of the LHS symbol. For a lexeme, it will be the symbol name of the lexeme. For a nulling symbol it will be the name of that symbol.</dd> 
<dt>&quot;value&quot;</dt> 
<dd>For a rule alternative, the &quot;value&quot; array item descriptor puts a list of zero or more elements into the array. The list will contain the values of the rule instance's children, in left-to-right order. <p>For a lexeme, the &quot;value&quot; array item descriptor puts a single-element list into the array. That one element will be a list containing a single element, the token value of the lexeme.</p> </dd> 
<dt>&quot;values&quot;</dt> 
<dd>The &quot;value&quot; and &quot;values&quot; array item descriptors are synonyms, and may be used interchangeably for both rule alternatives and lexemes.</dd>
</dl> <h3>Example</h3>
<p>The array item descriptors fill out the array in the order in which they appear in the array descriptor. For example, if we are dealing with a rule, and the array descriptor is &quot;&quot;[ start, length, value ]&quot;&quot;, then the return value is an reference to an array, whose length will vary, but which will contain at least two elements. The first element will be the start location in the input string of this rule instance, and the second will be its length. The remaining elements will be the values of the rule instance's RHS children, in lexical order. If the rule instance is nulled, the array will contain only two elements: start location and length.</p> <h2>Reserved action names</h2>
<p>If the action value begins with a double colon (&quot;&quot;::&quot;&quot;), it is a reserved action. The following are recognized:</p>
<ul> <li>&quot;::array&quot; <p>&quot;::array&quot; is equivalent to &quot;[values]&quot;. This means that, for both lexeme and rule instances, the actions &quot;[values]&quot;, &quot;[value]&quot; and &quot;::array&quot; will do exactly the same thing.</p> </li> <li>&quot;::first&quot; <p>The value of the rule instance is that of the rule instance's first child. If there is no such child, the value is a Perl &quot;undef&quot;. It is a fatal error if a RHS alternative with a &quot;::first&quot; action is blessed. It is also a fatal error to use a &quot;::first&quot; action with a lexeme.</p> </li> <li>&quot;::undef&quot; <p>The value of the rule or lexeme instance will be a Perl &quot;undef&quot;. It is a fatal error if a RHS alternative with an &quot;::undef&quot; action is blessed.</p> </li>
</ul> <h2>Perl identifiers as action names</h2>
<p>An action name is considered to be a Perl identifier, if it is a sequence of one or more alphanumerics and underscores. If the action name is a Perl identifier, it is treated as the name of a Perl variable. To successfully resolve to actions, Perl identifiers must be resolved to Perl names, as described below.</p> <h2>Perl names as action names</h2>
<p>For this purpose, a Perl name is a series of two or more Perl identifiers separated by double colons (&quot;&quot;::&quot;&quot;). Note that, by this definition, a Perl name cannot start with a double colon. Action names starting with double colons are always treated as reserved action names.</p>
<p>Action names which are Perl names by this definition are treated as if they were fully qualified Perl names. Fully qualified Perl names are resolved to variables in Perl's namespace, as described below.</p> <h2>The semantics package</h2>
<p>To resolve Perl identifiers to Perl names, a semantics package must be defined. The semantics package can be defined using the SLIF recognizer's &quot;semantics_package&quot; named argument, or it can be taken from the argument to the first value() call of the parse series. (All of a recognizer's value() method calls refer to a single parse series unless the recognizer calls the series_restart() method.) The &quot;semantics_package&quot; named argument takes precedence.</p>
<p>If the arguments to the value() method are used to specify the semantics package, within a parse series they must consistently specify the same package. For details, see the description of SLIF recognizer's value() method.</p>
<p>If the user wants the Perl variables implementing the semantics in the &quot;main&quot; namespace, she can specify &quot;main&quot; as the semantics package. This is fine for small scripts and applications. For a large project, it is usually good practice to keep Perl variables intended for use by Marpa's semantics in their own namespace.</p> <h2>Resolving Perl identifiers to Perl names</h2>
<p>A Perl identifier is resolved to a Perl name by prepending the semantic package, followed by a double colon (&quot;&quot;::&quot;&quot;). For a Perl identifier to resolve successfully to a Perl name, a semantics package must be defined.</p>
<p>For example, if the action name is &quot;&quot;some_var&quot;&quot;, the action name will be regarded as a Perl identifer. If the semantics package is &quot;&quot;My_Actions&quot;&quot;, Marpa will convert the action name to &quot;&quot;My_Actions::some_var&quot;&quot;, and hand it on for processing as a fully qualified Perl name.</p> <h2>Resolving Perl names to Perl variables</h2>
<p>Once Marpa has a fully qualified Perl name, it looks in Perl's symbol tables for a Perl variable with that name, either the name of a subroutine, or of a scalar. It is important to note that for the purposes of Perl's symbol tables, and therefore for the purposes of Marpa's resolution of Perl names, references are scalars.</p>
<p>If Marpa finds a Perl subroutine with that fully qualified Perl name, the action name is resolved to that subroutine, which then becomes a <b>rule evaluation closure</b>. If Marpa does not find a Perl subroutine with that name, but does find a Perl scalar with that name, the action name is resolved to that Perl scalar. (Again, for this purpose a Perl reference is a kind of Perl scalar.)</p> <h2>Executing rule evaluation closures</h2>
<p>A rule evaluation closure action is always called in scalar context, and its return value will be used as the value of its node. Arguments to the rule evaluation closure will be as follows:</p>
<ul> <li>If the rule instance is not nulled and the rule alternative is not blessed, the second and subsequent arguments are the values of its child nodes, in lexical order.</li> <li>If the rule instance is nulled, there will be only one argument: the per-parse argument.</li> <li>If the rule alternative is blessed, and the rule instance is not nulled, the closure will always have exactly two arguments. The first will be the per-parse argument, and the second will be a blessed array that contains the child values in lexical order. (The grouping of child values into an array is required in order to allow the blessing to take effect.)</li>
</ul>
<p>Note that, in every case, the first argument of a rule evaluation closure is the per-parse argument.</p> <h2>Quantified rule nodes</h2>
<p>Everything just said about rule nodes applies to nodes for quantified rules. But there is a difference between quantified rules and others, and it a big one if you are writing a rule evaluation closure.</p>
<p>In other rules, the right hand side is fixed in length, and therefore the number of child nodes is known in advance. This is not the case with a quantified rule. The rule evaluation closure for a quantified rule must be capable of dealing with a variable number of child nodes.</p> <h2>Action context</h2>
<pre>    sub do_S {
        my ($action_object) = @_;
        my $rule_id         = $Marpa::R2::Context::rule;
        my $slg             = $Marpa::R2::Context::slg;
        my ( $lhs, @rhs ) =
            map { $slg-&gt;symbol_display_form($_) } $slg-&gt;rule_expand($rule_id);
        $action_object-&gt;{text} =
              &quot;rule $rule_id: $lhs ::= &quot;
            . ( join q{ }, @rhs ) . &quot;\n&quot;
            . &quot;locations: &quot;
            . ( join q{-}, Marpa::R2::Context::location() ) . &quot;\n&quot;;
        return $action_object;
    } ## end sub do_S
</pre>
<p>In addition to the per-parse argument and their child values, rule evaluation closures also have access to <b>context variables</b>.</p>
<ul> <li>$Marpa::R2::Context::slg is set to the SLIF grammar being parsed.</li> <li>$Marpa::R2::Context::rule is the ID of the current rule alternative. Given the rule alternative ID, an application can find its LHS and RHS symbols using the SLIF grammar's rule_expand() method.</li> <li>Marpa::R2::Context::location() returns the start and end G1 locations of the current rule instance. Note that these are G1 locations, not input stream locations.</li>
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
<p>The Marpa::R2::Context::bail() static method is used to &quot;bail out&quot; of the evaluation of a parse tree. It will cause an exception to be thrown. If its first and only argument is a reference, that reference is the exception object. Otherwise, an exception message is created by converting the method's arguments to strings, concatenating them, and prepending them with a message indicating the file and line number at which the Marpa::R2::Context::bail() method was called.</p> <h2>Perl scalars as actions</h2>
<p>If a Perl scalar is the action, it becomes the value of the node, as is. References are scalars in this context so that, for example, the value of the node could be a reference to an array.</p>
<p>Another possibility is that the Perl scalar action is a reference to code. What happens in this case is very different from the case where the action is a rule evaluation closure. A rule evaluation closure is executed to produce the value of the node. In contrast, the reference to a subroutine is <b>NOT</b> executed -- it becomes the value of the node directly.</p>
<p>Assuming no trickery, such as use of Perl's &quot;local&quot; keyword, takes place, resolution to a Perl scalar will always resolve to a single, global scalar. Any modification of this scalar will be seen by other nodes of the current parse, and by other parses. All this suggests that, as a matter of good practice, Perl scalar actions should only be used as constants.</p>
<p>For example, assume that actions are in a package named &quot;My_Actions&quot;, which contains a hash reference named &quot;empty_hash&quot;,</p>

<pre>        package My_Actions;
        our $empty_hash = {};
</pre>
<p>It can be tempting, in building objects which are hashes, to start with a left node whose action is &quot;empty_hash&quot; and to add contents to it as the object is passed up the evaluation tree. But $empty_hash points to a single hash object. This single hash object will shared by all nodes, with all nodes seeing each other's changes. Worse, all Marpa parsers which use the same &quot;My_Actions&quot; namespace will share the same hash object. The correct way to define an &quot;empty_hash&quot; action that initializes an empty hash is as a rule evaluation closure that returns &quot;{}&quot;.</p>

<pre>        sub My_Actions::empty_hash { return {}; }
</pre> <h2>Visibility of Perl object actions</h2>
<p>Most applications do not manipulate the Perl symbol table at runtime, and do not make use of Perl's &quot;local&quot; keyword for declarations. Applications which use the Perl global namespace in conventional ways, and which use the same names to point to the same variables throughout Marpa execution, can ignore questions about the visibility of the Perl variables used in actions.</p>
<p>Less conventional applications should be aware that, for resolution from a Perl name to a Perl variable to take place, that Perl name must refer to the intended variable, and this variable must be visible, at the time when actions are resolved. The timing of action resolution is specified in a separate document.</p> <h2>The per-parse argument</h2>
<p>The first argument of every rule evaluation closure is the <b>per-parse</b> argument. This is initialized</p>
<ul> <li>To the argument to the SLIF recognizer's value() method, if that argument is defined.</li> <li>Otherwise, to the result returned by the per-parse constructor, if there is a per-parse constructor.</li> <li>Otherwise, as a last resort, to an empty hashref.</li>
</ul>
<p>The per-parse argument is destroyed once the evaluation of the parse tree is finished. Between creation and destruction, the per-parse argument is not touched by Marpa's internals -- it is reserved for use by the application.</p>
<p>The primary way of passing data while evaluating a parse tree is purely functional -- results from child nodes are passed up to parent nodes. Applications can use the per-parse argument for data which does not conveniently fit the functional model. Symbol tables are one common example of data that is best handled outside the functional model.</p> <h2>The per-parse constructor</h2>
<p>The per-parse constructor is the new() method of the semantics package. If there is no semantics package, or if it has no new() method, there is no per-parse constructor. The per-parse constructor is called with one argument: the name of the semantics package.</p>
<p>The per-parse constructor is called in the Parse Tree Setup Subphase. The Parse Tree Setup Subphase occurs during the first call to a recognizer's value() method in a parse series. (All of a recognizer's value() method calls refer to a single parse series unless the recognizer calls the series_restart() method.) More details about Parse Tree Setup Subphase can be found in the document that describes the processing phases of Marpa's semantics.</p> <h2>Parse order</h2>
<p>If a parse is ambiguous, all parses are returned, with no duplication. By default, the order is arbitrary, but it is also possible to control the order. Details are in the document on parse order.</p> <h2>Infinite loops</h2>
<p>Grammars with infinite loops (cycles) are generally regarded as useless in practical applications. Due to lack of interest, the SLIF does not support them, although Libmarpa itself and Marpa's thin interface do.</p> <h2>Copyright and License</h2>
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

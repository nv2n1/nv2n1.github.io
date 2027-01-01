---
title: "Perl::Critic::DEVELOPER(3)"
name: "perl-critic-developer"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-developer/"
description: "Perl::Critic::DEVELOPER – How to make new Perl::Critic::Policy modules."
---

<p>Perl::Critic::DEVELOPER – How to make new Perl::Critic::Policy modules.</p> <h2>DESCRIPTION</h2>
<p>For developers who want to create custom coding standards, the following tells how to create a Policy module for Perl::Critic. Although the Perl::Critic distribution already includes a number of Policies based on Damian Conway's book <i>Perl Best Practices</i> (which will be referred to via &quot;<i>PBP</i>&quot; from here on), Perl::Critic is not limited to his guidelines and can be used to enforce any practice, preference, or style that you want to follow. You can even write Policies to enforce contradictory guidelines. All you need to do is write a corresponding Perl::Critic::Policy subclass, which may require as little as 10 lines of code.</p> <h2>BACKGROUND</h2>
<p>The heart of Perl::Critic is PPI, a parser and lexer for Perl. PPI transforms Perl source code into a Document Object Model (DOM). Each token in the document is represented by a PPI class, such as PPI::Token::Operator or PPI::Token::Word, and then organized into structure classes, like PPI::Statement::Expression and PPI::Structure::Subroutine. The root node of the hierarchy is the PPI::Document.</p>
<p>The Perl::Critic engine traverses each node in the PPI::Document tree and invokes each of the Perl::Critic::Policy subclasses at the appropriate node. The Policy can inspect the node, look at the surrounding nodes, and do whatever else it wants. If the Policy decides that a coding standard has been violated, it returns one or more Perl::Critic::Violation objects. If there are no violations, then the Policy returns nothing.</p>
<p>Policies are usually written based on existing policies, so let's look at one to see how it works. The <i>RequireBlockGrep.pm</i> Policy is relatively simple and demonstrates most of the important issues. The goal of this Policy is to enforce that every call to &quot;grep&quot; uses a block for the first argument and not an expression. The reasons for this Policy are discussed in detail in <i>PBP</i>.</p> <h2>EXAMPLE POLICY</h2>
<p>First, the Policy module needs to have a name. Perl::Critic uses Module::Pluggable to automatically discover all modules in the &quot;Perl::Critic::Policy&quot; namespace. Also, we've adopted the convention of grouping Policies into directories according to the chapters of <i>PBP</i>. Since the goal of this Policy is to enforce the use of block arguments to &quot;grep&quot; and it comes from the &quot;Builtin Functions&quot; chapter of <i>PBP</i>, we call it &quot;Perl::Critic::Policy::BuiltinFunctions::RequireBlockGrep&quot;.</p>

<pre>    package Perl::Critic::Policy::BuiltinFunctions::RequireBlockGrep;
</pre>
<p>Next, we set some pragmas and load the modules that we'll need. All Policy modules inherit from the Perl::Critic::Policy class, which provides no-op implementations of the basic methods. Our job is to override these methods to make them do something useful.</p>
<p>Technically, &quot;use strict&quot; and &quot;use warnings&quot; are optional, but we don't want Perl::Critic to be a hypocrite, now do we?</p>

<pre>    use strict;
    use warnings;
    use Readonly;
    use Perl::Critic::Utils qw{ :severities :classification :ppi };
    use parent 'Perl::Critic::Policy';
    our $VERSION = '1.05';
</pre>
<p>Next, we'll declare a description and explanation for this Policy. The description is always just a string that basically says &quot;this is what's wrong.&quot; The explanation can be either a string with further details, or a reference to an array of integers that correspond to page numbers in <i>PBP</i>. We make them read-only because they never change. (See Perl::Critic::Policy::ValuesAndExpressions::ProhibitConstantPragma for why we don't &quot;use constant&quot;.)</p>

<pre>    Readonly::Scalar my $DESC =&gt; q{Expression form of &quot;grep&quot;};
    Readonly::Scalar my $EXPL =&gt; [ 169 ];
</pre>
<p>Most policies don't need to override the initialize_if_enabled() method provided by Perl::Critic::Policy. However, if your Policy is configurable via <i>.perlcriticrc</i>, you should implement a supported_parameters() method and need to implement initialize_if_enabled() to examine the $config values. Since this Policy isn't configurable, we'll declare that by providing an implementation of supported_parameters() that returns an empty list.</p>

<pre>    sub supported_parameters { return ()                  }
</pre>
<p>Next, we define the default_severity() method, which must return an integer indicating the severity of violating this Policy. Severity values range from 1 to 5, where 5 is the &quot;most severe.&quot; In general, level 5 is reserved for things that are frequently misused and/or cause bugs. Level 1 is for things that are highly subjective or purely cosmetic. The Perl::Critic::Utils package exports several severity constants that you can use here via the &quot;:severities&quot; tag.</p>

<pre>    sub default_severity     { return $SEVERITY_HIGH      }
</pre>
<p>Likewise, the default_themes() method returns a list of theme names. Themes are intended to be named groups of Policies. All Policies that ship with Perl::Critic have a &quot;core&quot; theme. Since use of &quot;grep&quot; without blocks often leads to bugs, we include a &quot;bugs&quot; theme. And since this Policy comes directly from <i>PBP</i>, this Policy should be a member of the &quot;pbp&quot; theme.</p>

<pre>    sub default_themes       { return qw( core bugs pbp ) }
</pre>
<p>As a Policy author, you can assign any themes you want to the Policy. If you're publishing a suite of custom Policies, we suggest that you create a unique theme that covers all the Policies in the distribution. That way, users can easily enable or disable all of your policies at once. For example, Policies in the Perl::Critic::More distribution all have a &quot;more&quot; theme.</p>
<p>Next, we indicate what elements of the code this Policy will analyze, like statements or variables or conditionals or POD. These elements are specified as PPI classes such as PPI::Statement, PPI::Token::Symbol, PPI::Structure::Conditional or PPI::Token::Pod respectively. The applies_to() method returns a list of PPI package names. (You can get that list of available package names via &quot;perldoc PPI&quot;.) As Perl::Critic traverses the document, it will call the violates() method from this module whenever it encounters one of the PPI types that are given here. In this case, we just want to test calls to &quot;grep&quot;. Since the token &quot;grep&quot; is a PPI::Token::Word, we return that package name from the applies_to() method.</p>

<pre>    sub applies_to           { return 'PPI::Token::Word'  }
</pre>
<p>If your Policy needs to analyze several different types of elements, the &quot;applies_to&quot; method may return the name of several PPI packages. If your Policy needs to examine the file as a whole, then the &quot;applies_to&quot; method should return PPI::Document. Since there is only one PPI::Document element, your Policy would only be invoked once per file.</p>
<p>Now comes the interesting part. The violates() method does all the work. It is always called with 2 arguments: a reference to the current PPI element that Perl::Critic is traversing, and a reference to the entire PPI document. [And since this is an object method, there will be an additional argument that is a reference to this object ($self), but you already knew that!] Since this Policy does not need access to the document as a whole, we ignore the last parameter by assigning to &quot;undef&quot;.</p>

<pre>    sub violates {
        my ( $self, $elem, undef ) = @_;
</pre>
<p>The violates() method then often performs some tests to make sure we have the right &quot;type&quot; of element. In our example, we know that the element will be a PPI::Token::Word because that's what we declared back in the applies_to() method. However, we didn't specify exactly which &quot;word&quot; we were looking for. Evaluating a PPI element in a string context returns the literal form of the code. (You can also use the content() method.) So we make sure that this &quot;PPI::Token::Word&quot; is, in fact, &quot;grep&quot;. If it's not, then we don't need to bother examining it.</p>

<pre>        return if $elem ne 'grep';
</pre>
<p>The &quot;PPI::Token::Word&quot; class is also used for barewords and methods called on object references. It is possible for someone to declare a bareword hash key as &quot;%hash = ( grep =&gt; 'foo')&quot;. We don't want to test those types of elements because they don't represent function calls to &quot;grep&quot;. So we use one of handy utility functions from Perl::Critic::Utils to make sure that this &quot;grep&quot; is actually in the right context. (The is_function_call() subroutine is brought in via the &quot;:classification&quot; tag.)</p>

<pre>        return if ! is_function_call($elem);
</pre>
<p>Now that we know this element is a call to the &quot;grep&quot; function, we can look at the nearby elements to see what kind of arguments are being passed to it. In the following paragraphs, we discuss how to do this manually in order to explore PPI; after that, we'll show how this Policy actually uses facilities provided by Perl::Critic::Utils to get this done.</p>
<p>Every PPI element is linked to its siblings, parent, and children (if it has any). Since those siblings could just be whitespace, we use the snext_sibling() to get the next code-sibling (the &quot;s&quot; in &quot;snext_sibling&quot; stands for &quot;significant&quot;).</p>

<pre>        my $sib = $elem-&gt;snext_sibling() or return;
</pre>
<p>In Perl, the parenthesis around argument lists are usually optional, and PPI packs the elements into a PPI::Structure::List object when parentheses are used. So if the sibling is a &quot;PPI::Structure::List&quot;, we pull out the first (significant) child of that list. This child will be the first argument to &quot;grep&quot;. If parentheses were not used, then the sibling itself is the first argument.</p>

<pre>        my $arg = $sib-&gt;isa('PPI::Structure::List') ? $sib-&gt;schild(0) : $sib;
</pre>
<p>In actuality, this sort of function argument lookup is common, so there is a &quot;first_arg&quot; in Perl::Critic::Utils subroutine available via the &quot;:ppi&quot; tag. So we use that instead.</p>

<pre>        my $arg = first_arg($elem);
</pre>
<p>Finally, we now have a reference to the first argument to &quot;grep&quot;. If that argument is a block (i.e. something in curly braces), then it will be a PPI::Structure::Block, in which case our Policy is satisfied and we just return nothing.</p>

<pre>        return if !$arg;
        return if $arg-&gt;isa('PPI::Structure::Block');
</pre>
<p>But if it is not a PPI::Structure::Block, then we know that this call to &quot;grep&quot; must be using the expression form, and that violates our Policy. So we create and return a new Perl::Critic::Violation object via the &quot;violation&quot; in Perl::Critic::Policy method, passing in the description, explanation, and a reference to the PPI element that caused the violation. And that's all there is to it!</p>

<pre>        return $self-&gt;violation( $DESC, $EXPL, $elem );
    }
    1;
</pre>
<p>One last thing -- people are going to need to understand what is wrong with the code when your Policy finds a problem. It isn't reasonable to include all the details in your violation description or explanation. So please include a DESCRIPTION section in the POD for your Policy. It should succinctly describe the behavior and motivation for your Policy and include a few examples of both good and bad code. Here's an example:</p>

<pre>    =pod
    =head1 NAME
    Perl::Critic::Policy::BuiltinFunctions::RequireBlockGrep
    =head1 DESCRIPTION
    The expression forms of C&lt;grep&gt; and C&lt;map&gt; are awkward and hard to read.
    Use the block forms instead.
        @matches = grep  /pattern/,    @list;        #not ok
        @matches = grep { /pattern/ }  @list;        #ok
        @mapped = map  transform($_),    @list;      #not ok
        @mapped = map { transform($_) }  @list;      #ok
    =cut
</pre>
<p>When your policy has a section like this, users can invoke perlcritic with a &quot;--verbose&quot; parameter of 10 or 11 or with a &quot;%d&quot; escape to see it along with the rest of the output for violations of your policy.</p> <h2>MAKING YOUR POLICY CONFIGURABLE</h2>
<p>Perl::Critic takes care of gathering configuration information for your Policy, from whatever source the user specifies. (See &quot;CONFIGURATION&quot; in Perl::Critic for the details of how a user specifies the values you're going to receive.) What your Policy ends up receiving for the value of a parameter is a string with leading and trailing whitespace removed. By default, you will need to handle conversion of that string to a useful form yourself. However, if you provide some metadata about your parameters, the parameter handling will be taken care of for you. (Additionally, tools that deal with Policies themselves can use this information to enhance their functionality. See the perlcritic &quot;--profile-proto&quot; option for an example.)</p>
<p>You can look at Perl::Critic::Policy::ControlStructures::ProhibitCascadingIfElse for a simple example of a configurable Policy and Perl::Critic::Policy::Documentation::RequirePodSections for a more complex one.</p> <h3>Do It All Yourself</h3>
<p>The initialize_if_enabled() method for a Policy receives one argument: an instance of Perl::Critic::PolicyConfig. This method is only called if the user's configuration has enabled the policy. It returns a boolean stating whether the Policy should continue to be enabled. Generally, the only reason to return $FALSE is when some external requirement is missing. For example, Perl::Critic::Policy::CodeLayout::RequireTidyCode used to disable itself if Perl::Tidy was not installed (that is until we made it no longer optional for the Perl-Critic distribution).</p>
<p>A basic, do-nothing implementation of initialize_if_enabled() would be:</p>

<pre>    use Perl::Critic::Utils qw&lt; :booleans &gt;;
    ...
    sub initialize_if_enabled {
        my ( $self, $config ) = @_;
        return $TRUE;
    }
</pre>
<p>As stated above, what you get in $config are trimmed strings. For example, if the user's <i>.perlcritic</i> contains</p>

<pre>    [Your::Policy]
    foo          = bar baz
    factor   =     5.52
    selections =   2 78 92
</pre>
<p>then $config will contain the equivalent of</p>

<pre>    my $config = {
        foo        =&gt; 'bar baz',
        factor     =&gt; '5.52',
        selections =&gt; '2 78 92',
    };
</pre>
<p>To make this available to the violates() method, the values are usually put into $self under the name of the configuration item prefixed with an underscore. E.g.</p>

<pre>    sub initialize_if_enabled {
        my ( $self, $config ) = @_;
        $self-&gt;{_foo} = $config-&gt;get{foo};
        $self-&gt;{_factor} = $config-&gt;get{factor};
        $self-&gt;{_selections} = $config-&gt;get{selections};
        return $TRUE;
    }
</pre>
<p>Often, you'll want to convert the configuration values into something more useful. In this example, &quot;selections&quot; is supposed to be a list of integers. Perl::Critic::Utils contains a number of functions that can help you with this. Assuming that violates() wants to have &quot;selections&quot; as an array, you'll want to have something like this:</p>

<pre>    use Perl::Critic::Utils qw{ :booleans :characters :data_conversion };
    sub initialize_if_enabled {
        my ( $self, $config ) = @_;
        $self-&gt;{_foo} = $config-&gt;get{foo};
        $self-&gt;{_factor} = $config-&gt;get{factor};
        my $selections = $config-&gt;get{selections} // $EMPTY_STRING;
        $self-&gt;{_selections} = [ words_from_string($selections) ];
        return $TRUE;
    }
</pre>
<p>Since &quot;selections&quot; contains numbers, it may be desirable to change the assignment to look like</p>

<pre>    $self-&gt;{_selections} = [ map { $_ + 0 } words_from_string($selections) ];
</pre>
<p>If violates() needs to quickly determine whether a particular value is in &quot;selections&quot;, you would want to use a hash instead of an array, like this:</p>

<pre>    $self-&gt;{_selections} = { hashify( words_from_string($selections) ) };
</pre>
<p>For an example of a Policy that has some simple, but non-standard configuration handling, see Perl::Critic::Policy::CodeLayout::RequireTidyCode.</p> <h3>Note On Constructors</h3>
<p>It used to be the case that Policies handled configuration by implementing a constructor. However, there was no requirement to call the base constructor; as long as the Policy ended up being a blessed hash reference, everything was fine. Unfortunately, this meant that Policies would be loaded and their prerequisites would be &quot;use&quot;d, even if the Policy wasn't enabled, slowing things down. Also, this severely restricted the core of Perl::Critic's ability to enhance things. Use of constructors is deprecated and is incompatible with supported_parameters() metadata below. Kindly use initialize_if_enabled(), instead, to do any sort of set up that you need.</p> <h3>Providing Basic Configuration Information Via supported_parameters()</h3>
<p>As minimum for a well behaved Policy, you should implement supported_parameters() in order to tell the rest of &quot;Perl::Critic&quot; what configuration values the Policy looks for, even if it is only to say that the Policy is not configurable. In the simple form, this function returns a list of the names of the parameters the Policy supports. So, for a non-configurable Policy, as in the &quot;RequireBlockGrep&quot; example above, this looked like</p>

<pre>    sub supported_parameters { return ()                  }
</pre>
<p>For the example being used in the initialize_if_enabled() section above, this would be</p>

<pre>    sub supported_parameters { return qw&lt; foo factor selections &gt;; }
</pre>
<p>Given this information, &quot;Perl::Critic&quot; can tell the user when they have specified a parameter for a Policy which isn't valid, e.g. when they've misspelled the name of the parameter, and can emit the parameter as part of a <i>.perlcriticrc</i> prototype.</p>
<p>You can provide even more information about your Policy's configuration by giving each parameter a description and a string representation of the default value for the parameter. You do this by having the values in the list returned by supported_parameters() be hash references instead of strings, with keys of &quot;name&quot;, &quot;description&quot;, and &quot;default_string&quot;. For example,</p>

<pre>    sub supported_parameters {
        return (
            {
                name           =&gt; 'allowed_values',
                description    =&gt;
                    'Individual and ranges of values to allow, and/or &quot;all_integers&quot;.',
                default_string =&gt; '0 1 2',
            },
            {
                name           =&gt; 'allowed_types',
                description    =&gt; 'Kind of literals to allow.',
                default_string =&gt; 'Float',
            },
        );
    }
</pre>
<p>Note that use of constructors is incompatible with specifying parameters in this way.</p> <h3>Using supported_parameters() to Get It Done For You</h3>
<p>The supported_parameters() discussion above showed how you could help others with your Policy, but didn't do anything to make your life as a Policy author easier; you still need to implement initialize_if_enabled() to access any configuration that the user has specified. To have the configuration automatically handled for you, you need to declare how your parameters act by specifying a value for their &quot;behavior&quot;. For example, the following declares that a parameter allows the user to choose from five specific values and that the user can select any combination of them:</p>

<pre>    sub supported_parameters {
        return (
            {
                name               =&gt; 'allowed_types',
                description        =&gt; 'Kind of literals to allow.',
                default_string     =&gt; 'Float',
                behavior           =&gt; 'enumeration',
                enumeration_values =&gt; [ qw{ Binary Exp Float Hex Octal } ],
                enumeration_allow_multiple_values =&gt; 1,
            },
        );
    }
</pre>
<p>When you specify a behavior, parsing and validation of the user-specified and default values is done for you and your violates() method can retrieve the value under the key of the parameter name prefixed with an underscore, e.g., for the above declaration, the parsed and validated value can be accessed via &quot;$self-&gt;{_allowed_types}&quot;.</p>
<p>The behaviors provide additional functionality to &quot;Perl::Critic&quot;; for more on this, see Perl::Critic::PolicyParameter and Perl::Critic::PolicyParameter::Behavior.</p>
<p>The following discusses each of the supported behaviors and the options they support. For the full details of a behavior, see the documentation for the implementing class.</p>
<p><i>&quot;string&quot;</i></p>
<p>Implemented in Perl::Critic::PolicyParameter::Behavior::String.</p>
<p>The most basic of behaviors, the value of the parameter will be stored in the Policy as a string.</p>
<p>This behavior is not configurable.</p>
<p>supported_parameters() example</p>

<pre>    sub supported_parameters {
        return (
            {
                name           =&gt; 'a_string',
                description    =&gt; 'An example string.',
                default_string =&gt; 'blah blah blah',
                behavior       =&gt; 'string',
            },
        );
    }
</pre>
<p>Access example</p>

<pre>    sub violates {
        my ($self, $element, $document) = @_;
        ...
        my $string = $self-&gt;{_a_string};
        ...
    }
</pre>
<p><i>&quot;boolean&quot;</i></p>
<p>Implemented in Perl::Critic::PolicyParameter::Behavior::Boolean.</p>
<p>The value of the parameter will be either $TRUE or $FALSE.</p>
<p>This behavior is not configurable.</p>
<p>supported_parameters() example</p>

<pre>    sub supported_parameters {
        return (
            {
                name           =&gt; 'a_boolean',
                description    =&gt; 'An example boolean.',
                default_string =&gt; '1',
                behavior       =&gt; 'boolean',
            },
        );
    }
</pre>
<p>Access example</p>

<pre>    sub violates {
        my ($self, $element, $document) = @_;
        ...
        my $is_whatever = $self-&gt;{_a_boolean};
        if ($is_whatever) {
            ...
        }
        ...
    }
</pre>
<p><i>&quot;integer&quot;</i></p>
<p>Implemented in Perl::Critic::PolicyParameter::Behavior::Integer.</p>
<p>The value is validated against &quot;m/ \A [-+]? [1-9] [\d_]* \z /xms&quot; (with a special check for &quot;0&quot;). Notice that this means that underscores are allowed in input values as with Perl numeric literals.</p>
<p>This takes two options, &quot;integer_minimum&quot; and &quot;integer_maximum&quot;, which specify endpoints of an inclusive range to restrict the value to. Either, neither, or both may be specified.</p>
<p>supported_parameters() example</p>

<pre>    sub supported_parameters {
        return (
            {
                name            =&gt; 'an_integer',
                description     =&gt; 'An example integer.',
                default_string  =&gt; '5',
                behavior        =&gt; 'integer',
                integer_minimum =&gt; 0,
                integer_maximum =&gt; 10,
            },
        );
    }
</pre>
<p>Access example</p>

<pre>    sub violates {
        my ($self, $element, $document) = @_;
        ...
        my $integer = $self-&gt;{_an_integer};
        if ($integer &gt; $TURNING_POINT) {
            ...
        }
        ...
    }
</pre>
<p><i>&quot;string list&quot;</i></p>
<p>Implemented in Perl::Critic::PolicyParameter::Behavior::StringList.</p>
<p>The values will be derived by splitting the input string on blanks. (See &quot;words_from_string&quot; in Perl::Critic::Utils.) The parameter will be stored as a reference to a hash, with the values being the keys.</p>
<p>This takes one optional option, &quot;list_always_present_values&quot;, of a reference to an array of strings that will always be included in the parameter value, e.g. if the value of this option is &quot;[ qw{ a b c } ]&quot; and the user specifies a value of 'c d e', then the value of the parameter will contain 'a', 'b', 'c', 'd', and 'e'.</p>
<p>supported_parameters() example</p>

<pre>    sub supported_parameters {
        return (
            {
                name                  =&gt; 'a_string_list',
                description           =&gt; 'An example list.',
                default_string        =&gt; 'red pink blue',
                behavior              =&gt; 'string list',
                list_always_present_values =&gt; [ qw{ green purple} ],
            },
        );
    }
</pre>
<p>Access example</p>

<pre>    sub violates {
        my ($self, $element, $document) = @_;
        ...
        my $list = $self-&gt;{_a_string_list};
        my @list = keys %{$list};
        ...
        return if not $list-&gt;{ $element-&gt;content() };
        ...
    }
</pre>
<p><i>&quot;enumeration&quot;</i></p>
<p>Implemented in Perl::Critic::PolicyParameter::Behavior::Enumeration.</p>
<p>The values will be derived by splitting the input string on blanks. (See &quot;words_from_string&quot; in Perl::Critic::Utils.) Depending upon the value of the &quot;enumeration_allow_multiple_values&quot; option, the parameter will be stored as a string or a reference to a hash, with the values being the keys.</p>
<p>This behavior takes one required option and one optional one. A value for &quot;enumeration_values&quot; of a reference to an array of valid strings is required. A true value can be specified for &quot;enumeration_allow_multiple_values&quot; to allow the user to pick more than one value, but this defaults to false.</p>
<p>supported_parameters() example</p>

<pre>    use Perl::Critic::Utils qw{ :characters };
    sub supported_parameters {
        return (
            {
                name               =&gt; 'a_single_valued_enumeration',
                description        =&gt;
                    'An example enumeration that can only have a single value.',
                default_string     =&gt; $EMPTY,
                behavior           =&gt; 'enumeration',
                enumeration_values =&gt; [ qw{ block statement pod operator } ],
                enumeration_allow_multiple_values =&gt; 0,
            },
            {
                name               =&gt; 'a_multi_valued_enumeration',
                description        =&gt;
                    'An example enumeration that can have multiple values.',
                default_string     =&gt; 'fe',
                behavior           =&gt; 'enumeration',
                enumeration_values =&gt; [ qw{ fe fi fo fum } ],
                enumeration_allow_multiple_values =&gt; 1,
            },
        );
    }
</pre>
<p>Access example</p>

<pre>    sub violates {
        my ($self, $element, $document) = @_;
        ...
        my $single_value = $self-&gt;{_a_single_valued_enumeration};
        ...
        my $multi_value = $self-&gt;{_a_multi_valued_enumeration};
        if ( $multi_value-&gt;{fum} ) {
            ...
        }
        ...
    }
</pre> <h3>Using a Custom Parser</h3>
<p>If none of the behaviors does exactly what you want it to, you can provide your own parser for a parameter. The reason for doing this as opposed to using an implementation of initialize_if_enabled() is that it allows you to use a behavior to provide its extra functionality and it provides a means for a &quot;Perl::Critic&quot; configuration program, e.g. an IDE that integrates &quot;Perl::Critic&quot;, to validate your parameter as the user modifies its value.</p>
<p>The way you declare that you have a custom parser is to include a reference to it in the parameter specification with the &quot;parser&quot; key. For example:</p>

<pre>    sub supported_parameters {
        return (
            {
                name           =&gt; 'file_name',
                description    =&gt; 'A file for to read a list of values from.',
                default_string =&gt; undef,
                behavior       =&gt; 'string',
                parser         =&gt; \&amp;_parse_file_name,
            },
        );
    }
</pre>
<p>A parser is a method on a subclass of Perl::Critic::Policy that takes two parameters: the Perl::Critic::PolicyParameter that is being specified and the value string provided by the user. The method is responsible for dealing with any default value and for saving the parsed value for later use by the violates() method.</p>
<p>An example parser (without enough error handling) for the above example declaration:</p>

<pre>    use Path::Tiny;
    use Perl::Critic::Exception::Configuration::Option::Policy::ParameterValue
        qw{ throw_policy_value };
    sub _parse_file_name {
        my ($self, $parameter, $config_string) = @_;
        my @thingies;
        if ($config_string) {
            if (not -r $config_string) {
                throw_policy_value
                    policy         =&gt; $self-&gt;get_short_name(),
                    option_name    =&gt; $parameter-&gt;get_name(),
                    option_value   =&gt; $config_string,
                    message_suffix =&gt; 'is not readable.';
            }
            @thingies = path($config_string)-&gt;slurp;
        }
        $self-&gt;{_thingies} = \@thingies;
        return;
    }
</pre>
<p>Note that, if the value for the parameter is not valid, an instance of Perl::Critic::Exception::Configuration::Option::Policy::ParameterValue is thrown. This allows &quot;Perl::Critic&quot; to include that problem along with any other problems found with the user's configuration in a single error message.</p> <h3>Using Both supported_parameters() and initialize_if_enabled()</h3>
<p>There are cases where a Policy needs additional initialization beyond configuration or where the way it acts depends upon the combination of multiple parameters. In such situations, you will need to create an implementation of initialize_if_enabled(). If you want to take advantage of the supplied parameter handling from within implementation of initialize_if_enabled(), note that the information from supported_parameters() will already have been used, with user-supplied parameter values validated and placed into the Policy by the time initialize_if_enabled() has been called. It is likely that you will not need to refer the contents of the $config parameter; just pull the information you need out of $self. In fact, any value for the parameter values will be gone.</p> <h3>Summary of permitted hash keys in supported_parameters().</h3>
<p><i>All types</i></p>
<dl> 
<dt>- &quot;name&quot; (mandatory)</dt> 
 
<dt>- &quot;description&quot; (optional)</dt> 
 
<dt>- &quot;behavior&quot; (optional)</dt> 
<dd>Currently, one of:</dd>
</dl> <dl> 
<dt>&quot;boolean&quot;</dt> 
 
<dt>&quot;enumeration&quot;</dt> 
 
<dt>&quot;integer&quot;</dt> 
 
<dt>&quot;string&quot;</dt> 
 
<dt>&quot;string list&quot;</dt> 

</dl> 
<dl> 
<dt>- &quot;default_string&quot; (optional)</dt> 
<dd>A string representation of the default value of the parameter.</dd> 
<dt>- &quot;parser&quot; (optional)</dt> 
<dd>A code ref to a custom parser for the parameter.</dd>
</dl>
<p><i>Enumerations</i></p>
<dl> 
<dt>- &quot;enumeration_values&quot; (mandatory)</dt> 
<dd>A mandatory reference to an array of strings.</dd> 
<dt>- &quot;enumeration_allow_multiple_values&quot; (optional)</dt> 
<dd>Boolean indicating whether or not the user is restricted to a single value.</dd>
</dl>
<p><i>Integers</i></p>
<dl> 
<dt>- &quot;integer_minimum&quot; (optional)</dt> 
<dd>Minimum allowed value, inclusive.</dd> 
<dt>- &quot;integer_maximum&quot; (optional)</dt> 
<dd>Maximum allowed value, inclusive.</dd>
</dl>
<p><i>String lists</i></p>
<dl> 
<dt>- &quot;list_always_present_values&quot; (optional)</dt> 
<dd>A reference to an array of values that should always be included in the value of the parameter.</dd>
</dl> <h2>ADDITIONAL FEATURES</h2> <h3>default_maximum_violations_per_document()</h3>
<p>Certain problems that a Policy detects can be endemic to a particular file; if there's one violation, there's likely to be many. A good example of this is Perl::Critic::Policy::TestingAndDebugging::RequireUseStrict; if there's one line before &quot;use strict&quot;, there's a good chance that the entire file is missing &quot;use strict&quot;. In such cases, it's not much help to the user to report every single violation. If you've got such a policy, you should override <b>default_maximum_violations_per_document()</b> method to provide a limit. The user can override this value with a value for &quot;maximum_violations_per_document&quot; in their <i>.perlcriticrc</i>.</p>
<p>See the source code for Perl::Critic::Policy::ValuesAndExpressions::ProhibitMagicNumbers and Perl::Critic::Policy::TestingAndDebugging::RequireUseWarnings for examples.</p> <h3>is_safe()</h3>
<p>Most Perl::Critic Policies are purely <i>static</i>. In other words, they never compile or execute any of the source code that they analyze. However it is possible to write <i>dynamic</i> Policies that do compile or execute code, which may result in unsafe operations (see Perl::Critic::Dynamic for an example). So the is_safe() method is used to indicate whether a Policy can be trusted to not cause mischief. By default, is_safe() returns true. But if you are writing a Policy that will compile or execute any of the source code that it analyzes, then you should override the is_safe() method to return false.</p> <h2>DISTRIBUTING YOUR POLICIES</h2> <h3>Create a Distribution</h3>
<p>You need to come up with a name for your set of policies. Sets of add-on policies are generally named &quot;Perl::Critic::<i>something</i>&quot;, e.g. Perl::Critic::More.</p>
<p>The module representing the distribution will not actually have any functionality; it's just documentation and a name for users to use when installing via CPAN/CPANPLUS. The important part is that this will include a list of the included policies, with descriptions of each.</p>
<p>A typical implementation will look like:</p>

<pre>    package Perl::Critic::Example;
    use strict;
    use warnings;
    our $VERSION = '1.000000';
    1; # Magic true value required at end of module
    __END__
    =head1 NAME
    Perl::Critic::Example - Policies for Perl::Critic that act as an example.
    =head1 AFFILIATION
    This module has no functionality, but instead contains documentation
    for this distribution and acts as a means of pulling other modules
    into a bundle.  All of the Policy modules contained herein will have
    an &quot;AFFILIATION&quot; section announcing their participation in this
    grouping.
    =head1 SYNOPSIS
    Some L&lt;Perl::Critic|Perl::Critic&gt; policies that will help you keep your
    code nice and compliant.
    =head1 DESCRIPTION
    The included policies are:
    =over
    =item L&lt;Perl::Critic::Policy::Documentation::Example|Perl::Critic::Policy::Documentation::Example&gt;
    Complains about some example documentation issues.  [Default severity: 3]
    =item L&lt;Perl::Critic::Policy::Variables::Example|Perl::Critic::Policy::Variables::Example&gt;
    All modules must have at least one variable.  [Default severity: 3]
    =back
    =head1 CONFIGURATION AND ENVIRONMENT
    All policies included are in the &quot;example&quot; theme.  See the
    L&lt;Perl::Critic|Perl::Critic&gt; documentation for how to make use of this.
</pre> <h3>Themes</h3>
<p>Users can choose which policies to enable using themes. You should implement default_themes() so that users can take advantage of this. In particular, you should use a theme named after your distribution in all your policies; this should match the value listed in the &quot;CONFIGURATION AND ENVIRONMENT&quot; POD section as shown above.</p>

<pre>    default_themes { return qw&lt; example math &gt; }
</pre>
<p>If you're looking for ideas of what themes to use, have a look at the output of &quot;perlcritic --list-themes&quot;.</p> <h3>Documentation</h3>
<p><i>AFFILIATION</i></p>
<p>Since all policies have to go somewhere under the &quot;Perl::Critic::Policy::&quot; namespace, it isn't always clear what distribution a policy came from when browsing through their documentation. For this reason, you should include an &quot;AFFILIATION&quot; section in the POD for all of your policies that state where the policy comes from. For example:</p>

<pre>    =head1 AFFILIATION
    This policy is part of L&lt;Perl::Critic::Example|Perl::Critic::Example&gt;.
</pre>
<p><i>CONFIGURATION</i></p>
<p>In order to make it clear what can be done with a policy, you should always include a &quot;CONFIGURATION&quot; section in your POD, even if it's only to say:</p>

<pre>    =head1 CONFIGURATION
    This Policy is not configurable except for the standard options.
</pre> <h2>TESTING YOUR POLICY</h2>
<p>The Perl::Critic distribution also contains a framework for testing your Policy. See Perl::Critic::TestUtils for the details.</p> <h2>HINT</h2>
<p>When you're trying to figure out what PPI is going to hand you for a chunk of code, there is a <i>tools/ppidump</i> program in the Perl::Critic distribution that will help you. For example, when developing the above RequireBlockGrep example, you might want to try</p>

<pre>    tools/ppidump '@matches = grep /pattern/, @list;'
</pre>
<p>and</p>

<pre>    tools/ppidump '@matches = grep { /pattern/ } @list;'
</pre>
<p>to see the differences between the two cases.</p>
<p>Alternatively, see the &quot;ppi_dumper&quot; documentation at &lt;http://search.cpan.org/dist/App-PPI-Dumper/script/ppi_dumper&gt; and the &quot;PPI::Tester&quot; documentation at &lt;http://search.cpan.org/dist/PPI-Tester/lib/PPI/Tester.pm&gt;.</p> <h2>VERSION</h2>
<p>This is part of Perl::Critic version 1.116.</p> <h2>SEE ALSO</h2>
<p>Chas. Owens has a blog post about developing in-house policies at &lt;http://svok.blogspot.com/2009/09/adding-house-policies-to-perlcritic.html&gt;.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>

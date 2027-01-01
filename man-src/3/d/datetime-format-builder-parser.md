---
title: "DateTime::Format::Builder::Parser(3)"
name: "datetime-format-builder-parser"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-builder-parser/"
description: "DateTime::Format::Builder::Parser – Parser creation"
---

<p>DateTime::Format::Builder::Parser – Parser creation</p> <h2>VERSION</h2>
<p>version 0.83</p> <h2>SYNOPSIS</h2>
<pre><code>    my $class  = 'DateTime::Format::Builder::Parser';
    my $parser = $class-&gt;create_single_parser(%specs);</code></pre><h2>DESCRIPTION</h2>
<p>This is a utility class for DateTime::Format::Builder that handles creation of parsers. It is to here that &quot;Builder&quot; delegates most of its responsibilities.</p> <h2>METHODS</h2>
<p>There are two sorts of methods in this class. Those used by parser implementations and those used by &quot;Builder&quot;. It is generally unlikely the user will want to use any of them.</p>
<p>They are presented, grouped according to use.</p> <h3>Parameter Handling (implementations)</h3>
<p>These methods allow implementations to have validation of their arguments in a standard manner and due to &quot;Parser&quot;'s implementation, these methods also allow &quot;Parser&quot; to determine which implementation to use.</p>
<p><i>Common parameters</i></p>
<p>These parameters appear for all parser implementations. These are primarily documented in DateTime::Format::Builder.</p>
<ul> <li>on_match</li> <li>on_fail</li> <li>postprocess</li> <li>preprocess</li> <li>label</li> <li>length <p><b>length</b> may be a number or an arrayref of numbers indicating the length of the input. This lets us optimize in the case of static length input. If supplying an arrayref of numbers, please keep the number of numbers to a minimum.</p> </li>
</ul>
<p><i>params</i></p>

<pre>    my $params = $self-&gt;params;
    validate( @_, $params );
</pre>
<p>Returns declared parameters and &quot;common&quot; parameters in a hashref suitable for handing to Params::Validate's &quot;validate&quot; function.</p>
<p><i>params_all</i></p>

<pre>    my $all_params = $self-&gt;params_all;
</pre>
<p>Returns a hash of all the valid options. Not recommended for general use.</p>
<p><i>valid_params</i></p>

<pre>    __PACKAGE__-&gt;valid_params(%params);
</pre>
<p>Arguments are as per Params::Validate's &quot;validate&quot; function. This method is used to declare what your valid arguments are in a parser specification.</p>
<p><i>whose_params</i></p>

<pre>    my $class = whose_params( $key );
</pre>
<p>Internal function which merely returns to which class a parameter is unique. If not unique, returns &quot;undef&quot;.</p> <h3>Organizing and Creating Parsers</h3>
<p><i>create_single_parser</i></p>
<p>This takes a single specification and returns a coderef that is a parser that suits that specification. This is the end of the line for all the parser creation methods. It delegates no further.</p>
<p>If a coderef is specified, then that coderef is immediately returned (it is assumed to be appropriate).</p>
<p>The single specification (if not a coderef) can be either a hashref or a hash. The keys and values must be as per the specification.</p>
<p>It is here that any arrays of callbacks are unified. It is also here that any parser implementations are used. With the spec that's given, the keys are looked at and whichever module is the first to have a unique key in the spec is the one to whom the spec is given.</p>
<p><b>Note</b>: please declare a &quot;valid_params&quot; argument with an uppercase letter. For example, if you're writing &quot;DateTime::Format::Builder::Parser::Fnord&quot;, declare a parameter called &quot;Fnord&quot;. Similarly, &quot;DTFBP::Strptime&quot; should have &quot;Strptime&quot; and &quot;DTFBP::Regex&quot; should have &quot;Regex&quot;. These latter two don't for backwards compatibility reasons.</p>
<p>The returned parser will return either a &quot;DateTime&quot; object or &quot;undef&quot;.</p>
<p><i>merge_callbacks</i></p>
<p>Produce either undef or a single coderef from either undef, an empty array, a single coderef or an array of coderefs</p> <h3>create_multiple_parsers</h3>
<p>Given the options block (as made from &quot;create_parser&quot;) and a list of single parser specifications, this returns a coderef that returns either the resultant &quot;DateTime&quot; object or &quot;undef&quot;.</p>
<p>It first sorts the specifications using &quot;sort_parsers&quot; and then creates the function based on what that returned.</p> <h3>sort_parsers</h3>
<p>This takes the list of specifications and sorts them while turning the specifications into parsers. It returns two values: the first is a hashref containing all the length based parsers. The second is an array containing all the other parsers.</p>
<p>If any of the specs are not code or hash references, then it will call &quot;croak&quot;.</p>
<p>Code references are put directly into the 'other' array. Any hash references without <i>length</i> keys are run through &quot;create_single_parser&quot; and the resultant parser is placed in the 'other' array.</p>
<p>Hash references <b>with</b> <i>length</i> keys are run through &quot;create_single_parser&quot;, but the resultant parser is used as the value in the length hashref with the length being the key. If two or more parsers have the same <i>length</i> specified then an error is thrown.</p> <h3>create_parser</h3>
<p>&quot;create_class&quot; is mostly a wrapper around &quot;create_parser&quot; that does loops and stuff and calls &quot;create_parser&quot; to create the actual parsers.</p>
<p>&quot;create_parser&quot; takes the parser specifications (be they single specifications or multiple specifications) and returns an anonymous coderef that is suitable for use as a method. The coderef will call &quot;croak&quot; in the event of being unable to parse the single string it expects as input.</p>
<p>The simplest input is that of a single specification, presented just as a plain hash, not a hashref. This is passed directly to &quot;create_single_parser&quot; with the return value from that being wrapped in a function that lets it &quot;croak&quot; on failure, with that wrapper being returned.</p>
<p>If the first argument to &quot;create_parser&quot; is an arrayref, then that is taken to be an options block (as per the multiple parser specification documented earlier).</p>
<p>Any further arguments should be either hashrefs or coderefs. If the first argument after the optional arrayref is not a hashref or coderef then that argument and all remaining arguments are passed off to &quot;create_single_parser&quot; directly. If the first argument is a hashref or coderef, then it and the remaining arguments are passed to &quot;create_multiple_parsers&quot;.</p>
<p>The resultant coderef from calling either of the creation methods is then wrapped in a function that calls &quot;croak&quot; in event of failure or the &quot;DateTime&quot; object in event of success.</p> <h2>FINDING IMPLEMENTATIONS</h2>
<p>&quot;Parser&quot; automatically loads any parser classes in @INC.</p>
<p>To be loaded automatically, you must be a &quot;DateTime::Format::Builder::Parser::XXX&quot; module.</p>
<p>To be invisible, and not loaded, start your class with a lower class letter. These are ignored.</p> <h2>WRITING A PARSER IMPLEMENTATION</h2> <h3>Naming your parser</h3>
<p>Create a module and name it in the form &quot;DateTime::Format::Builder::Parser::XXX&quot; where <i>XXX</i> is whatever you like, so long as it doesn't start with a lower case letter.</p>
<p>Alternatively, call it something completely different if you don't mind the users explicitly loading your module.</p>
<p>I'd recommend keeping within the &quot;DateTime::Format::Builder&quot; namespace though --- at the time of writing I've not given thought to what non-auto loaded ones should be called. Any ideas, please email me.</p> <h3>Declaring specification arguments</h3>
<p>Call &quot;&lt;DateTime::Format::Builder::Parser-&quot;valid_params&gt;&gt; with &quot;Params::Validate&quot; style arguments. For example:</p>

<pre>    DateTime::Format::Builder::Parser-&gt;valid_params(
        params =&gt; { type =&gt; ARRAYREF },
        Regex  =&gt; {
            type      =&gt; SCALARREF,
            callbacks =&gt; {
                'is a regex' =&gt; sub { ref(shift) eq 'Regexp' }
            }
        }
    );
</pre>
<p>Start one of the key names with a capital letter. Ideally that key should match the <i>XXX</i> from earlier. This will be used to help identify which module a parser specification should be given to.</p>
<p>The key names <i>on_match</i>, <i>on_fail</i>, <i>postprocess</i>, <i>preprocess</i>, <i>label</i> and <i>length</i> are predefined. You are recommended to make use of them. You may ignore <i>length</i> as &quot;sort_parsers&quot; takes care of that.</p> <h3>Define create_parser</h3>
<p>A class method of the name &quot;create_parser&quot; that does the following:</p>
<p>Its arguments are as for a normal method (i.e. class as first argument). The other arguments are the result from a call to &quot;Params::Validate&quot; according to your specification (the &quot;valid_params&quot; earlier), i.e. a hash of argument name and value.</p>
<p>The return value should be a coderef that takes a date string as its first argument and returns either a &quot;DateTime&quot; object or &quot;undef&quot;.</p> <h3>Callbacks</h3>
<p>It is preferred that you support some callbacks to your parsers. In particular, &quot;preprocess&quot;, &quot;on_match&quot;, &quot;on_fail&quot; and &quot;postprocess&quot;. See the main Builder docs for the appropriate placing of calls to the callbacks.</p> <h2>SEE ALSO</h2>
<p>&quot;datetime@perl.org&quot; mailing list.</p>
<p>http://datetime.perl.org/</p>
<p>perl, DateTime, DateTime::Format::Builder.</p>
<p>Params::Validate.</p>
<p>DateTime::Format::Builder::Parser::generic, DateTime::Format::Builder::Parser::Dispatch, DateTime::Format::Builder::Parser::Quick, DateTime::Format::Builder::Parser::Regex, DateTime::Format::Builder::Parser::Strptime.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/DateTime-Format-Builder/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for DateTime-Format-Builder can be found at &lt;https://github.com/houseabsolute/DateTime-Format-Builder&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Iain Truskett &lt;spoon@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>

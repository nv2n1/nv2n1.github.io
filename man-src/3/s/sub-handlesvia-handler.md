---
title: "Sub::HandlesVia::Handler(3)"
name: "sub-handlesvia-handler"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-handlesvia-handler/"
description: "Sub::HandlesVia::Handler – template for a method that can be delegated to"
---

<p>Sub::HandlesVia::Handler – template for a method that can be delegated to</p> <h2>DESCRIPTION</h2>
<p><b>This module is part of Sub::HandlesVia's internal API.</b> It is mostly of interest to people extending Sub::HandlesVia.</p>
<p>This module works in conjunction with Sub::HandlesVia::CodeGenerator and subclasses of Sub::HandlesVia::Toolkit to build a string of Perl code which can be compiled into a method to install into your class.</p> <h2>CONSTRUCTORS</h2> <h3>new( %attributes )</h3>
<p>Standard Moose-like constructor.</p> <h3>&quot;lookup( $method, $trait )&quot;</h3>
<p>Looks up a method from existing handler libraries.</p>

<pre>  my $h = Sub::HandlesVia::Handler-&gt;lookup( 'get', 'Array' );
</pre>
<p>Curried version:</p>

<pre>  my $h = Sub::HandlesVia::Handler-&gt;lookup( [ 'get', 0 ], 'Array' );
</pre>
<p>The $trait may be an arrayref of possible traits.</p> <h2>EXPORTS</h2>
<p>Nothing is exported by default.</p> <h3>&quot;handler %attributes&quot;</h3>
<p>Shortcut for the &quot;new&quot; constructor.</p>

<pre>  use Sub::HandlesVia::Handler 'handler';
  
  my $h = handler( %attr );
  # is the same as
  my $h = Sub::HandlesVia::Handler-&gt;new( %attr );
</pre> <h2>ATTRIBUTES</h2> <h3>&quot;name&quot; <b>Str</b></h3>
<p>The name of the function being delegated to.</p> <h3>&quot;is_mutator&quot; <b>Bool</b></h3>
<p>Indicates whether this handler might mutate an attribute value. The default is to try to detect it based on analysis of the templates.</p> <h3>&quot;template&quot; <b>Str</b></h3>
<p>Specially formatted string (see section below) containing the Perl code to implement the method.</p> <h3>&quot;lvalue_template&quot; <b>Maybe[Str]</b></h3>
<p>If defined, a shortcut for implementing it when the attribute slot value can be used as an lvalue.</p> <h3>&quot;args&quot; <b>Maybe[PositiveOrZeroInt]</b></h3>
<p>The number of arguments which the method being generated expects (does not include the attibute value itself).</p> <h3>&quot;min_args&quot; and &quot;max_args&quot; <b>Maybe[PositiveOrZeroInt]</b></h3>
<p>For methods which take a variable number of arguments. If omitted, default to &quot;args&quot;.</p> <h3>&quot;signature&quot; <b>Maybe[ArrayRef[TypeTiny]]</b></h3>
<p>A signature for said arguments.</p> <h3>&quot;usage&quot; <b>Str</b></h3>
<p>A signature to show in documentation, like '$index, $value'. If not provided, will be generated magically from &quot;args&quot;, &quot;min_args&quot;, and &quot;max_args&quot;.</p> <h3>&quot;curried&quot; <b>Maybe[ArrayRef[Item]]</b></h3>
<p>An arrayref of curried arguments.</p> <h3>&quot;is_chainable&quot; <b>Bool</b></h3>
<p>Whether to force the generated method to be chainable.</p> <h3>&quot;no_validation_needed&quot; <b>Bool</b></h3>
<p>Whether to do less validation of input data.</p> <h3>&quot;default_for_reset&quot; <b>Maybe[Str]</b></h3>
<p>If this handler has to &quot;reset&quot; an attribute value to its default, and the attribute doesn't have a default, this string of Perl code is evaluated to provide a default. An example might be &quot;[]&quot;.</p> <h3>&quot;prefer_shift_self&quot; <b>Bool</b></h3>
<p>Indicates this handler would prefer the code generator to shift $self off @_.</p> <h3>&quot;documentation&quot; <b>Maybe[Str]</b></h3>
<p>String of pod to describe the handler.</p> <h3>&quot;_examples&quot; <b>Maybe[CodeRef]</b></h3>
<p>This coderef, if called with parameters $class, $attr, and $method, will generate a code example to insert into the pod.</p> <h3>&quot;additional_validation&quot; <b>Maybe[CodeRef]</b></h3>
<p>Coderef providing a slightly annoying API. To be described later.</p> <h3>&quot;allow_getter_shortcuts&quot; <b>Bool</b></h3>
<p>Defaults to true. Rarely useful to override.</p> <h2>METHODS</h2> <h3>has_min_args() and has_max_args()</h3>
<p>Indicate whether this handler has a defined min or max args.</p> <h3>install_method( %args )</h3>
<p>The required arguments are &quot;method_name&quot; and &quot;code_generator&quot;. Installs the delegated method into the target class (taken from the code generator).</p> <h3>code_as_string( %args )</h3>
<p>Same required arguments as &quot;install_method&quot;, but returns the Perl code for the method as a string.</p> <h3>curry( @args )</h3>
<p>Pseudo-constructor.</p>
<p>Creates a new Sub::HandlesVia::Handler object like this one, but with the given arguments curried.</p> <h3>&quot;loose&quot;</h3>
<p>Pseudo-constructor.</p>
<p>Creates a new Sub::HandlesVia::Handler object like this one, but with looser argument validation.</p> <h3>&quot;chainable&quot;</h3>
<p>Pseudo-constructor.</p>
<p>Creates a new Sub::HandlesVia::Handler object like this one, but chainable.</p> <h2>TEMPLATE FORMAT</h2>
<p>The template is a string of Perl code, except if the following special things are found in it, they are substituted.</p>
<dl> 
<dt>$SELF</dt> 
<dd>The invocant.</dd> 
<dt>$SLOT</dt> 
<dd>Direct hashref access for the attribute.</dd> 
<dt>$GET</dt> 
<dd>The current value of the attribute.</dd> 
<dt>@ARG</dt> 
<dd>Any additional arguments passed to the delegated method. <p>$ARG[$n] will also work.</p> </dd> 
<dt>&quot;#ARG&quot;</dt> 
<dd>The number of additional arguments passed to the delegated method.</dd> 
<dt>$ARG</dt> 
<dd>The first element in @ARG.</dd> 
<dt>$DEFAULT</dt> 
<dd>The attribute's default value, if known.</dd> 
<dt>&quot;« EXPR »&quot;</dt> 
<dd>An expression in double angled quotes sets the attribute's value to the expression.</dd>
</dl>
<p>For example, a handler to halve the value of a numeric attribute might be:</p>

<pre>  'Sub::HandlesVia::Handler'-&gt;new(
    name =&gt; 'MyNumber:halve',
    args =&gt; 0,
    template =&gt; '« $GET / 2 »',
    lvalue_template =&gt; '$GET /= 2',
  );
</pre> <h2>SUBCLASSES</h2>
<p>Sub::HandlesVia::Handler::Traditional and Sub::HandlesVia::Handler::CodeRef are provided. See source code for this module for more info.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-sub-handlesvia/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Sub::HandlesVia.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2020, 2022 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>

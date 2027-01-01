---
title: "Error::TypeTiny(3)"
name: "error-typetiny"
section: "3"
letter: "e"
url: "/docs/linux/man/3-error-typetiny/"
description: "Error::TypeTiny – exceptions for Type::Tiny and friends"
---

<p>Error::TypeTiny – exceptions for Type::Tiny and friends</p> <h2>SYNOPSIS</h2>
<pre><code>   use feature 'try';
   use Data::Dumper;
   use Types::Standard qw( Str );
   
   try {
      Str-&gt;assert_valid( undef );
   }
   catch ( $exception ) {
      warn "Encountered Error: $exception";
      warn Dumper( $exception-&gt;explain )
         if $exception-&gt;isa( "Error::TypeTiny::Assertion" );
   }</code></pre><h2>STATUS</h2>
<p>This module is covered by the Type-Tiny stability policy.</p> <h2>DESCRIPTION</h2>
<p>When Type::Tiny and its related modules encounter an error, they throw an exception object. These exception objects inherit from Error::TypeTiny.</p> <h3>Constructors</h3>
<dl> 
<dt>new(%attributes)</dt> 
<dd>Moose-style constructor function.</dd> 
<dt>throw(%attributes)</dt> 
<dd>Constructs an exception and passes it to &quot;die&quot;. <p>Automatically populates &quot;context&quot; and &quot;stack_trace&quot; if appropriate.</p> </dd> 
<dt>&quot;throw_cb($callback, %attributes)&quot;</dt> 
<dd>Constructs an exception and passes it to $callback which should be a coderef; if undef, uses &quot;die&quot;. <p>Automatically populates &quot;context&quot; and &quot;stack_trace&quot; if appropriate.</p> </dd>
</dl> <h3>Attributes</h3>
<dl> 
<dt>&quot;message&quot;</dt> 
<dd>The error message.</dd> 
<dt>&quot;context&quot;</dt> 
<dd>Hashref containing the package, file and line that generated the error.</dd> 
<dt>&quot;stack_trace&quot;</dt> 
<dd>A more complete stack trace. This feature requires Devel::StackTrace; use the $StackTrace package variable to switch it on.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>&quot;to_string&quot;</dt> 
<dd>Returns the message, followed by the context if it is set.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt>&quot;Error::TypeTiny::croak($format, @args)&quot;</dt> 
<dd>Functional-style shortcut to &quot;throw&quot; method. Takes an &quot;sprintf&quot;-style format string and optional arguments to construct the &quot;message&quot;.</dd>
</dl> <h3>Overloading</h3>
<dl> 
<dt>•</dt> 
<dd>Stringification is overloaded to call &quot;to_string&quot;.</dd>
</dl> <h3>Package Variables</h3>
<dl> 
<dt>%Carp::CarpInternal</dt> 
<dd>Error::TypeTiny honours this package variable from Carp. ( %Error::TypeTiny::CarpInternal is an alias for it.)</dd> 
<dt>$Error::TypeTiny::StackTrace</dt> 
<dd>Boolean to toggle stack trace generation.</dd> 
<dt>$Error::TypeTiny::LastError</dt> 
<dd>A reference to the last exception object thrown.</dd>
</dl> <h2>CAVEATS</h2>
<p>Although Error::TypeTiny objects are thrown for errors produced by Type::Tiny, that doesn't mean every time you use Type::Tiny you'll get Error::TypeTinys whenever you want.</p>
<p>For example, if you use a Type::Tiny type constraint in a Moose attribute, Moose will not call the constraint's &quot;assert_valid&quot; method (which throws an exception). Instead it will call &quot;check&quot; and &quot;get_message&quot; (which do not), and will &quot;confess&quot; an error message of its own. (The $LastError package variable may save your bacon.)</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Error::TypeTiny::Assertion, Error::TypeTiny::WrongNumberOfParameters.</p>
<p>Try::Tiny, Try::Tiny::ByClass.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>

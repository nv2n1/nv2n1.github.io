---
title: "Eval::TypeTiny::CodeAccumulator(3)"
name: "eval-typetiny-codeaccumulator"
section: "3"
letter: "e"
url: "/docs/linux/man/3-eval-typetiny-codeaccumulator/"
description: "Eval::TypeTiny::CodeAccumulator – alternative API for Eval::TypeTiny"
---

<p>Eval::TypeTiny::CodeAccumulator – alternative API for Eval::TypeTiny</p> <h2>SYNOPSIS</h2>
<pre><code>  my $make_adder = 'Eval::TypeTiny::CodeAccumulator'-&gt;new(
    description =&gt; 'adder',
  );
  
  my $n = 40;
  my $varname = $make_adder-&gt;add_variable( '$addend' =&gt; \$n );
  
  $make_adder-&gt;add_line( 'sub {' );
  $make_adder-&gt;increase_indent;
  $make_adder-&gt;add_line( 'my $other_addend = shift;' );
  $make_adder-&gt;add_gap;
  $make_adder-&gt;add_line( 'return ' . $varname . ' + $other_addend;' );
  $make_adder-&gt;decrease_indent;
  $make_adder-&gt;add_line( '}' );
  
  my $adder = $make_adder-&gt;compile;
  
  say $adder-&gt;( 2 );  ## ==&gt; 42</code></pre><h2>STATUS</h2>
<p>This module is covered by the Type-Tiny stability policy.</p> <h2>DESCRIPTION</h2> <h3>Constructor</h3>
<dl> 
<dt>new( %attrs )</dt> 
<dd>The only currently supported attribute is &quot;description&quot;.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>env()</dt> 
<dd>Returns the current compilation environment, a hashref of variables to close over.</dd> 
<dt>code()</dt> 
<dd>Returns the source code so far.</dd> 
<dt>description()</dt> 
<dd>Returns the same description given to the constructor, if any.</dd> 
<dt>add_line( @lines_of_code )</dt> 
<dd>Adds the next line of code.</dd> 
<dt>&quot;addf( $fmt, @args )&quot;</dt> 
<dd>Shortcut for &quot;add_line( sprintf $fmt, @args )&quot;.</dd> 
<dt>add_gap()</dt> 
<dd>Adds a blank line of code.</dd> 
<dt>increase_indent()</dt> 
<dd>Increases the indentation level for subsequent lines of code.</dd> 
<dt>decrease_indent()</dt> 
<dd>Decreases the indentation level for subsequent lines of code.</dd> 
<dt>&quot;add_variable( $varname, $reference_to_value )&quot;</dt> 
<dd>Adds a variable to the compilation environment so that the coderef being generated can close over it. <p>If a variable already exists in the environment with that name, will instead add a variable with a different name and return that name. You should always continue to refer to the variable with that returned name, just in case.</p> </dd> 
<dt>add_placeholder( $placeholder_name )</dt> 
<dd>Adds a line of code which is just a comment, but remembers its line number.</dd> 
<dt>&quot;fill_placeholder( $placeholder_name, @lines_of_code )&quot;</dt> 
<dd>Goes back to a previously inserted placeholder and replaces it with code. <p>As an alternative, &quot;add_placeholder&quot; returns a coderef, which you can call like $callback-&gt;( @lines_of_code ).</p> </dd> 
<dt>compile( %opts )</dt> 
<dd>Compiles the code and returns it as a coderef. <p>Options are passed on to &quot;eval_closure&quot; from Eval::TypeTiny, but cannot include &quot;code&quot; or &quot;environment&quot;. &quot;alias =&gt; 1&quot; is probably the option most likely to be useful, but in general you won't need to provide any options.</p> </dd> 
<dt>finalize()</dt> 
<dd>This method is called by &quot;compile&quot; just before compiling the code. All it does is remove unfilled placeholder comments. It is not intended for end users to call, but is documented as it may be a useful hook if you are subclassing this class.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Eval::TypeTiny.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2022-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>

---
title: "HTML::Mason::Lexer(3)"
name: "html-mason-lexer"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-mason-lexer/"
description: "HTML::Mason::Lexer – Generates events based on component source lexing"
---

<p>HTML::Mason::Lexer – Generates events based on component source lexing</p> <h2>SYNOPSIS</h2>
<pre><code>  my $lexer = HTML::Mason::Lexer-&gt;new;
  $lexer-&gt;lex( comp_source =&gt; $source, name =&gt; $comp_name, compiler =&gt; $compiler );</code></pre><h2>DESCRIPTION</h2>
<p>The Lexer works in tandem with the Compiler to turn Mason component source into something else, generally Perl code.</p>
<p>As the lexer finds component elements, like a tag or block, it calls the appropriate event methods in the compiler object it was given.</p>
<p>It has only a few public methods.</p>
<p>You can replace this lexer with one of your own simply by telling the Compiler to use a different lexer class. Your lexer class simply needs to call the appropriate methods in the Component Class's API as it scans the source.</p> <h2>METHODS</h2>
<p>The lexer has very few public methods.</p>
<dl> 
<dt>new</dt> 
<dd>This method creates a new Lexer object. This methods takes no parameters.</dd> 
<dt>lex ( comp_source =&gt; ..., name =&gt; ..., compiler =&gt; ... )</dt> 
<dd>This method tells the lexer to start scanning the given component source. All of these parameters are required. The &quot;name&quot; parameter will be used in any error messages generated during lexing. The &quot;compiler&quot; object must be an object that implements the Mason Component API.</dd> 
<dt>line_number</dt> 
<dd>The current line number that the lexer has reached.</dd> 
<dt>name</dt> 
<dd>The name of the component currently being lexed.</dd> 
<dt>throw_syntax_error ($error)</dt> 
<dd>This throws an &quot;HTML::Mason::Exception::Syntax&quot; error with the given error message as well as additional information about the component source. <p>This method is used by both the Lexer and the Compiler.</p> </dd>
</dl> <h2>SUBCLASSING</h2>
<p>Any subclass of the lexer should declare itself to be a subclass of &quot;HTML::Mason::Lexer&quot;, even if it plans to override all of its public methods.</p>
<p>If you want your subclass to work with the existing Compiler classes in Mason, you must implement the methods listed above. If you plan to use a custom Compiler class that you're writing, you can do whatever you want.</p>
<p>We recommend that any parameters you add to Lexer be read-only, because the compiler object_id is only computed once on creation and would not reflect any changes to Lexer parameters.</p>

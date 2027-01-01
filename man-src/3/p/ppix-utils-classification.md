---
title: "PPIx::Utils::Classification(3)"
name: "ppix-utils-classification"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-utils-classification/"
description: "PPIx::Utils::Classification – Utility functions for classification of PPI elements"
---

<p>PPIx::Utils::Classification – Utility functions for classification of PPI elements</p> <h2>SYNOPSIS</h2>
<pre><code>    use PPIx::Utils::Classification ':all';</code></pre><h2>DESCRIPTION</h2>
<p>This package is a component of PPIx::Utils that contains functions for classification of PPI elements.</p> <h2>FUNCTIONS</h2>
<p>All functions can be imported by name, or with the tag &quot;:all&quot;.</p> <h3>is_assignment_operator</h3>
<pre>    my $bool = is_assignment_operator($element);
</pre>
<p>Given a PPI::Token::Operator or a string, returns true if that token represents one of the assignment operators (e.g. &quot;= &amp;&amp;= ||= //= += -=&quot; etc.).</p> <h3>is_perl_global</h3>
<pre>    my $bool = is_perl_global($element);
</pre>
<p>Given a PPI::Token::Symbol or a string, returns true if that token represents one of the global variables provided by the English module, or one of the builtin global variables like %SIG, %ENV, or @ARGV. The sigil on the symbol is ignored, so things like $ARGV or $ENV will still return true.</p> <h3>is_perl_builtin</h3>
<pre>    my $bool = is_perl_builtin($element);
</pre>
<p>Given a PPI::Token::Word, PPI::Statement::Sub, or string, returns true if that token represents a call to any of the builtin functions defined in Perl 5.8.8.</p> <h3>is_perl_bareword</h3>
<pre>    my $bool = is_perl_bareword($element);
</pre>
<p>Given a PPI::Token::Word, PPI::Statement::Sub, or string, returns true if that token represents a bareword (e.g. &quot;if&quot;, &quot;else&quot;, &quot;sub&quot;, &quot;package&quot;) defined in Perl 5.8.8.</p> <h3>is_perl_filehandle</h3>
<pre>    my $bool = is_perl_filehandle($element);
</pre>
<p>Given a PPI::Token::Word, or string, returns true if that token represents one of the global filehandles (e.g. &quot;STDIN&quot;, &quot;STDERR&quot;, &quot;STDOUT&quot;, &quot;ARGV&quot;) that are defined in Perl 5.8.8. Note that this function will return false if given a filehandle that is represented as a typeglob (e.g. *STDIN)</p> <h3>is_perl_builtin_with_list_context</h3>
<pre>    my $bool = is_perl_builtin_with_list_context($element);
</pre>
<p>Given a PPI::Token::Word, PPI::Statement::Sub, or string, returns true if that token represents a call to any of the builtin functions defined in Perl 5.8.8 that provide a list context to the following tokens.</p> <h3>is_perl_builtin_with_multiple_arguments</h3>
<pre>    my $bool = is_perl_builtin_with_multiple_arguments($element);
</pre>
<p>Given a PPI::Token::Word, PPI::Statement::Sub, or string, returns true if that token represents a call to any of the builtin functions defined in Perl 5.8.8 that <b>can</b> take multiple arguments.</p> <h3>is_perl_builtin_with_no_arguments</h3>
<pre>    my $bool = is_perl_builtin_with_no_arguments($element);
</pre>
<p>Given a PPI::Token::Word, PPI::Statement::Sub, or string, returns true if that token represents a call to any of the builtin functions defined in Perl 5.8.8 that <b>cannot</b> take any arguments.</p> <h3>is_perl_builtin_with_one_argument</h3>
<pre>    my $bool = is_perl_builtin_with_one_argument($element);
</pre>
<p>Given a PPI::Token::Word, PPI::Statement::Sub, or string, returns true if that token represents a call to any of the builtin functions defined in Perl 5.8.8 that takes <b>one and only one</b> argument.</p> <h3>is_perl_builtin_with_optional_argument</h3>
<pre>    my $bool = is_perl_builtin_with_optional_argument($element);
</pre>
<p>Given a PPI::Token::Word, PPI::Statement::Sub, or string, returns true if that token represents a call to any of the builtin functions defined in Perl 5.8.8 that takes <b>no more than one</b> argument.</p>
<p>The sets of values for which &quot;is_perl_builtin_with_multiple_arguments&quot;, &quot;is_perl_builtin_with_no_arguments&quot;, &quot;is_perl_builtin_with_one_argument&quot;, and &quot;is_perl_builtin_with_optional_argument&quot; return true are disjoint and their union is precisely the set of values that &quot;is_perl_builtin&quot; will return true for.</p> <h3>is_perl_builtin_with_zero_and_or_one_arguments</h3>
<pre>    my $bool = is_perl_builtin_with_zero_and_or_one_arguments($element);
</pre>
<p>Given a PPI::Token::Word, PPI::Statement::Sub, or string, returns true if that token represents a call to any of the builtin functions defined in Perl 5.8.8 that takes no and/or one argument.</p>
<p>Returns true if any of &quot;is_perl_builtin_with_no_arguments&quot;, &quot;is_perl_builtin_with_one_argument&quot;, and &quot;is_perl_builtin_with_optional_argument&quot; returns true.</p> <h3>is_qualified_name</h3>
<pre>    my $bool = is_qualified_name($name);
</pre>
<p>Given a string, PPI::Token::Word, or PPI::Token::Symbol, answers whether it has a module component, i.e. contains &quot;::&quot;.</p> <h3>is_hash_key</h3>
<pre>    my $bool = is_hash_key($element);
</pre>
<p>Given a PPI::Element, returns true if the element is a literal hash key. PPI doesn't distinguish between regular barewords (like keywords or subroutine calls) and barewords in hash subscripts (which are considered literal). So this subroutine is useful if your Policy is searching for PPI::Token::Word elements and you want to filter out the hash subscript variety. In both of the following examples, &quot;foo&quot; is considered a hash key:</p>

<pre>    $hash1{foo} = 1;
    %hash2 = (foo =&gt; 1);
</pre>
<p>But if the bareword is followed by an argument list, then perl treats it as a function call. So in these examples, &quot;foo&quot; is <b>not</b> considered a hash key:</p>

<pre>    $hash1{ foo() } = 1;
    &amp;hash2 = (foo() =&gt; 1);
</pre> <h3>is_included_module_name</h3>
<pre>    my $bool = is_included_module_name($element);
</pre>
<p>Given a PPI::Token::Word, returns true if the element is the name of a module that is being included via &quot;use&quot;, &quot;require&quot;, or &quot;no&quot;.</p> <h3>is_integer</h3>
<pre>    my $bool = is_integer($value);
</pre>
<p>Answers whether the parameter, as a string, looks like an integral value.</p> <h3>is_class_name</h3>
<pre>    my $bool = is_class_name($element);
</pre>
<p>Given a PPI::Token::Word, returns true if the element that immediately follows this element is the dereference operator &quot;-&gt;&quot;. When a bareword has a &quot;-&gt;&quot; on the <b>right</b> side, it usually means that it is the name of the class (from which a method is being called).</p> <h3>is_label_pointer</h3>
<pre>    my $bool = is_label_pointer($element);
</pre>
<p>Given a PPI::Token::Word, returns true if the element is the label in a &quot;next&quot;, &quot;last&quot;, &quot;redo&quot;, or &quot;goto&quot; statement. Note this is not the same thing as the label declaration.</p> <h3>is_method_call</h3>
<pre>    my $bool = is_method_call($element);
</pre>
<p>Given a PPI::Token::Word, returns true if the element that immediately precedes this element is the dereference operator &quot;-&gt;&quot;. When a bareword has a &quot;-&gt;&quot; on the <b>left</b> side, it usually means that it is the name of a method (that is being called from a class).</p> <h3>is_package_declaration</h3>
<pre>    my $bool = is_package_declaration($element);
</pre>
<p>Given a PPI::Token::Word, returns true if the element is the name of a package that is being declared.</p> <h3>is_subroutine_name</h3>
<pre>    my $bool = is_subroutine_name($element);
</pre>
<p>Given a PPI::Token::Word, returns true if the element is the name of a subroutine declaration. This is useful for distinguishing barewords and from function calls from subroutine declarations.</p> <h3>is_function_call</h3>
<pre>    my $bool = is_function_call($element);
</pre>
<p>Given a PPI::Token::Word returns true if the element appears to be call to a static function. Specifically, this function returns true if &quot;is_hash_key&quot;, &quot;is_method_call&quot;, &quot;is_subroutine_name&quot;, &quot;is_included_module_name&quot;, &quot;is_package_declaration&quot;, &quot;is_perl_bareword&quot;, &quot;is_perl_filehandle&quot;, &quot;is_label_pointer&quot; and &quot;is_subroutine_name&quot; all return false for the given element.</p> <h3>is_in_void_context</h3>
<pre>    my $bool = is_in_void_context($token);
</pre>
<p>Given a PPI::Token, answer whether it appears to be in a void context.</p> <h3>is_unchecked_call</h3>
<pre>    my $bool = is_unchecked_call($element);
</pre>
<p>Given a PPI::Element, test to see if it contains a function call whose return value is not checked.</p> <h3>is_ppi_expression_or_generic_statement</h3>
<pre>    my $bool = is_ppi_expression_or_generic_statement($element);
</pre>
<p>Answers whether the parameter is an expression or an undifferentiated statement. I.e. the parameter either is a PPI::Statement::Expression or the class of the parameter is PPI::Statement and not one of its subclasses other than &quot;Expression&quot;.</p> <h3>is_ppi_generic_statement</h3>
<pre>    my $bool = is_ppi_generic_statement($element);
</pre>
<p>Answers whether the parameter is an undifferentiated statement, i.e. the parameter is a PPI::Statement but not one of its subclasses.</p> <h3>is_ppi_statement_subclass</h3>
<pre>    my $bool = is_ppi_statement_subclass($element);
</pre>
<p>Answers whether the parameter is a specialized statement, i.e. the parameter is a PPI::Statement but the class of the parameter is not PPI::Statement.</p> <h3>is_ppi_simple_statement</h3>
<pre>    my $bool = is_ppi_simple_statement($element);
</pre>
<p>Answers whether the parameter represents a simple statement, i.e. whether the parameter is a PPI::Statement, PPI::Statement::Break, PPI::Statement::Include, PPI::Statement::Null, PPI::Statement::Package, or PPI::Statement::Variable.</p> <h3>is_ppi_constant_element</h3>
<pre>    my $bool = is_ppi_constant_element($element);
</pre>
<p>Answers whether the parameter represents a constant value, i.e. whether the parameter is a PPI::Token::Number, PPI::Token::Quote::Literal, PPI::Token::Quote::Single, or PPI::Token::QuoteLike::Words, or is a PPI::Token::Quote::Double or PPI::Token::Quote::Interpolate which does not in fact contain any interpolated variables.</p>
<p>This subroutine does <b>not</b> interpret any form of here document as a constant value, and may not until PPI::Token::HereDoc acquires the relevant portions of the PPI::Token::Quote interface.</p>
<p>This subroutine also does <b>not</b> interpret entities created by the ReadonlyX module (or similar) or the constant pragma as constants.</p> <h3>is_subroutine_declaration</h3>
<pre>    my $bool = is_subroutine_declaration($element);
</pre>
<p>Is the parameter a subroutine declaration, named or not?</p> <h3>is_in_subroutine</h3>
<pre>    my $bool = is_in_subroutine($element);
</pre>
<p>Is the parameter a subroutine or inside one?</p> <h2>BUGS</h2>
<p>Report any issues on the public bugtracker.</p> <h2>AUTHOR</h2>
<p>Dan Book &lt;dbook@cpan.org&gt;</p>
<p>Code originally from Perl::Critic::Utils by Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt; and Perl::Critic::Utils::PPI by Elliot Shank &lt;perl@galumph.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2005-2011 Imaginative Software Systems, 2007-2011 Elliot Shank, 2017 Dan Book.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Utils, Perl::Critic::Utils::PPI</p>

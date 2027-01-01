---
title: "Perl::Critic::Utils::PPI(3)"
name: "perl-critic-utils-ppi"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-utils-ppi/"
description: "Perl::Critic::Utils::PPI – Utility functions for dealing with PPI objects."
---

<p>Perl::Critic::Utils::PPI – Utility functions for dealing with PPI objects.</p> <h2>DESCRIPTION</h2>
<p>Provides classification of PPI::Elements.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a public module. Any changes to its interface will go through a deprecation cycle.</p> <h2>IMPORTABLE SUBS</h2>
<dl> 
<dt>is_ppi_expression_or_generic_statement( $element )</dt> 
<dd>Answers whether the parameter is an expression or an undifferentiated statement. I.e. the parameter either is a PPI::Statement::Expression or the class of the parameter is PPI::Statement and not one of its subclasses other than &quot;Expression&quot;.</dd> 
<dt>is_ppi_generic_statement( $element )</dt> 
<dd>Answers whether the parameter is an undifferentiated statement, i.e. the parameter is a PPI::Statement but not one of its subclasses.</dd> 
<dt>is_ppi_statement_subclass( $element )</dt> 
<dd>Answers whether the parameter is a specialized statement, i.e. the parameter is a PPI::Statement but the class of the parameter is not PPI::Statement.</dd> 
<dt>is_ppi_simple_statement( $element )</dt> 
<dd>Answers whether the parameter represents a simple statement, i.e. whether the parameter is a PPI::Statement, PPI::Statement::Break, PPI::Statement::Include, PPI::Statement::Null, PPI::Statement::Package, or PPI::Statement::Variable.</dd> 
<dt>is_ppi_constant_element( $element )</dt> 
<dd>Answers whether the parameter represents a constant value, i.e. whether the parameter is a PPI::Token::Number, PPI::Token::Quote::Literal, PPI::Token::Quote::Single, or PPI::Token::QuoteLike::Words, or is a PPI::Token::Quote::Double or PPI::Token::Quote::Interpolate which does not in fact contain any interpolated variables. <p>This subroutine does <b>not</b> interpret any form of here document as a constant value, and may not until PPI::Token::HereDoc acquires the relevant portions of the PPI::Token::Quote interface.</p> <p>This subroutine also does <b>not</b> interpret entities created by the Readonly module or the constant pragma as constants, because the infrastructure to detect these appears not to be present, and the author of this subroutine (<b>not</b> Mr. Shank or Mr. Thalhammer) lacks the knowledge/expertise/gumption to put it in place.</p> </dd> 
<dt>is_subroutine_declaration( $element )</dt> 
<dd>Is the parameter a subroutine declaration, named or not?</dd> 
<dt>is_in_subroutine( $element )</dt> 
<dd>Is the parameter a subroutine or inside one?</dd> 
<dt>get_constant_name_element_from_declaring_statement($statement)</dt> 
<dd><b>This subroutine is deprecated.</b> You should use &quot;<b>get_constant_name_elements_from_declaring_statement()</b>&quot; in PPIx::Utils::Traversal instead. <p>Given a PPI::Statement, if the statement is a &quot;use constant&quot; or Readonly declaration statement, return the name of the thing being defined.</p> <p>Given</p>  <pre>    use constant 1.16 FOO =&gt; 'bar';
    </pre> <p>this will return &quot;FOO&quot;. Similarly, given</p>  <pre>    Readonly::Hash my %FOO =&gt; ( bar =&gt; 'baz' );
    </pre> <p>this will return &quot;%FOO&quot;.</p> <p><b>Caveat:</b> in the case where multiple constants are declared using the same &quot;use constant&quot; statement (e.g. &quot;use constant { FOO =&gt; 1, BAR =&gt; 2 };&quot;), this subroutine will return the declaring PPI::Structure::Constructor. In the case of &quot;use constant 1.16 { FOO =&gt; 1, BAR =&gt; 2 };&quot; it may return a PPI::Structure::Block instead of a PPI::Structure::Constructor, due to a parse error in PPI.</p> </dd> 
<dt>get_next_element_in_same_simple_statement( $element )</dt> 
<dd>Given a PPI::Element, this subroutine returns the next element in the same simple statement as defined by <b>is_ppi_simple_statement()</b>. If no next element can be found, this subroutine simply returns. <p>If the $element is undefined or unblessed, we simply return.</p> <p>If the $element satisfies is_ppi_simple_statement(), we return, <b>unless</b> it has a parent which is a PPI::Structure::List.</p> <p>If the $element is the last significant element in its PPI::Node, we replace it with its parent and iterate again.</p> <p>Otherwise, we return &quot;$element-&gt;snext_sibling()&quot;.</p> </dd> 
<dt>get_previous_module_used_on_same_line( $element )</dt> 
<dd>Given a PPI::Element, returns the PPI::Element representing the name of the module included by the previous &quot;use&quot; or &quot;require&quot; on the same line as the $element. If none is found, simply returns. <p>For example, with the line</p>  <pre>    use version; our $VERSION = ...;
    </pre> <p>given the PPI::Token::Symbol instance for $VERSION, this will return &quot;version&quot;.</p> <p>If the given element is in a &quot;use&quot; or &lt;require&gt;, the return is from the previous &quot;use&quot; or &quot;require&quot; on the line, if any.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Elliot Shank &lt;perl@galumph.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2011 Elliot Shank.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>

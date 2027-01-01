---
title: "PPIx::QuoteLike::Utils(3)"
name: "ppix-quotelike-utils"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-quotelike-utils/"
description: "PPIx::QuoteLike::Utils – Utility subroutines for PPIx::QuoteLike;"
---

<p>PPIx::QuoteLike::Utils – Utility subroutines for PPIx::QuoteLike;</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::QuoteLike::Utils qw{ __variables };
 
 say for __variables( PPI::Document-&gt;new( \'$foo' );</code></pre><h2>DESCRIPTION</h2>
<p>This Perl module holds code for PPIx::QuoteLike that did not seem to fit anywhere else.</p> <h2>SUBROUTINES</h2>
<p>This module supports the following public subroutines:</p> <h3>column_number</h3>
<p>This subroutine/method returns the column number of the first character in the element, or &quot;undef&quot; if that can not be determined.</p> <h3>is_ppi_quotelike_element</h3>
<p>This subroutine returns true if its argument is a PPI::Element that this package is capable of dealing with. That is, one of the following:</p>

<pre>    PPI::Token::Quote
    PPI::Token::QuoteLike::Backtick
    PPI::Token::QuoteLike::Command
    PPI::Token::QuoteLike::Readline
    PPI::Token::HereDoc
</pre>
<p>It returns false for unblessed references and for non-references.</p> <h3>line_number</h3>
<p>This subroutine/method returns the line number of the first character in the element, or &quot;undef&quot; if that can not be determined.</p> <h3>logical_filename</h3>
<p>This subroutine/method returns the logical file name (taking &quot;#line&quot; directives into account) of the file containing first character in the element, or &quot;undef&quot; if that can not be determined.</p> <h3>logical_line_number</h3>
<p>This subroutine/method returns the logical line number (taking &quot;#line&quot; directives into account) of the first character in the element, or &quot;undef&quot; if that can not be determined.</p> <h3>__normalize_interpolation_for_ppi</h3>
<p>Despite the leading underscores, this exportable subroutine is public and supported. The underscores are so it will not appear to be public code to various tools when imported into other code.</p>
<p>This subroutine takes as its argument a string representing an interpolation. It removes such things as braces around variable names to make it into more normal Perl -- which is to say Perl that produces a more normal PPI parse. Sample transformations are:</p>

<pre> '${foo}'        =&gt; '$foo'
 '@{[ foo() ]}'  =&gt; 'foo()'
 '${\( foo() )}' =&gt; 'foo()'
</pre>
<p><b>NOTE</b> that this is not intended for general code cleanup. Specifically, it assumes that its argument is an interpolation and <b>only</b> an interpolation. Feeding it anything else is unsupported, and probably will not return anything useful.</p> <h3>statement</h3>
<p>This subroutine/method returns the PPI::Statement that contains this element, or nothing if the statement can not be determined.</p>
<p>In general this method will return something only under the following conditions:</p>
<ul> <li>The element is contained in a PPIx::Regexp object;</li> <li>That object was initialized from a PPI::Element;</li> <li>The PPI::Element is contained in a statement.</li>
</ul> <h3>visual_column_number</h3>
<p>This subroutine/method returns the visual column number (taking tabs into account) of the first character in the element, or &quot;undef&quot; if that can not be determined.</p> <h3>__variables</h3>
<pre> say for __variables( PPI::Document-&gt;new( \'$foo' );
</pre>
<p><b>NOTE</b> that this subroutine is discouraged, and may well be deprecated and removed. I have two problems with it. The first is that it returns variable names rather than PPI::Element objects, leaving you no idea how the variables are used. The second is that it does not properly handle things like &quot;${^CAPTURE[0]}&quot;, and it seems infeasible to make it do so. It was originally written for the benefit of Perl::Critic::Policy::Variables::ProhibitUnusedVarsStricter, but has proven inadequate to that policy's needs.</p>
<p>Despite the leading underscores, this exportable subroutine is public and supported. The underscores are so it will not appear to be public code to various tools when imported into other code.</p>
<p>This subroutine takes as its only argument a PPI::Element, and returns the names of all variables found in that element, in no particular order. Scope is not taken into account.</p>
<p>In addition to reporting variables parsed as such by PPI, and various corner cases such as &quot;${]}&quot; where PPI is blind to the use of the variable, this subroutine looks inside the following PPI classes:</p>

<pre>    PPI::Token::Quote
    PPI::Token::QuoteLike::Backtick
    PPI::Token::QuoteLike::Command
    PPI::Token::QuoteLike::Readline
    PPI::Token::HereDoc
</pre>
<p>If PPIx::Regexp is installed, it will also look inside</p>

<pre>    PPI::Token::QuoteLike::Regexp
    PPI::Token::Regexp::Match
    PPI::Token::Regexp::Substitute
</pre>
<p>Unfortunately I can not make &quot;PPIx::Regexp&quot; a requirement for this module, because of the possibility of a circular dependency.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-QuoteLike/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2016-2022, 2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the files <i>LICENSE-Artistic</i> and <i>LICENSE-GPL</i>.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>

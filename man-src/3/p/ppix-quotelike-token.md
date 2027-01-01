---
title: "PPIx::QuoteLike::Token(3)"
name: "ppix-quotelike-token"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-quotelike-token/"
description: "PPIx::QuoteLike::Token – Represent any token."
---

<p>PPIx::QuoteLike::Token – Represent any token.</p> <h2>SYNOPSIS</h2>
<pre><code>This is an abstract class, and should not be instantiated by the user.</code></pre><h2>DESCRIPTION</h2>
<p>This Perl module represents the base of the token hierarchy.</p> <h2>INHERITANCE</h2>
<p>&quot;PPIx::QuoteLike::Token&quot; is not descended from any other class.</p>
<p>&quot;PPIx::QuoteLike::Token&quot; is the parent of PPIx::QuoteLike::Token::Control, PPIx::QuoteLike::Token::Interpolation, PPIx::QuoteLike::Token::String, PPIx::QuoteLike::Token::Structure, PPIx::QuoteLike::Token::Unknown and PPIx::QuoteLike::Token::Whitespace.</p> <h2>METHODS</h2>
<p>This class supports the following public methods:</p> <h3>column_number</h3>
<p>This method returns the column number of the first character in the element, or &quot;undef&quot; if that can not be determined.</p> <h3>content</h3>
<pre> say $token-&gt;content();
</pre>
<p>This method returns the text that makes up the token.</p> <h3>error</h3>
<pre> say $token-&gt;error();
</pre>
<p>This method returns the error text. This will be &quot;undef&quot; unless the token actually represents an error.</p> <h3>line_number</h3>
<p>This method returns the line number of the first character in the element, or &quot;undef&quot; if that can not be determined.</p> <h3>location</h3>
<p>This method returns a reference to an array describing the position of the element in the string, or &quot;undef&quot; if the location is unavailable.</p>
<p>The array is compatible with the corresponding PPI::Element method.</p> <h3>logical_filename</h3>
<p>This method returns the logical file name (taking &quot;#line&quot; directives into account) of the file containing first character in the element, or &quot;undef&quot; if that can not be determined.</p> <h3>logical_line_number</h3>
<p>This method returns the logical line number (taking &quot;#line&quot; directives into account) of the first character in the element, or &quot;undef&quot; if that can not be determined.</p> <h3>parent</h3>
<pre> my $parent = $token-&gt;parent();
</pre>
<p>This method returns the token's parent, which will be the PPIx::QuoteLike object that contains it.</p> <h3>next_sibling</h3>
<pre> my $next = $token-&gt;next_sibling();
</pre>
<p>This method returns the token after the invocant, or nothing if there is none.</p> <h3>perl_version_introduced</h3>
<p>This method returns the version of Perl in which the element was introduced. This will be at least 5.000. Before 5.006 I am relying on the <i>perldelta</i>, <i>perlre</i>, and <i>perlop</i> documentation, since I have been unable to build earlier Perls. Since I have found no documentation before 5.003, I assume that anything found in 5.003 is also in 5.000.</p>
<p>Since this all depends on my ability to read and understand masses of documentation, the results of this method should be viewed with caution, if not downright skepticism.</p>
<p>There are also cases which are ambiguous in various ways. For those see &quot;RESTRICTIONS&quot; in PPIx::Regexp, and especially &quot;Changes in Syntax&quot; in PPIx::Regexp.</p> <h3>perl_version_removed</h3>
<p>This method returns the version of Perl in which the element was removed. If the element is still valid the return is &quot;undef&quot;.</p>
<p>All the <i>caveats</i> to <b>perl_version_introduced()</b> apply here also, though perhaps less severely since although many features have been introduced since 5.0, few have been removed.</p> <h3>previous_sibling</h3>
<pre> my $prev = $token-&gt;previous_sibling();
</pre>
<p>This method returns the token before the invocant, or nothing if there is none.</p> <h3>significant</h3>
<pre> $token-&gt;significant()
     and say 'significant';
</pre>
<p>This Boolean method returns a true value if the token is significant, and a false one otherwise.</p> <h3>snext_sibling</h3>
<pre> my $next = $token-&gt;snext_sibling();
</pre>
<p>This method returns the significant token after the invocant, or nothing if there is none.</p> <h3>sprevious_sibling</h3>
<pre> my $prev = $token-&gt;sprevious_sibling();
</pre>
<p>This method returns the significant token before the invocant, or nothing if there is none.</p> <h3>statement</h3>
<p>This method returns the PPI::Statement that contains this token, or nothing if the statement can not be determined.</p>
<p>In general this method will return something only under the following conditions:</p>
<ul> <li>The token is contained in a PPIx::QuoteLike object;</li> <li>That object was initialized from a PPI::Element;</li> <li>The PPI::Element is contained in a statement.</li>
</ul> <h3>top</h3>
<p>This method returns the top of the hierarchy.</p> <h3>variables</h3>
<pre> say &quot;Interpolates $_&quot; for $elem-&gt;variables();
</pre>
<p><b>NOTE</b> that this method is discouraged, and may well be deprecated and removed. I have two problems with it. The first is that it returns variable names rather than PPI::Element objects, leaving you no idea how the variables are used. The second is that it does not properly handle things like &quot;${^CAPTURE[0]}&quot;, and it seems infeasible to make it do so. It was originally written for the benefit of Perl::Critic::Policy::Variables::ProhibitUnusedVarsStricter, but has proven inadequate to that policy's needs.</p>
<p>This convenience method returns all interpolated variables. Each is returned only once, and they are returned in no particular order.</p>
<p><b>NOTE</b> that because this class does not represent an interpolation, this method returns nothing.</p> <h3>visual_column_number</h3>
<p>This method returns the visual column number (taking tabs into account) of the first character in the element, or &quot;undef&quot; if that can not be determined.</p> <h2>SEE ALSO</h2>
<p>PPIx::QuoteLike.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-QuoteLike/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2016-2022, 2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the files <i>LICENSE-Artistic</i> and <i>LICENSE-GPL</i>.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>

---
title: "PPIx::QuoteLike::Token::Interpolation(3)"
name: "ppix-quotelike-token-interpolation"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-quotelike-token-interpolation/"
description: "PPIx::QuoteLike::Token::Interpolation – Represent an interpolation"
---

<p>PPIx::QuoteLike::Token::Interpolation – Represent an interpolation</p> <h2>SYNOPSIS</h2>
<p>This class should not be instantiated by the user. See below for public methods.</p><h2>INHERITANCE</h2>
<p>&quot;PPIx::QuoteLike::Token::Interpolation&quot; is a PPIx::QuoteLike::Token.</p>
<p>&quot;PPIx::QuoteLike::Token::Interpolation&quot; has no descendants.</p> <h2>DESCRIPTION</h2>
<p>This Perl class represents an interpolation into a quote-like string.</p> <h2>METHODS</h2>
<p>This class supports the following public methods in addition to those of its superclass:</p> <h3>ppi</h3>
<pre> my $ppi = $elem-&gt;ppi();
</pre>
<p>This convenience method returns the PPI::Document representing the content. This document should be considered read only. An exception will be thrown if PPI::Document can not be loaded.</p>
<p>Note that the content of the returned PPI::Document may not be the same as the content of the original &quot;PPIx::Regexp::Token::Interpolation&quot;. This can happen because interpolated variable names may be enclosed in curly brackets, but this does not happen in normal code. For example, in &quot;/${foo}bar/&quot;, the content of the &quot;PPIx::Regexp::Token::Interpolation&quot; object will be '${foo}', but the content of the &quot;PPI::Document&quot; will be '$foo'.</p> <h3>variables</h3>
<pre> say &quot;Interpolates $_&quot; for $elem-&gt;variables();
</pre>
<p><b>NOTE</b> that this method is discouraged, and may well be deprecated and removed. I have two problems with it. The first is that it returns variable names rather than PPI::Element objects, leaving you no idea how the variables are used. The second is that it does not properly handle things like &quot;${^CAPTURE[0]}&quot;, and it seems infeasible to make it do so. It was originally written for the benefit of Perl::Critic::Policy::Variables::ProhibitUnusedVarsStricter, but has proven inadequate to that policy's needs.</p>
<p>This convenience method returns all interpolated variables. Each is returned only once, and they are returned in no particular order.</p> <h2>SEE ALSO</h2>
<p>PPIx::QuoteLike::Token.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-QuoteLike/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2016-2022, 2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the files <i>LICENSE-Artistic</i> and <i>LICENSE-GPL</i>.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>

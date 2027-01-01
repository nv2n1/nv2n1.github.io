---
title: "PPIx::Regexp::Structure(3)"
name: "ppix-regexp-structure"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-structure/"
description: "PPIx::Regexp::Structure – Represent a structure."
---

<p>PPIx::Regexp::Structure – Represent a structure.</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr{(foo)}' )-&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Structure&quot; is a PPIx::Regexp::Node.</p>
<p>&quot;PPIx::Regexp::Structure&quot; is the parent of PPIx::Regexp::Structure::Assertion, PPIx::Regexp::Structure::BranchReset, PPIx::Regexp::Structure::Capture, PPIx::Regexp::Structure::CharClass, PPIx::Regexp::Structure::Code, PPIx::Regexp::Structure::Main, PPIx::Regexp::Structure::Modifier, PPIx::Regexp::Structure::Quantifier, PPIx::Regexp::Structure::Script_Run, PPIx::Regexp::Structure::Subexpression, PPIx::Regexp::Structure::Switch and PPIx::Regexp::Structure::Unknown.</p> <h2>DESCRIPTION</h2>
<p>This class represents a bracketed construction of some sort. The brackets are considered part of the structure, but not inside it. So the elements() method returns the brackets if they are defined, but the children() method does not.</p> <h2>METHODS</h2>
<p>This class provides the following public methods. Methods not documented here are private, and unsupported in the sense that the author reserves the right to change or remove them without notice.</p> <h3>elements</h3>
<p>This override returns all components of the structure, including those that define it.</p> <h3>finish</h3>
<pre> my $elem = $struct-&gt;finish();
 my @elem = $struct-&gt;finish();
 my $elem = $struct-&gt;finish( 0 );
</pre>
<p>Returns the finishing structure element. This is included in the &quot;elements&quot; but not in the &quot;children&quot;.</p>
<p>The finishing element is actually an array, though it should never have more than one element. Calling &quot;finish&quot; in list context gets you all elements of the array. Calling it in scalar context gets you an element of the array, defaulting to element 0 if no argument is passed.</p> <h3>start</h3>
<pre> my $elem = $struct-&gt;start();
 my @elem = $struct-&gt;start();
 my $elem = $struct-&gt;start( 0 );
</pre>
<p>Returns the starting structure element. This is included in the &quot;elements&quot; but not in the &quot;children&quot;.</p>
<p>The starting element is actually an array. The first element (element 0) is the actual starting delimiter. Subsequent elements, if any, are insignificant elements (comments or white space) absorbed into the start element for ease of parsing subsequent elements.</p>
<p>Calling &quot;start&quot; in list context gets you all elements of the array. Calling it in scalar context gets you an element of the array, defaulting to element 0 if no argument is passed.</p> <h3>type</h3>
<pre> my $elem = $struct-&gt;type();
 my @elem = $struct-&gt;type();
 my $elem = $struct-&gt;type( 0 );
</pre>
<p>Returns the group type if any. This will be the leading PPIx::Regexp::Token::GroupType token if any. This is included in &quot;elements&quot; but not in &quot;children&quot;.</p>
<p>The type is actually an array. The first element (element 0) is the actual type determiner. Subsequent elements, if any, are insignificant elements (comments or white space) absorbed into the type element for consistency with the way the start element is handled.</p>
<p>Calling &quot;type&quot; in list context gets you all elements of the array. Calling it in scalar context gets you an element of the array, defaulting to element 0 if no argument is passed.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>

---
title: "Type::Tiny::XS(3)"
name: "type-tiny-xs"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-tiny-xs/"
description: "Type::Tiny::XS – provides an XS boost for some of Type::Tiny's built-in type constraints"
---

<p>Type::Tiny::XS – provides an XS boost for some of Type::Tiny's built-in type constraints</p> <h2>SYNOPSIS</h2>
<pre><code>   use Types::Standard qw(Int);</code></pre><h2>DESCRIPTION</h2>
<p>This module is optionally used by Type::Tiny 0.045_03 and above to provide faster, C-based implementations of some type constraints. (This package has only core dependencies, and does not depend on Type::Tiny, so other data validation frameworks might also consider using it!)</p>
<p>Only the following three functions should be considered part of the supported API:</p>
<dl> 
<dt>Type::Tiny::XS::get_coderef_for($type)</dt> 
<dd>Given a supported type constraint name, such as &quot;Int&quot;, returns a coderef that can be used to validate a parameter against this constraint. <p>Returns undef if this module cannot provide a suitable coderef.</p> </dd> 
<dt>Type::Tiny::XS::get_subname_for($type)</dt> 
<dd>Like &quot;get_coderef_for&quot; but returns the name of such a sub as a string. <p>Returns undef if this module cannot provide a suitable sub name.</p> </dd> 
<dt>Type::Tiny::XS::is_known($coderef)</dt> 
<dd>Returns true if the coderef was provided by Type::Tiny::XS.</dd>
</dl>
<p>In addition to the above functions, the subs returned by &quot;get_coderef_for&quot; and &quot;get_subname_for&quot; are considered part of the &quot;supported API&quot;, but only for the lifetime of the Perl process that returned them.</p>
<p>To clarify, if you call get_subname_for(&quot;ArrayRef[Int]&quot;) in a script, this will return the name of a sub. That sub (which can be used to validate arrayrefs of integers) is now considered part of the supported API of Type::Tiny::XS until the script finishes running. Next time the script runs, there is no guarantee that the sub will continue to exist, or continue to do the same thing.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=Type-Tiny-XS&gt;.</p> <h2>SEE ALSO</h2>
<p>Type::Tiny, Types::Standard.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt; forked all this from Mouse::Util::TypeConstraints.</p>
<p><b>ArrayLike</b>, <b>HashLike</b>, <b>CodeLike</b>, and <b>StringLike</b> constraints based on code by ikegami on StackOverflow.</p>
<p>&lt;https://stackoverflow.com/a/64019481/1990570&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2014, 2018-2020 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>

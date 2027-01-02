---
title: "distinkt-dist(1)"
name: "distinkt-dist"
section: "1"
letter: "d"
url: "/docs/linux/man/1-distinkt-dist/"
description: "distinkt-dist – build a tarball for a Dist::Inkt-based distribution"
---

<p>distinkt-dist – build a tarball for a Dist::Inkt-based distribution</p> <h2>SYNOPSIS</h2>
<pre><code>   distinkt-dist [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Supported options:</p>
<dl> 
<dt><b>--targetdir=Str</b></dt> 
<dd>Defaults to &quot;$name-$version&quot;.</dd> 
<dt><b>--should_compress=Bool</b></dt> 
<dd>Defaults to true.</dd> 
<dt><b>--should_sign=Bool</b></dt> 
<dd>Defaults to true.</dd> 
<dt><b>--TRAVIS</b></dt> 
<dd>Shortcut for &quot;--should_sign=0 --should_compress=0&quot;.</dd>
</dl>
<p>By rooting through the source code for Dist::Inkt you may be able to find other options that might or might not work.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>

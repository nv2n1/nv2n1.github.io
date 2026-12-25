---
title: "IO::Lines(3)"
name: "io-lines"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-lines/"
description: "IO::Lines – IO:: interface for reading/writing an array of lines"
---

<p>IO::Lines – IO:: interface for reading/writing an array of lines</p> <h2>SYNOPSIS</h2>
<pre><code>    use IO::Lines;
    ### See IO::ScalarArray for details</code></pre><h2>DESCRIPTION</h2>
<p>This class implements objects which behave just like FileHandle (or IO::Handle) objects, except that you may use them to write to (or read from) an array of lines. &quot;tiehandle&quot; capable as well.</p>
<p>This is a subclass of IO::ScalarArray in which the underlying array has its data stored in a line-oriented-format: that is, every element ends in a &quot;\n&quot;, with the possible exception of the final element. This makes getline() <i>much</i> more efficient; if you plan to do line-oriented reading/printing, you want this class.</p>
<p>The print() method will enforce this rule, so you can print arbitrary data to the line-array: it will break the data at newlines appropriately.</p>
<p>See IO::ScalarArray for full usage and warnings.</p> <h2>VERSION</h2>
<p>$Id: Lines.pm,v 1.3 2005/02/10 21:21:53 dfs Exp $</p> <h2>AUTHOR</h2>
<p>Eryq (<i>eryq@zeegee.com</i>). President, ZeeGee Software Inc (<i>http://www.zeegee.com</i>).</p> <h2>CONTRIBUTORS</h2>
<p>Dianne Skoll (<i>dfs@roaringpenguin.com</i>).</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 1997 Erik (Eryq) Dorfman, ZeeGee Software, Inc. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

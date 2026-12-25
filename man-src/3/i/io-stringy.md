---
title: "IO::Stringy(3)"
name: "io-stringy"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-stringy/"
description: "IO-stringy – I/O on in-core objects like strings and arrays"
---

<p>IO-stringy – I/O on in-core objects like strings and arrays</p> <h2>SYNOPSIS</h2>
<pre><code>    use strict;
    use warnings;
    use IO::AtomicFile; # Write a file which is updated atomically
    use IO::InnerFile; # define a file inside another file
    use IO::Lines; # I/O handle to read/write to array of lines
    use IO::Scalar; # I/O handle to read/write to a string
    use IO::ScalarArray; # I/O handle to read/write to array of scalars
    use IO::Wrap; # Wrap old-style FHs in standard OO interface
    use IO::WrapTie; # Tie your handles &amp; retain full OO interface
    # ...</code></pre><h2>DESCRIPTION</h2>
<p>This toolkit primarily provides modules for performing both traditional and object-oriented i/o) on things <i>other</i> than normal filehandles; in particular, IO::Scalar, IO::ScalarArray, and IO::Lines.</p>
<p>In the more-traditional IO::Handle front, we have IO::AtomicFile which may be used to painlessly create files which are updated atomically.</p>
<p>And in the &quot;this-may-prove-useful&quot; corner, we have IO::Wrap, whose exported <b>wraphandle()</b> function will clothe anything that's not a blessed object in an IO::Handle-like wrapper... so you can just use OO syntax and stop worrying about whether your function's caller handed you a string, a globref, or a FileHandle.</p> <h2>AUTHOR</h2>
<p>Eryq (<i>eryq@zeegee.com</i>). President, ZeeGee Software Inc (<i>http://www.zeegee.com</i>).</p> <h2>CONTRIBUTORS</h2>
<p>Dianne Skoll (<i>dfs@roaringpenguin.com</i>).</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 1997 Erik (Eryq) Dorfman, ZeeGee Software, Inc. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

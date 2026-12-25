---
title: "IO::AtomicFile(3)"
name: "io-atomicfile"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-atomicfile/"
description: "IO::AtomicFile – write a file which is updated atomically"
---

<p>IO::AtomicFile – write a file which is updated atomically</p> <h2>SYNOPSIS</h2>
<pre><code>    use strict;
    use warnings;
    use feature 'say';
    use IO::AtomicFile;
    # Write a temp file, and have it install itself when closed:
    my $fh = IO::AtomicFile-&gt;open("bar.dat", "w");
    $fh-&gt;say("Hello!");
    $fh-&gt;close || die "couldn't install atomic file: $!";
    # Write a temp file, but delete it before it gets installed:
    my $fh = IO::AtomicFile-&gt;open("bar.dat", "w");
    $fh-&gt;say("Hello!");
    $fh-&gt;delete;
    # Write a temp file, but neither install it nor delete it:
    my $fh = IO::AtomicFile-&gt;open("bar.dat", "w");
    $fh-&gt;say("Hello!");
    $fh-&gt;detach;</code></pre><h2>DESCRIPTION</h2>
<p>This module is intended for people who need to update files reliably in the face of unexpected program termination.</p>
<p>For example, you generally don't want to be halfway in the middle of writing <i>/etc/passwd</i> and have your program terminate! Even the act of writing a single scalar to a filehandle is <i>not</i> atomic.</p>
<p>But this module gives you true atomic updates, via &quot;rename&quot;. When you open a file <i>/foo/bar.dat</i> via this module, you are <i>actually</i> opening a temporary file <i>/foo/bar.dat..TMP</i>, and writing your output there. The act of closing this file (either explicitly via &quot;close&quot;, or implicitly via the destruction of the object) will cause &quot;rename&quot; to be called... therefore, from the point of view of the outside world, the file's contents are updated in a single time quantum.</p>
<p>To ensure that problems do not go undetected, the &quot;close&quot; method done by the destructor will raise a fatal exception if the &quot;rename&quot; fails. The explicit &quot;close&quot; just returns &quot;undef&quot;.</p>
<p>You can also decide at any point to trash the file you've been building.</p> <h2>METHODS</h2>
<p>IO::AtomicFile inherits all methods from IO::File and implements the following new ones.</p> <h3>close</h3>
<pre>    $fh-&gt;close();
</pre>
<p>This method calls its parent &quot;close&quot; in IO::File and then renames its temporary file as the original file name.</p> <h3>delete</h3>
<pre>    $fh-&gt;delete();
</pre>
<p>This method calls its parent &quot;close&quot; in IO::File and then deletes the temporary file.</p> <h3>detach</h3>
<pre>    $fh-&gt;detach();
</pre>
<p>This method calls its parent &quot;close&quot; in IO::File. Unlike &quot;delete&quot; in IO::AtomicFile it does not then delete the temporary file.</p> <h2>AUTHOR</h2>
<p>Eryq (<i>eryq@zeegee.com</i>). President, ZeeGee Software Inc (<i>http://www.zeegee.com</i>).</p> <h2>CONTRIBUTORS</h2>
<p>Dianne Skoll (<i>dfs@roaringpenguin.com</i>).</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 1997 Erik (Eryq) Dorfman, ZeeGee Software, Inc. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

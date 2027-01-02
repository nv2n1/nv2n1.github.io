---
title: "Acme::Bleach(3)"
name: "acme-bleach"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acme-bleach/"
description: "Acme::Bleach – For really clean programs"
---

<p>Acme::Bleach – For really clean programs</p> <h2>SYNOPSIS</h2>
<pre><code>    use Acme::Bleach;
    print "Hello world";</code></pre><h2>DESCRIPTION</h2>
<p>The first time you run a program under &quot;use Acme::Bleach&quot;, the module removes all the unsightly printable characters from your source file. The code continues to work exactly as it did before, but now it looks like this:</p>

<pre>    use Acme::Bleach;
</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;Can't bleach '%s'&quot;</dt> 
<dd>Acme::Bleach could not access the source file to modify it.</dd> 
<dt>&quot;Can't rebleach '%s'&quot;</dt> 
<dd>Acme::Bleach could not access the source file to execute it.</dd>
</dl> <h2>SEE ALSO</h2>
<p>http://www.templetons.com/tech/proletext.html</p> <h2>AUTHOR</h2>
<p>Damian Conway (as if you couldn't guess)</p> <h2>COPYRIGHT</h2>
<pre>   Copyright (c) 2001, Damian Conway. All Rights Reserved.
 This module is free software. It may be used, redistributed
and/or modified under the terms of the Perl Artistic License
     (see http://www.perl.com/perl/misc/Artistic.html)
</pre>

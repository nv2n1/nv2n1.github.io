---
title: "Tie::Handle::SkipHeader(3)"
name: "tie-handle-skipheader"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tie-handle-skipheader/"
description: "Tie::Handle::SkipHeader – Tied handle that hides an RFC822-style header"
---

<p>Tie::Handle::SkipHeader – Tied handle that hides an RFC822-style header</p> <h2>VERSION</h2>
<p>version 0.004</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tie::Handle::SkipHeader;
  tie *FH, 'Tie::Handle::SkipHeader', "&lt;", $filename;</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of Tie::Handle::Offset automatically hides an email-style message header. After opening the file, it reads up to a blank or white-space-only line and sets the offset to the next byte.</p> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2012 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

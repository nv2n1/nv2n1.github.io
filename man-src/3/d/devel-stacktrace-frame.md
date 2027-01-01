---
title: "Devel::StackTrace::Frame(3)"
name: "devel-stacktrace-frame"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-stacktrace-frame/"
description: "Devel::StackTrace::Frame – A single frame in a stack trace"
---

<p>Devel::StackTrace::Frame – A single frame in a stack trace</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>See Devel::StackTrace for details.</p> <h2>METHODS</h2>
<p>See Perl's &quot;caller&quot; documentation for more information on what these methods return.</p> <h3>$frame-&gt;package</h3>
<p>The package which created this frame.</p> <h3>$frame-&gt;filename</h3>
<p>The filename which created this frame.</p> <h3>$frame-&gt;line</h3>
<p>The line where the frame was created.</p> <h3>$frame-&gt;subroutine</h3>
<p>The subroutine which created this frame.</p> <h3>$frame-&gt;hasargs</h3>
<p>This will be true if a new @_ was created for this this frame.</p> <h3>$frame-&gt;wantarray</h3>
<p>This indicates the context for the call for this frame. This will be true if called in array context, false in scalar context, and &quot;undef&quot; in void context.</p> <h3>$frame-&gt;evaltext</h3>
<p>Returns undef if the frame was not part of an eval.</p> <h3>$frame-&gt;is_require</h3>
<p>Returns undef if the frame was not part of a require.</p> <h3>$frame-&gt;args</h3>
<p>Returns the arguments passed to the frame. Note that any arguments that are references are returned as references, not copies.</p> <h3>$frame-&gt;hints</h3>
<p>Returns the value of $^H for this frame.</p> <h3>$frame-&gt;bitmask</h3>
<p>Returns the value of $bitmask for this frame.</p> <h3>$frame-&gt;as_string</h3>
<p>Returns a string containing a description of the frame.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Devel-StackTrace/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Devel-StackTrace can be found at &lt;https://github.com/houseabsolute/Devel-StackTrace&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2000 - 2024 by David Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>

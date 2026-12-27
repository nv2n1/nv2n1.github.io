---
title: "DirHandle(3)"
name: "dirhandle"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dirhandle/"
description: "DirHandle – (obsolete) supply object methods for directory handles"
---

<p>DirHandle – (obsolete) supply object methods for directory handles</p> <h2>SYNOPSIS</h2>
<pre><code>    # recommended approach since Perl 5.6: do not use DirHandle
    if (opendir my $d, '.') {
        while (readdir $d) { something($_); }
        rewind $d;
        while (readdir $d) { something_else($_); }
    }
    # how you would use this module if you were going to
    use DirHandle;
    if (my $d = DirHandle-&gt;new(".")) {
        while (defined($_ = $d-&gt;read)) { something($_); }
        $d-&gt;rewind;
        while (defined($_ = $d-&gt;read)) { something_else($_); }
    }</code></pre><h2>DESCRIPTION</h2>
<p><b>There is no reason to use this module nowadays.</b></p>
<p>The &quot;DirHandle&quot; method provide an alternative interface to the <b>opendir()</b>, <b>closedir()</b>, <b>readdir()</b>, and <b>rewinddir()</b> functions.</p>
<p>Up to Perl 5.5, <b>opendir()</b> could not autovivify a directory handle from &quot;undef&quot;, so using a lexical handle required using a function from Symbol to create an anonymous glob, which took a separate step. &quot;DirHandle&quot; encapsulates this, which allowed cleaner code than <b>opendir()</b>. Since Perl 5.6, <b>opendir()</b> alone has been all you need for lexical handles.</p>

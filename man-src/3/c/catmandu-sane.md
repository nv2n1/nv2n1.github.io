---
title: "Catmandu::Sane(3)"
name: "catmandu-sane"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-sane/"
description: "Catmandu::Sane – Package boilerplate"
---

<p>Catmandu::Sane – Package boilerplate</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu::Sane;
    # Provides all the 5.10 features.
    say("what"); 
    given($foo) {
        when(1)     { say "1" }
        when([2,3]) { say "2 or 3" }
        when(/abc/) { say "has abc" }
        default     { none of the above } 
    }
    sub next_id{
      state $id;
      ++$id;
    }
    # Provides try/catch[/finally] try/catch_case[/finally]
    try {
    } catch {};
    # Provides
    Catmandu::Error-&gt;throw("error");
    Catmandu::BadVal-&gt;throw("eek val");
    Catmandu::BadArg-&gt;throw("eek arg");
    Catmandu::NotImplemented-&gt;throw("can't do that!");</code></pre><h2>DESCRIPTION</h2>
<p>Package boilerplate equivalent to:</p>

<pre>    use strict;
    use warnings;
    use feature qw(:5.10);
    use utf8;
    use IO::File ();
    use IO::Handle ();
    use Try::Tiny::ByClass;
    use Catmandu::Error;
</pre>

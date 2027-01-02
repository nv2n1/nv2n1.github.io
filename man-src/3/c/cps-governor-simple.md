---
title: "CPS::Governor::Simple(3)"
name: "cps-governor-simple"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cps-governor-simple/"
description: "\"CPS::Governor::Simple\" – iterate immediately as fast as possible"
---

<p>&quot;CPS::Governor::Simple&quot; – iterate immediately as fast as possible</p> <h2>SYNOPSIS</h2>
<pre><code> use CPS qw( gkforeach );
 use CPS::Governor::Simple;
 my $gov = CPS::Governor::Simple-&gt;new;
 gkforeach( $gov, [ 1 .. 10 ],
    sub { 
       my ( $item, $knext ) = @_;
       print "$item\n";
       goto &amp;$knext;
    },
    sub {},
 );</code></pre><h2>DESCRIPTION</h2>
<p>This CPS::Governor allows the functions using it to run as fast as possible. It invokes its continuations immediately using a tailcall, so as not to let the stack grow arbitrarily.</p>
<p>Its constructor takes no special arguments, and it provides no other methods beyond those of &quot;CPS::Governor&quot;.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>

---
title: "Devel::LexAlias(3)"
name: "devel-lexalias"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-lexalias/"
description: "Devel::LexAlias – alias lexical variables"
---

<p>Devel::LexAlias – alias lexical variables</p> <h2>SYNOPSIS</h2>
<pre><code> use Devel::LexAlias qw(lexalias);
 sub steal_my_x {
     my $foo = 1;
     lexalias(1, '$x', \$foo);
 }
 sub foo {
     my $x = 22;
     print $x; # prints 22
     steal_my_x;
     print $x; # prints 1
 }</code></pre><h2>DESCRIPTION</h2>
<p>Devel::LexAlias provides the ability to alias a lexical variable in a subroutines scope to one of your choosing.</p>
<p>If you don't know why you'd want to do this, I'd suggest that you skip this module. If you think you have a use for it, I'd insist on it.</p>
<p>Still here?</p>
<dl> 
<dt>lexalias( $where, $name, $variable )</dt> 
<dd>$where refers to the subroutine in which to alias the lexical, it can be a coderef or a call level such that you'd give to &quot;caller&quot; <p>$name is the name of the lexical within that subroutine</p> <p>$variable is a reference to the variable to install at that location</p> </dd>
</dl> <h2>BUGS</h2>
<p>lexalias delves into the internals of the interpreter to perform its actions and is so very sensitive to bad data, which will likely result in flaming death, or a core dump. Consider this a warning.</p>
<p>There is no checking that you are attaching a suitable variable back into the pad as implied by the name of the variable, so it is possible to do the following:</p>

<pre> lexalias( $sub, '$foo', [qw(an array)] );
</pre>
<p>The behaviour of this is untested, I imagine badness is very close on the horizon though.</p> <h2>SEE ALSO</h2>
<p>peek_sub from PadWalker, Devel::Peek</p> <h2>AUTHOR</h2>
<p>Richard Clamp &lt;richardc@unixbeard.net&gt; with close reference to PadWalker by Robin Houston</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002, 2013, Richard Clamp. All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>

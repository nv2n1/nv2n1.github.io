---
title: "runhaskell(1)"
name: "runhaskell"
section: "1"
letter: "r"
url: "/docs/linux/man/1-runhaskell/"
description: "runghc – program to run Haskell programs without first having to compile them."
---

<p>runghc – program to run Haskell programs without first having to compile them.</p> <h2>SYNOPSIS</h2>
<pre><code>runghc [runghc|flags] [GHC|flags] module [program|flags]...</code></pre><h2>DESCRIPTION</h2>
<p><b>runghc</b> is considered a non-interactive interpreter and part of The Glasgow Haskell Compiler. <b>runghc</b> is a compiler that automatically runs its results at the end.</p> <h2>OPTIONS</h2>
<dl> 
<dt>the flags are:</dt> 
 
<dt><b>-f</b></dt> 
<dd>it tells runghc which GHC to use to run the program. If it is not given then runghc will search for GHC in the directories in the system search path. runghc -f /path/to/ghc</dd> 
<dt><b>--</b></dt> 
<dd>runghc will try to work out where the boundaries between [runghc flags] and [GHC flags], and [GHC flags] and module are, but you can use a -- flag if it doesn't get it right. For example, runghc -- -fglasgow-exts Foo means runghc won't try to use glasgow-exts as the path to GHC, but instead will pass the flag to GHC.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>runghc foo</b></dt> 

</dl>
<p><b>runghc -f /path/to/ghc foo</b></p>
<dl> 
<dt><b>runghc -- -fglasgow-exts Foo</b></dt> 

</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ghc/">ghc</a></b>(1), <b>ghci</b>(1).</p>
 <h2>COPYRIGHT</h2>
<p>Copyright 2002, The University Court of the University of Glasgow. All rights reserved.</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Efrain Valles Pulgar &lt;effie.jayx@gmail.com&gt;. This is free documentation; see the GNU General Public Licence version 2 or later for copying conditions. There is NO WARRANTY.</p>

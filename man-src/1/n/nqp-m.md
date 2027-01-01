---
title: "nqp-m(1)"
name: "nqp-m"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nqp-m/"
description: "nqp-m – Not Quite Perl Compiler"
---

<p>nqp-m – Not Quite Perl Compiler</p> <h2>SYNOPSIS</h2>
<pre><code> nqp-m [switches] [--] [programfile] [arguments]</code></pre><h2>DESCRIPTION</h2>
<p>With no arguments, enters a REPL. With a &quot;[programfile]&quot; or the &quot;-e&quot; option, compiles the given program and by default also executes the compiled code.</p>

<pre>  -e program           one line of program
  -h, --help           display this help text
  --target=[stage]     specify compilation stage to emit
  -t, --trace=[flags]  enable trace flags
  --encoding=[mode]    specify string encoding mode
  -o, --output=[name]  specify name of output file
  -v, --version        display version information
  --stagestats         display time spent in the compilation stages
  --ll-exception       display a low level backtrace on errors
</pre>
<p>Note that only boolean single-letter options may be bundled</p> <h2>MOARVM OPTIONS</h2>
<p>To specify options to the underlying MoarVM virtual machine, you must explicitly run &quot;moar&quot;; you cannot specify these options by using the &quot;perl6&quot; executable.</p>

<pre> moar [--crash] [--libpath=...] input.moarvm [program args]
</pre>
<p>See &quot;moar --help&quot; for a list of valid MoarVM options.</p> <h2>AUTHORS</h2>
<p>Written by the NQP contributors, see the CREDITS file.</p>
<p>This manual page was written by Alessandro Ghedini for the Debian project, and may be used by others.</p>

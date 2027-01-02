---
title: "Thread::Serialize(3)"
name: "thread-serialize"
section: "3"
letter: "t"
url: "/docs/linux/man/3-thread-serialize/"
description: "Thread::Serialize – serialize data-structures between threads"
---

<p>Thread::Serialize – serialize data-structures between threads</p> <h2>SYNOPSIS</h2>
<pre><code>  use Thread::Serialize;    # export freeze() and thaw()
  use Thread::Serialize (); # must call fully qualified subs
  my $frozen = freeze( any data structure );
  any data structure = thaw( $frozen );</code></pre><h2>VERSION</h2>
<p>This documentation describes version 1.03.</p> <h2>DESCRIPTION</h2>
<pre>                  *** A note of CAUTION ***
 This module only functions if threading has been enabled when building
 Perl, or if the &quot;forks&quot; module has been installed on an unthreaded Perl.
                  *************************
</pre>
<p>The Thread::Serialize module is a library for centralizing the routines used to serialize data-structures between threads. Because of this central location, other modules such as Thread::Conveyor, Thread::Pool or Thread::Tie can benefit from the same optimilizations that may take place here in the future.</p> <h2>SUBROUTINES</h2>
<p>There are only two subroutines.</p> <h3>freeze</h3>
<pre> my $frozen = freeze( $scalar );
 my $frozen = freeze( @array );
</pre>
<p>The &quot;freeze&quot; subroutine takes all the parameters passed to it, freezes them and returns a frozen representation of what was given. The parameters can be scalar values or references to arrays or hashes. Use the thaw subroutine to obtain the original data-structure back.</p> <h3>thaw</h3>
<pre> my $scalar = thaw( $frozen );
 my @array = thaw( $frozen );
</pre>
<p>The &quot;thaw&quot; subroutine returns the data-structure that was frozen with a call to freeze. If called in a scalar context, only the first element of the data-structure that was passed, will be returned. Otherwise the entire data-structure will be returned.</p>
<p>It is up to the developer to make sure that single argument calls to freeze are always matched by scalar context calls to thaw.</p> <h2>REQUIRED MODULES</h2>
<pre> Storable (any)
 Test::More (0.88)
</pre> <h2>INSTALLATION</h2>
<p>This distribution contains two versions of the code: one maintenance version for versions of perl &lt; 5.014 (known as 'maint'), and the version currently in development (known as 'blead'). The standard build for your perl version is:</p>

<pre> perl Makefile.PL
 make
 make test
 make install
</pre>
<p>This will try to test and install the &quot;blead&quot; version of the code. If the Perl version does not support the &quot;blead&quot; version, then the running of the Makefile.PL will *fail*. In such a case, one can force the installing of the &quot;maint&quot; version of the code by doing:</p>

<pre> perl Makefile.PL maint
</pre>
<p>Alternately, if you want automatic selection behavior, you can set the AUTO_SELECT_MAINT_OR_BLEAD environment variable to a true value. On Unix-like systems like so:</p>

<pre> AUTO_SELECT_MAINT_OR_BLEAD=1 perl Makefile.PL
</pre>
<p>If your perl does not support the &quot;blead&quot; version of the code, then it will automatically install the &quot;maint&quot; version of the code.</p>
<p>Please note that any additional parameters will simply be passed on to the underlying Makefile.PL processing.</p> <h2>OPTIMIZATIONS</h2>
<p>To reduce memory and CPU usage, this module uses load. This causes subroutines only to be compiled in a thread when they are actually needed at the expense of more CPU when they need to be compiled. Simple benchmarks however revealed that the overhead of the compiling single routines is not much more (and sometimes a lot less) than the overhead of cloning a Perl interpreter with a lot of subroutines pre-loaded.</p>
<p>To reduce the number of modules and subroutines loaded, an external Perl interpreter is started to determine the Storable signature at compile time. In some situations this may cause a problem: please set the $Thread::Serialize::no_external_perl variable to a true value at compile time <b>before</b> loading Thread::Serialize if this causes a problem.</p>

<pre> BEGIN { $Thread::Serialize::no_external_perl= 1 }
 use Thread::Serialize;
</pre> <h2>KNOWN ISSUES</h2> <h3>Embedded Perls</h3>
<p>Philip Monsen reported that in the case of an embedded Perl interpreter (e.g. in a C program), the use of an external executor to determine the Storable signature, causes problems. This has been fixed by introducing the global variable $Thread::Serialize::no_external_perl (see OPTIMIZATIONS).</p> <h2>AUTHOR</h2>
<p>Elizabeth Mattijsen, &lt;liz@dijkmat.nl&gt;.</p>
<p>Maintained by LNATION, &lt;email@lnation.org&gt;</p>
<p>Please report bugs to &lt;email@lnation.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002, 2003, 2004, 2010, 2012 Elizabeth Mattijsen &lt;liz@dijkmat.nl&gt;. 2025 LNATION &lt;email@lnation.org&gt; All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>load, Thread::Conveyor, Thread::Pool, Thread::Tie.</p>

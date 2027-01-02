---
title: "Devel::Autoflush(3)"
name: "devel-autoflush"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-autoflush/"
description: "Devel::Autoflush – Set autoflush from the command line"
---

<p>Devel::Autoflush – Set autoflush from the command line</p> <h2>VERSION</h2>
<p>version 0.06</p> <h2>SYNOPSIS</h2>
<pre><code> perl -MDevel::Autoflush Makefile.PL</code></pre><h2>DESCRIPTION</h2>
<p>This module is a hack to set autoflush for STDOUT and STDERR from the command line or from &quot;PERL5OPT&quot; for code that needs it but doesn't have it.</p>
<p>This often happens when prompting:</p>

<pre>  # guess.pl
  print &quot;Guess a number: &quot;;
  my $n = &lt;STDIN&gt;;
</pre>
<p>As long as the output is going to a terminal, the prompt is flushed when STDIN is read. However, if the output is being piped, the print statement will not automatically be flushed, no prompt will be seen and the program will silently appear to hang while waiting for input. This might happen with 'tee':</p>

<pre>  $ perl guess.pl | tee capture.out
</pre>
<p>Use Devel::Autoflush to work around this:</p>

<pre>  $ perl -MDevel::Autoflush guess.pl | tee capture.out
</pre>
<p>Or set it in &quot;PERL5OPT&quot;:</p>

<pre>  $ export PERL5OPT=-MDevel::Autoflush
  $ perl guess.pl | tee capture.out
</pre>
<p>= SEE ALSO</p>
<dl> 
<dt>•</dt> 
<dd>CPANPLUS::Internals::Utils::Autoflush -- same idea but STDOUT only and <p>only available as part of the full CPANPLUS distribution</p> </dd>
</dl> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/dagolden/Devel-Autoflush/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/Devel-Autoflush&gt;</p>

<pre>  git clone https://github.com/dagolden/Devel-Autoflush.git
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

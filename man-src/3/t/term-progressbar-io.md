---
title: "Term::ProgressBar::IO(3)"
name: "term-progressbar-io"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term-progressbar-io/"
description: "Term::ProgressBar::IO – Display a progress bar while reading from a seekable filehandle"
---

<p>Term::ProgressBar::IO -- Display a progress bar while reading from a seekable filehandle</p> <h2>SYNOPSIS</h2>
<pre><code>  my $pb = Term::ProgressBar::IO-&gt;new($fh);
  while (&lt;$fh&gt;) {
      # do something
      $pb-&gt;update();
  }</code></pre><h2>DESCRIPTION</h2>
<p>Displays a progress bar using Term::ProgressBar which corresponds to reading from a filehandle.</p>
<p>This module inherits from Term::ProgressBar and has all of its options.</p> <h2>BUGS</h2>
<p>None known.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Create and return a new Term::ProgressBar::IO instance.</p>
<dl> 
<dt>ARGUMENTS</dt> 

</dl> <dl> 
<dt>count</dt> 
<dd>A valid filehandle or item count. IO::Uncompress filehandles are also properly handled.</dd> 
<dt>OTHER ARGUMENTS</dt> 
<dd>All other arguments are documented in Term::ProgressBar</dd>
</dl>  <h3>update</h3>
<p>Automatically update the progress bar based on the position of the filehandle given at construction time.</p>
<dl> 
<dt>ARGUMENTS</dt> 

</dl> <dl> 
<dt>so_far</dt> 
<dd>Current progress point; this defaults to the current position of the filehandle. [You probably don't actually want to ever give this.]</dd>
</dl>

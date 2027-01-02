---
title: "Term::ProgressBar::Quiet(3)"
name: "term-progressbar-quiet"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term-progressbar-quiet/"
description: "Term::ProgressBar::Quiet – Provide a progress meter if run interactively"
---

<p>Term::ProgressBar::Quiet – Provide a progress meter if run interactively</p> <h2>SYNOPSIS</h2>
<pre><code>  use Term::ProgressBar::Quiet;
  my @todo     = ( 'x' x 10 );
  my $progress = Term::ProgressBar::Quiet-&gt;new(
      { name =&gt; 'Todo', count =&gt; scalar(@todo), ETA =&gt; 'linear' } );
  my $i = 0;
  foreach my $todo (@todo) {
      # do something with $todo
      $progress-&gt;update( ++$i );
  }
  $progress-&gt;message('All done');</code></pre><h2>DESCRIPTION</h2>
<p>Term::ProgressBar is a wonderful module for showing progress bars on the terminal. This module acts very much like that module when it is run interactively. However, when it is not run interactively (for example, as a cron job) then it does not show the progress bar.</p> <h2>AUTHOR</h2>
<p>Leon Brocard, acme@astray.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007 Leon Brocard. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

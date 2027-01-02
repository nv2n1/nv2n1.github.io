---
title: "IO::Pager::Page(3)"
name: "io-pager-page"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-pager-page/"
description: "IO::Pager::Page – Emulate IO::Page, pipe STDOUT to a pager if STDOUT is a TTY"
---

<p>IO::Pager::Page – Emulate IO::Page, pipe STDOUT to a pager if STDOUT is a TTY</p> <h2>SYNOPSIS</h2>
<pre><code>Pipes STDOUT to a pager if STDOUT is a TTY</code></pre><h2>DESCRIPTION</h2>
<p>IO::Pager was designed to programmatically decide whether or not to point the STDOUT file handle into a pipe to program specified in the <i>PAGER</i> environment variable or one of a standard list of pagers.</p> <h2>USAGE</h2>
<pre>  BEGIN {
    use IO::Pager::Page;
    # use I::P::P first, just in case another module sends output to STDOUT
  }
  print&lt;&lt;HEREDOC;
  ...
  A bunch of text later
  HEREDOC
</pre>
<p>If you wish to forgo the potential for a <i>Broken Pipe</i> foible resulting from the user exiting the pager prematurely, load IO::Pager::Page like so:</p>

<pre>  use IO::Pager::Page hush=&gt;1;
</pre> <h2>SEE ALSO</h2>
<p>IO::Page, IO::Pager, IO::Pager::Unbuffered, IO::Pager::Buffered</p> <h2>AUTHOR</h2>
<p>Jerrad Pierce &lt;jpierce@cpan.org&gt;</p>
<p>Florent Angly &lt;florent.angly@gmail.com&gt;</p>
<p>This module inspired by Monte Mitzelfelt's IO::Page 0.02</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2003-2015 Jerrad Pierce</p>
<ul> <li>Thou shalt not claim ownership of unmodified materials.</li> <li>Thou shalt not claim whole ownership of modified materials.</li> <li>Thou shalt grant the indemnity of the provider of materials.</li> <li>Thou shalt use and dispense freely without other restrictions.</li>
</ul>
<p>Or, if you prefer:</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.0 or, at your option, any later version of Perl 5 you may have available.</p>

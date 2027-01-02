---
title: "IO::Pager::Unbuffered(3)"
name: "io-pager-unbuffered"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-pager-unbuffered/"
description: "IO::Pager::Unbuffered – Pipe output to PAGER if destination is a TTY"
---

<p>IO::Pager::Unbuffered – Pipe output to PAGER if destination is a TTY</p> <h2>SYNOPSIS</h2>
<pre><code>  use IO::Pager::Unbuffered;
  {
    local $STDOUT = IO::Pager::Unbuffered::open *STDOUT;
    print &lt;&lt;"  HEREDOC" ;
    ...
    A bunch of text later
    HEREDOC
  }
  {
    # You can also use scalar filehandles...
    my $token = IO::Pager::Unbuffered::open($FH) or warn($!);
    print $FH "No globs or barewords for us thanks!\n" while 1;
  }
  {
    # ...or an object interface
    my $token = new IO::Pager::Unbuffered;
    $token-&gt;print("OO shiny...\n") while 1;
  }</code></pre><h2>DESCRIPTION</h2>
<p>IO::Pager subclasses are designed to programmatically decide whether or not to pipe a filehandle's output to a program specified in <i>PAGER</i>; determined and set by IO::Pager at runtime if not yet defined.</p>
<p>See IO::Pager for method details.</p> <h2>METHODS</h2>
<p>All methods are inherited from IO::Pager; except for instantiation.</p> <h2>CAVEATS</h2>
<p>You probably want to do something with SIGPIPE eg;</p>

<pre>  eval {
    local $SIG{PIPE} = sub { die };
    local $STDOUT = IO::Pager::open(*STDOUT);
    while (1) {
      # Do something
    }
  }
  # Do something else
</pre> <h2>SEE ALSO</h2>
<p>IO::Pager, IO::Pager::Buffered, IO::Pager::Page,</p> <h2>AUTHOR</h2>
<p>Jerrad Pierce &lt;jpierce@cpan.org&gt;</p>
<p>Florent Angly &lt;florent.angly@gmail.com&gt;</p>
<p>This module was inspired by Monte Mitzelfelt's IO::Page 0.02</p>
<p>Significant proddage provided by Tye McQueen.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2003-2018 Jerrad Pierce</p>
<ul> <li>Thou shalt not claim ownership of unmodified materials.</li> <li>Thou shalt not claim whole ownership of modified materials.</li> <li>Thou shalt grant the indemnity of the provider of materials.</li> <li>Thou shalt use and dispense freely without other restrictions.</li>
</ul>
<p>Or, if you prefer:</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.0 or, at your option, any later version of Perl 5 you may have available.</p>

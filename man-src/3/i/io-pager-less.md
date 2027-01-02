---
title: "IO::Pager::less(3)"
name: "io-pager-less"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-pager-less/"
description: "IO::Pager::less – No pager? Pipe output to Perl-based pager a TTY"
---

<p>IO::Pager::less – No pager? Pipe output to Perl-based pager a TTY</p> <h2>SYNOPSIS</h2>
<pre><code>  {
    #Can be instantiated functionally or OO, same as other sub-classes.
    my $token = new IO::Pager::less;
    $token-&gt;print("Pure perl goodness...\n") while 1;
  }</code></pre><h2>DESCRIPTION</h2>
<p>IO::Pager::less is a simple, extensible, perl-based pager.</p>
<p>See IO::Pager for method details.</p> <h2>METHODS</h2>
<p>All methods are inherited from IO::Pager; except for instantiation and print.</p> <h2>SEE ALSO</h2>
<p>IO::Pager, Term::Pager, IO::Pager::Buffered, IO::Pager::Page,</p> <h2>AUTHOR</h2>
<p>Jerrad Pierce &lt;jpierce@cpan.org&gt;</p>
<p>Significant proddage provided by Tye McQueen.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2003-2018 Jerrad Pierce</p>
<ul> <li>Thou shalt not claim ownership of unmodified materials.</li> <li>Thou shalt not claim whole ownership of modified materials.</li> <li>Thou shalt grant the indemnity of the provider of materials.</li> <li>Thou shalt use and dispense freely without other restrictions.</li>
</ul>
<p>Or, if you prefer:</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.0 or, at your option, any later version of Perl 5 you may have available.</p>

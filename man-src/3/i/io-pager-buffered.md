---
title: "IO::Pager::Buffered(3)"
name: "io-pager-buffered"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-pager-buffered/"
description: "IO::Pager::Buffered – Pipe deferred output to PAGER if destination is a TTY"
---

<p>IO::Pager::Buffered – Pipe deferred output to PAGER if destination is a TTY</p> <h2>SYNOPSIS</h2>
<pre><code>  use IO::Pager::Buffered;
  {
    local $token = IO::Pager::Buffered::open local *STDOUT;
    print &lt;&lt;"  HEREDOC" ;
    ...
    A bunch of text later
    HEREDOC
  }
  {
    # You can also use scalar filehandles...
    my $token = IO::Pager::Buffered::open($FH) or warn($!);
    print $FH "No globs or barewords for us thanks!\n" while 1;
  }
  {
    # ...or an object interface
    my $token = new IO::Pager::Buffered;
    $token-&gt;print("OO shiny...\n") while 1;
  }</code></pre><h2>DESCRIPTION</h2>
<p>IO::Pager subclasses are designed to programmatically decide whether or not to pipe a filehandle's output to a program specified in <i>PAGER</i>; determined and set by IO::Pager at runtime if not yet defined.</p>
<p>This subclass buffers all output for display until execution returns to the parent scope or a manual flush occurs. If this is not what you want look at another subclass such as IO::Pager::Unbuffered. While probably not common, this may be useful in some cases, such as buffering all output to STDOUT while the process occurs so that warnings on STDERR are more visible, then displaying the less urgent output from STDOUT after. Or, alternately, letting output to STDOUT slide by and defer warnings for later perusal.</p> <h2>METHODS</h2>
<p>Class-specific method specifics below, others are inherited from IO::Pager.</p> <h3>open( [FILEHANDLE] )</h3>
<p>Instantiate a new IO::Pager to paginate FILEHANDLE if necessary. <i>Assign the return value to a scoped variable</i>. Output does not occur until the filehandle is flushed or closed.</p> <h3>new( [FILEHANDLE] )</h3>
<p>Almost identical to open, except that you will get an IO::Handle back if there's no TTY to allow for IO::Pager agnostic programming.</p> <h3>close( FILEHANDLE )</h3>
<p>Flushes the buffer to the pager and closes the filehandle for writing. Normally, when using a lexically or locally scoped variable to hold the token supplied by open, explicit calls to close are unnecessary. However, if you are using IO::Pager::Buffered with an unlocalized STDOUT or STDERR you close the filehandle to display the buffered content or wait for global garbage cleaning upon program termination.</p>
<p>Alternatively, you might prefer to use a non-core filehandle with IO::Pager, and call &quot;select&quot; in perlfunc to make it the default for output.</p> <h3>tell( FILEHANDLE )</h3>
<p>Returns the size of the buffer in bytes.</p> <h3>flush( FILEHANDLE )</h3>
<p>Immediately flushes the contents of the buffer.</p>
<p>If the last print did not end with a newline, the text from the preceding newline to the end of the buffer will be flushed but is unlikely to display until a newline is printed and flushed.</p> <h2>CAVEATS</h2>
<p>If you mix buffered and unbuffered operations the output order is unspecified, and will probably differ for a TTY vs. a file. See perlfunc.</p>
<p><i>$,</i> is used see perlvar.</p>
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
<p>IO::Pager, IO::Pager::Unbuffered, IO::Pager::Page,</p> <h2>AUTHOR</h2>
<p>Jerrad Pierce &lt;jpierce@cpan.org&gt;</p>
<p>Florent Angly &lt;florent.angly@gmail.com&gt;</p>
<p>This module was inspired by Monte Mitzelfelt's IO::Page 0.02</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2003-2018 Jerrad Pierce</p>
<ul> <li>Thou shalt not claim ownership of unmodified materials.</li> <li>Thou shalt not claim whole ownership of modified materials.</li> <li>Thou shalt grant the indemnity of the provider of materials.</li> <li>Thou shalt use and dispense freely without other restrictions.</li>
</ul>
<p>Or, if you prefer:</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.0 or, at your option, any later version of Perl 5 you may have available.</p>

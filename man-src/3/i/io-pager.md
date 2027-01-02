---
title: "IO::Pager(3)"
name: "io-pager"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-pager/"
description: "IO::Pager – Select a pager (possibly perl-based) & pipe it text if a TTY"
---

<p>IO::Pager – Select a pager (possibly perl-based) &amp; pipe it text if a TTY</p> <h2>SYNOPSIS</h2>
<pre><code>  # Select an appropriate pager and set the PAGER environment variable
  use IO::Pager;
  # TIMTOWTDI Object-oriented
  {
    # open()                           # Use all the defaults.
    my $object = new IO::Pager;
    # open FILEHANDLE                  # Unbuffered is default subclass
    my $object = new IO::Pager *STDOUT;
    # open FILEHANDLE,EXPR             # Specify subclass
    my $object = new IO::Pager *STDOUT,  'Unbuffered';
    # Direct subclass instantiation    # FH is optional
    use IO::Pager::Unbuffered;
    my $object = new IO::Pager::Unbuffered  *STDOUT;
    $object-&gt;print("OO shiny...\n") while 1;
    print "Some other text sent to STODUT, perhaps from a foreign routine."
    # $object passes out of scope and filehandle is automagically closed
  }
  # TIMTOWTDI Procedural
  {
    # open FILEHANDLE                    # Unbuffered is default subclass
    my $token = IO::Pager::open *STDOUT;
    # open FILEHANDLE,EXPR               # Specify subclass
    my $token = IO::Pager::open *STDOUT,  'Unbuffered';
    # open FILEHANDLE,MODE,EXPR          # En lieu of a separate binmode()
    my $token = IO::Pager::open *STDOUT, '|-:utf8', 'Unbuffered';
    print &lt;&lt;"  HEREDOC" ;
    ...
    A bunch of text later
    HEREDOC
    # $token passes out of scope and filehandle is automagically closed
  }
  {
    # You can also use scalar filehandles...
    my $token = IO::Pager::open(my $FH) or warn($!); XXX
    print $FH "No globs or barewords for us thanks!\n" while 1;
  }</code></pre><h2>DESCRIPTION</h2>
<p>IO::Pager can be used to locate an available pager and set the <i>PAGER</i> environment variable (see &quot;NOTES&quot;). It is also a factory for creating I/O objects such as IO::Pager::Buffered and IO::Pager::Unbuffered.</p>
<p>IO::Pager subclasses are designed to programmatically decide whether or not to pipe a filehandle's output to a program specified in <i>PAGER</i>. Subclasses may implement only the IO handle methods desired and inherit the remainder of those outlined below from IO::Pager. For anything else, YMMV. See the appropriate subclass for implementation specific details.</p> <h2>METHODS</h2> <h3>new( FILEHANDLE, [MODE], [SUBCLASS] )</h3>
<p>Almost identical to open, except that you will get an IO::Handle back if there's no TTY to allow for IO::Pager-agnostic programming.</p> <h3>open( FILEHANDLE, [MODE], [SUBCLASS] )</h3>
<p>Instantiate a new IO::Pager, which will paginate output sent to FILEHANDLE if interacting with a TTY.</p>
<p>Save the return value to check for errors, use as an object, or for implict close of OO handles when the variable passes out of scope.</p>
<dl> 
<dt>FILEHANDLE</dt> 
<dd>You may provide a glob or scalar. <p>Defaults to currently <b>select()</b>-ed <i>FILEHANDLE</i>.</p> </dd> 
<dt>SUBCLASS</dt> 
<dd>Specifies which variety of IO::Pager to create. This accepts fully qualified packages <i>IO::Pager::Buffered</i>, or simply the third portion of the package name <i>Buffered</i> for brevity. <p>Defaults to IO::Pager::Unbuffered.</p> <p>Returns false and sets <i>$!</i> on failure, same as perl's &quot;open&quot;.</p> </dd>
</dl> <h3>PID</h3>
<p>Call this method on the token returned by &quot;open&quot; to get the process identifier for the child process i.e; pager; if you need to perform some long term process management e.g; perl's &quot;waitpid&quot;</p>
<p>You can also access the PID by numifying the instantiation token like so:</p>

<pre>  my $child = $token+0;
</pre> <h3>close( FILEHANDLE )</h3>
<p>Explicitly close the filehandle, this stops any redirection of output on FILEHANDLE that may have been warranted.</p>
<p><i>This does not default to the current filehandle</i>.</p>
<p>Alternatively, you may rely upon the implicit close of lexical handles as they pass out of scope e.g;</p>

<pre>  {
     IO::Pager::open local *RIBBIT;
     print RIBBIT &quot;No toad sexing allowed&quot;;
     ...
  }
  #The filehandle is closed to additional output
  {
     my $token = new IO::Pager::Buffered;
     $token-&gt;print(&quot;I like trains&quot;);
     ...
  }
  #The string &quot;I like trains&quot; is flushed to the pager, and the handle closed
</pre> <h3>binmode( FILEHANDLE, [LAYER] )</h3>
<p>Used to set the I/O layer a.k.a. discipline of a filehandle, such as ':utf8' for UTF-8 encoding.</p>
<p><i>:LOG([&gt;&gt;FILE])</i></p>
<p>IO::Pager implements a pseudo-IO-layer for capturing output and sending it to a file, similar to <b><a href="/docs/linux/man/1-tee/">tee</a></b>(1). Although it is limited to one file, this feature is pure-perl and adds no dependencies.</p>
<p>You may indicate what file to store in parentheses, otherwise the default is &quot;$$.log&quot;. You may also use an implicit (no indicator) or explicit (<i>&gt;</i>) indicator to overwrite an existing file, or an explicit (<i>&gt;&gt;</i>) for appending to a log file. For example:</p>

<pre>    binmode(*STDOUT, ':LOG(clobber.log)');
    ...
    $STDOUT-&gt;binmode(':LOG(&gt;&gt;noclobber.log)');
</pre>
<p>For full tee-style support, use PerlIO::Util like so:</p>

<pre>    binmode(*STDOUT, &quot;:tee(TH)&quot;);
    #OR
    $STDOUT-&gt;binmode(':tee(TH)');
</pre> <h3>eof( FILEHANDLE )</h3>
<p>Used in the eval-until-eof idiom below, <i>IO::Pager</i> will handle broken pipes from deceased children for you in one of two ways. If <i></i><i>$ENV</i><i>{IP_EOF}</i> is false then program flow will pass out of the loop on <i>SIGPIPE</i>, this is the default. If the variable is true, then the program continues running with output for the previously paged filehandle directed to the <i>STDOUT</i> stream; more accurately, the filehandle is reopened to file descriptor 1.</p>

<pre>  use IO::Pager::Page; #or whichever you prefer;
  ...
  eval{
    say &quot;Producing prodigious portions of product&quot;;
    ...
  } until( eof(*STDOUT) );
  print &quot;Cleaning up after our child before terminating.&quot;
</pre>
<p>If using <b>eof()</b> with less, especially when IP_EOF is set, you may want to use the <i>--no-init</i> option by setting <i></i><i>$ENV</i><i>{IP_EOF}='X'</i> to prevent the paged output from being erased when the pager exits.</p> <h3>fileno( FILEHANDLE )</h3>
<p>Return the filehandle number of the write-only pipe to the pager.</p> <h3>print( FILEHANDLE LIST )</h3>
<p><b>print()</b> to the filehandle.</p> <h3>printf( FILEHANDLE FORMAT, LIST )</h3>
<p><b>printf()</b> to the filehandle.</p> <h3>syswrite( FILEHANDLE, SCALAR, [LENGTH], [OFFSET] )</h3>
<p><b>syswrite()</b> to the filehandle.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>IP_EOF</dt> 
<dd>Controls IO:Pager behavior when &quot;eof&quot; is used.</dd> 
<dt>PAGER</dt> 
<dd>The location of the default pager.</dd> 
<dt>PATH</dt> 
<dd>If the location in PAGER is not absolute, PATH may be searched. <p>See &quot;NOTES&quot; for more information.</p> </dd>
</dl> <h2>FILES</h2>
<p>IO::Pager may fall back to these binaries in order if <i>PAGER</i> is not executable.</p>
<dl> 
<dt>/etc/alternatives/pager</dt> 
 
<dt>/usr/local/bin/less</dt> 
 
<dt>/usr/bin/less</dt> 
 
<dt>IO::Pager::Perl as &quot;tp&quot; via IO::Pager::less</dt> 
 
<dt>/usr/bin/more</dt> 

</dl>
<p>See &quot;NOTES&quot; for more information.</p> <h2>NOTES</h2>
<p>The algorithm for determining which pager to use is as follows:</p>
<dl> 
<dt>1. Defer to <i>PAGER</i></dt> 
<dd>If the <i>PAGER</i> environment variable is set, use the pager it identifies, unless this pager is not available.</dd> 
<dt>2. Usual suspects</dt> 
<dd>Try the standard, hardcoded paths in &quot;FILES&quot;.</dd> 
<dt>3. File::Which</dt> 
<dd>If File::Which is available, use the first pager possible amongst &quot;less&quot;, &quot;most&quot;, &quot;w3m&quot;, &quot;lv&quot;, &quot;pg&quot; and more.</dd> 
<dt>4. Term::Pager via IO::Pager::Perl</dt> 
<dd>You may also set $ENV{PAGER} to Term::Pager to select this extensible, pure perl pager for display.</dd> 
<dt>5. more</dt> 
<dd>Set <i>PAGER</i> to &quot;more&quot;, and cross our fingers.</dd>
</dl>
<p>Steps 1, 3 and 5 rely upon the <i>PATH</i> environment variable.</p> <h2>CAVEATS</h2>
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
<p>IO::Pager::Buffered, IO::Pager::Unbuffered, I::Pager::Perl, IO::Pager::Page, IO::Page, Meta::Tool::Less</p> <h2>AUTHOR</h2>
<p>Jerrad Pierce &lt;jpierce@cpan.org&gt;</p>
<p>Florent Angly &lt;florent.angly@gmail.com&gt;</p>
<p>This module was inspired by Monte Mitzelfelt's IO::Page 0.02</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2003-2020 Jerrad Pierce</p>
<ul> <li>Thou shalt not claim ownership of unmodified materials.</li> <li>Thou shalt not claim whole ownership of modified materials.</li> <li>Thou shalt grant the indemnity of the provider of materials.</li> <li>Thou shalt use and dispense freely without other restrictions.</li>
</ul>
<p>Or, if you prefer:</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.0 or, at your option, any later version of Perl 5 you may have available.</p>

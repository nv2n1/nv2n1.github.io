---
title: "Capture::Tiny(3)"
name: "capture-tiny"
section: "3"
letter: "c"
url: "/docs/linux/man/3-capture-tiny/"
description: "Capture::Tiny – Capture STDOUT and STDERR from Perl, XS or external programs"
---

<p>Capture::Tiny – Capture STDOUT and STDERR from Perl, XS or external programs</p> <h2>VERSION</h2>
<p>version 0.50</p> <h2>SYNOPSIS</h2>
<pre><code>  use Capture::Tiny ':all';
  # capture from external command
  ($stdout, $stderr, $exit) = capture {
    system( $cmd, @args );
  };
  # capture from arbitrary code (Perl or external)
  ($stdout, $stderr, @result) = capture {
    # your code here
  };
  # capture partial or merged output
  $stdout = capture_stdout { ... };
  $stderr = capture_stderr { ... };
  $merged = capture_merged { ... };
  # tee output
  ($stdout, $stderr) = tee {
    # your code here
  };
  $stdout = tee_stdout { ... };
  $stderr = tee_stderr { ... };
  $merged = tee_merged { ... };</code></pre><h2>DESCRIPTION</h2>
<p>Capture::Tiny provides a simple, portable way to capture almost anything sent to STDOUT or STDERR, regardless of whether it comes from Perl, from XS code or from an external program. Optionally, output can be teed so that it is captured while being passed through to the original filehandles. Yes, it even works on Windows (usually). Stop guessing which of a dozen capturing modules to use in any particular situation and just use this one.</p> <h2>USAGE</h2>
<p>The following functions are available. None are exported by default.</p> <h3>capture</h3>
<pre>  ($stdout, $stderr, @result) = capture \&amp;code;
  $stdout = capture \&amp;code;
</pre>
<p>The &quot;capture&quot; function takes a code reference and returns what is sent to STDOUT and STDERR as well as any return values from the code reference. In scalar context, it returns only STDOUT. If no output was received for a filehandle, it returns an empty string for that filehandle. Regardless of calling context, all output is captured -- nothing is passed to the existing filehandles.</p>
<p>It is prototyped to take a subroutine reference as an argument. Thus, it can be called in block form:</p>

<pre>  ($stdout, $stderr) = capture {
    # your code here ...
  };
</pre>
<p>Note that the coderef is evaluated in list context. If you wish to force scalar context on the return value, you must use the &quot;scalar&quot; keyword.</p>

<pre>  ($stdout, $stderr, $count) = capture {
    my @list = qw/one two three/;
    return scalar @list; # $count will be 3
  };
</pre>
<p>Also note that within the coderef, the @_ variable will be empty. So don't use arguments from a surrounding subroutine without copying them to an array first:</p>

<pre>  sub wont_work {
    my ($stdout, $stderr) = capture { do_stuff( @_ ) };    # WRONG
    ...
  }
  sub will_work {
    my @args = @_;
    my ($stdout, $stderr) = capture { do_stuff( @args ) }; # RIGHT
    ...
  }
</pre>
<p>Captures are normally done to an anonymous temporary filehandle. To capture via a named file (e.g. to externally monitor a long-running capture), provide custom filehandles as a trailing list of option pairs:</p>

<pre>  my $out_fh = IO::File-&gt;new(&quot;out.txt&quot;, &quot;w+&quot;);
  my $err_fh = IO::File-&gt;new(&quot;err.txt&quot;, &quot;w+&quot;);
  capture { ... } stdout =&gt; $out_fh, stderr =&gt; $err_fh;
</pre>
<p>The filehandles must be read/write and seekable. Modifying the files or filehandles during a capture operation will give unpredictable results. Existing IO layers on them may be changed by the capture.</p>
<p>When called in void context, &quot;capture&quot; saves memory and time by not reading back from the capture handles.</p> <h3>capture_stdout</h3>
<pre>  ($stdout, @result) = capture_stdout \&amp;code;
  $stdout = capture_stdout \&amp;code;
</pre>
<p>The &quot;capture_stdout&quot; function works just like &quot;capture&quot; except only STDOUT is captured. STDERR is not captured.</p> <h3>capture_stderr</h3>
<pre>  ($stderr, @result) = capture_stderr \&amp;code;
  $stderr = capture_stderr \&amp;code;
</pre>
<p>The &quot;capture_stderr&quot; function works just like &quot;capture&quot; except only STDERR is captured. STDOUT is not captured.</p> <h3>capture_merged</h3>
<pre>  ($merged, @result) = capture_merged \&amp;code;
  $merged = capture_merged \&amp;code;
</pre>
<p>The &quot;capture_merged&quot; function works just like &quot;capture&quot; except STDOUT and STDERR are merged. (Technically, STDERR is redirected to the same capturing handle as STDOUT before executing the function.)</p>
<p>Caution: STDOUT and STDERR output in the merged result are not guaranteed to be properly ordered due to buffering.</p> <h3>tee</h3>
<pre>  ($stdout, $stderr, @result) = tee \&amp;code;
  $stdout = tee \&amp;code;
</pre>
<p>The &quot;tee&quot; function works just like &quot;capture&quot;, except that output is captured as well as passed on to the original STDOUT and STDERR.</p>
<p>When called in void context, &quot;tee&quot; saves memory and time by not reading back from the capture handles, except when the original STDOUT or STDERR were tied or opened to a scalar handle.</p> <h3>tee_stdout</h3>
<pre>  ($stdout, @result) = tee_stdout \&amp;code;
  $stdout = tee_stdout \&amp;code;
</pre>
<p>The &quot;tee_stdout&quot; function works just like &quot;tee&quot; except only STDOUT is teed. STDERR is not teed (output goes to STDERR as usual).</p> <h3>tee_stderr</h3>
<pre>  ($stderr, @result) = tee_stderr \&amp;code;
  $stderr = tee_stderr \&amp;code;
</pre>
<p>The &quot;tee_stderr&quot; function works just like &quot;tee&quot; except only STDERR is teed. STDOUT is not teed (output goes to STDOUT as usual).</p> <h3>tee_merged</h3>
<pre>  ($merged, @result) = tee_merged \&amp;code;
  $merged = tee_merged \&amp;code;
</pre>
<p>The &quot;tee_merged&quot; function works just like &quot;capture_merged&quot; except that output is captured as well as passed on to STDOUT.</p>
<p>Caution: STDOUT and STDERR output in the merged result are not guaranteed to be properly ordered due to buffering.</p> <h2>LIMITATIONS</h2> <h3>Portability</h3>
<p>Portability is a goal, not a guarantee. &quot;tee&quot; requires fork, except on Windows where &quot;system(1, @cmd)&quot; is used instead. Not tested on any particularly esoteric platforms yet. See the CPAN Testers Matrix &lt;http://matrix.cpantesters.org/?dist=Capture-Tiny&gt; for test result by platform.</p> <h3>PerlIO layers</h3>
<p>Capture::Tiny does its best to preserve PerlIO layers such as ':utf8' or ':crlf' when capturing (only for Perl 5.8.1+) . Layers should be applied to STDOUT or STDERR <i>before</i> the call to &quot;capture&quot; or &quot;tee&quot;. This may not work for tied filehandles (see below).</p> <h3>Modifying filehandles before capturing</h3>
<p>Generally speaking, you should do little or no manipulation of the standard IO filehandles prior to using Capture::Tiny. In particular, closing, reopening, localizing or tying standard filehandles prior to capture may cause a variety of unexpected, undesirable and/or unreliable behaviors, as described below. Capture::Tiny does its best to compensate for these situations, but the results may not be what you desire.</p>
<p><i>Closed filehandles</i></p>
<p>Capture::Tiny will work even if STDIN, STDOUT or STDERR have been previously closed. However, since they will be reopened to capture or tee output, any code within the captured block that depends on finding them closed will, of course, not find them to be closed. If they started closed, Capture::Tiny will close them again when the capture block finishes.</p>
<p>Note that this reopening will happen even for STDIN or a filehandle not being captured to ensure that the filehandle used for capture is not opened to file descriptor 0, as this causes problems on various platforms.</p>
<p>Prior to Perl 5.12, closed STDIN combined with PERL_UNICODE=D leaks filehandles and also breaks <b>tee()</b> for undiagnosed reasons. So don't do that.</p>
<p><i>Localized filehandles</i></p>
<p>If code localizes any of Perl's standard filehandles before capturing, the capture will affect the localized filehandles and not the original ones. External system calls are not affected by localizing a filehandle in Perl and will continue to send output to the original filehandles (which will thus not be captured).</p>
<p><i>Scalar filehandles</i></p>
<p>If STDOUT or STDERR are reopened to scalar filehandles prior to the call to &quot;capture&quot; or &quot;tee&quot;, then Capture::Tiny will override the output filehandle for the duration of the &quot;capture&quot; or &quot;tee&quot; call and then, for &quot;tee&quot;, send captured output to the output filehandle after the capture is complete. (Requires Perl 5.8)</p>
<p>Capture::Tiny attempts to preserve the semantics of STDIN opened to a scalar reference, but note that external processes will not be able to read from such a handle. Capture::Tiny tries to ensure that external processes will read from the null device instead, but this is not guaranteed.</p>
<p><i>Tied output filehandles</i></p>
<p>If STDOUT or STDERR are tied prior to the call to &quot;capture&quot; or &quot;tee&quot;, then Capture::Tiny will attempt to override the tie for the duration of the &quot;capture&quot; or &quot;tee&quot; call and then send captured output to the tied filehandle after the capture is complete. (Requires Perl 5.8)</p>
<p>Capture::Tiny may not succeed resending UTF-8 encoded data to a tied STDOUT or STDERR filehandle. Characters may appear as bytes. If the tied filehandle is based on Tie::StdHandle, then Capture::Tiny will attempt to determine appropriate layers like &quot;:utf8&quot; from the underlying filehandle and do the right thing.</p>
<p><i>Tied input filehandle</i></p>
<p>Capture::Tiny attempts to preserve the semantics of tied STDIN, but this requires Perl 5.8 and is not entirely predictable. External processes will not be able to read from such a handle.</p>
<p>Unless having STDIN tied is crucial, it may be safest to localize STDIN when capturing:</p>

<pre>  my ($out, $err) = do { local *STDIN; capture { ... } };
</pre> <h3>Modifying filehandles during a capture</h3>
<p>Attempting to modify STDIN, STDOUT or STDERR <i>during</i> &quot;capture&quot; or &quot;tee&quot; is almost certainly going to cause problems. Don't do that.</p>
<p><i>Forking inside a capture</i></p>
<p>Forks aren't portable. The behavior of filehandles during a fork is even less so. If Capture::Tiny detects that a fork has occurred within a capture, it will shortcut in the child process and return empty strings for captures. Other problems may occur in the child or parent, as well. Forking in a capture block is not recommended.</p>
<p><i>Using threads</i></p>
<p>Filehandles are global. Mixing up I/O and captures in different threads without coordination is going to cause problems. Besides, threads are officially discouraged.</p>
<p><i>Dropping privileges during a capture</i></p>
<p>If you drop privileges during a capture, temporary files created to facilitate the capture may not be cleaned up afterwards.</p> <h3>No support for Perl 5.8.0</h3>
<p>It's just too buggy when it comes to layers and UTF-8. Perl 5.8.1 or later is recommended.</p> <h3>Limited support for Perl 5.6</h3>
<p>Perl 5.6 predates PerlIO. UTF-8 data may not be captured correctly.</p> <h2>ENVIRONMENT</h2> <h3>PERL_CAPTURE_TINY_TIMEOUT</h3>
<p>Capture::Tiny uses subprocesses internally for &quot;tee&quot;. By default, Capture::Tiny will timeout with an error if such subprocesses are not ready to receive data within 30 seconds (or whatever is the value of $Capture::Tiny::TIMEOUT). An alternate timeout may be specified by setting the &quot;PERL_CAPTURE_TINY_TIMEOUT&quot; environment variable. Setting it to zero will disable timeouts. <b>NOTE</b>, this does not timeout the code reference being captured -- this only prevents Capture::Tiny itself from hanging your process waiting for its child processes to be ready to proceed.</p> <h2>SEE ALSO</h2>
<p>This module was inspired by IO::CaptureOutput, which provides similar functionality without the ability to tee output and with more complicated code and API. IO::CaptureOutput does not handle layers or most of the unusual cases described in the &quot;LIMITATIONS&quot; section and I no longer recommend it.</p>
<p>There are many other CPAN modules that provide some sort of output capture, albeit with various limitations that make them appropriate only in particular circumstances. I'm probably missing some. The long list is provided to show why I felt Capture::Tiny was necessary.</p>
<ul> <li>IO::Capture</li> <li>IO::Capture::Extended</li> <li>IO::CaptureOutput</li> <li>IPC::Capture</li> <li>IPC::Cmd</li> <li>IPC::Open2</li> <li>IPC::Open3</li> <li>IPC::Open3::Simple</li> <li>IPC::Open3::Utils</li> <li>IPC::Run</li> <li>IPC::Run::SafeHandles</li> <li>IPC::Run::Simple</li> <li>IPC::Run3</li> <li>IPC::System::Simple</li> <li>Tee</li> <li>IO::Tee</li> <li>File::Tee</li> <li>Filter::Handle</li> <li>Tie::STDERR</li> <li>Tie::STDOUT</li> <li>Test::Output</li>
</ul> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/dagolden/Capture-Tiny/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/Capture-Tiny&gt;</p>

<pre>  git clone https://github.com/dagolden/Capture-Tiny.git
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Dagfinn Ilmari Mannsåker &lt;ilmari@ilmari.org&gt;</li> <li>David E. Wheeler &lt;david@justatheory.com&gt;</li> <li>Ed Sabol &lt;esabol@users.noreply.github.com&gt;</li> <li>fecundf &lt;not.com+github@gmail.com&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Mohammad S Anwar &lt;mohammad.anwar@yahoo.com&gt;</li> <li>Peter Rabbitson &lt;ribasushi@cpan.org&gt;</li> <li>Sven Kirmess &lt;sven.kirmess@kzone.ch&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2009 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

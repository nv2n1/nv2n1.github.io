---
title: "IO::Pty::Easy(3)"
name: "io-pty-easy"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-pty-easy/"
description: "IO::Pty::Easy – Easy interface to IO::Pty"
---

<p>IO::Pty::Easy – Easy interface to IO::Pty</p> <h2>VERSION</h2>
<p>version 0.10</p> <h2>SYNOPSIS</h2>
<pre><code>    use IO::Pty::Easy;
    my $pty = IO::Pty::Easy-&gt;new;
    $pty-&gt;spawn("nethack");
    while ($pty-&gt;is_active) {
        my $input = # read a key here...
        $input = 'Elbereth' if $input eq "\ce";
        my $chars = $pty-&gt;write($input, 0);
        last if defined($chars) &amp;&amp; $chars == 0;
        my $output = $pty-&gt;read(0);
        last if defined($output) &amp;&amp; $output eq '';
        $output =~ s/Elbereth/\e[35mElbereth\e[m/;
        print $output;
    }
    $pty-&gt;close;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;IO::Pty::Easy&quot; provides an interface to IO::Pty which hides most of the ugly details of handling ptys, wrapping them instead in simple spawn/read/write commands.</p>
<p>&quot;IO::Pty::Easy&quot; uses IO::Pty internally, so it inherits all of the portability restrictions from that module.</p> <h2>METHODS</h2> <h3>new(%params)</h3>
<p>The &quot;new&quot; constructor initializes the pty and returns a new &quot;IO::Pty::Easy&quot; object. The constructor recognizes these parameters:</p>
<dl> 
<dt>handle_pty_size</dt> 
<dd>A boolean option which determines whether or not changes in the size of the user's terminal should be propageted to the pty object. Defaults to true.</dd> 
<dt>def_max_read_chars</dt> 
<dd>The maximum number of characters returned by a &quot;read()&quot; call. This can be overridden in the &quot;read()&quot; argument list. Defaults to 8192.</dd> 
<dt>raw</dt> 
<dd>A boolean option which determines whether or not to call &quot;<b>set_raw()</b>&quot; in IO::Pty after &quot;spawn()&quot;. Defaults to true.</dd>
</dl> <h3>spawn(@argv)</h3>
<p>Fork a new subprocess, with stdin/stdout/stderr tied to the pty.</p>
<p>The argument list is passed directly to &quot;system()&quot;.</p>
<p>Dies on failure.</p> <h3>read($timeout, $length)</h3>
<p>Read data from the process running on the pty.</p>
<p>&quot;read()&quot; takes two optional arguments: the first is the number of seconds (possibly fractional) to block for data (defaults to blocking forever, 0 means completely non-blocking), and the second is the maximum number of bytes to read (defaults to the value of &quot;def_max_read_chars&quot;, usually 8192). The requirement for a maximum returned string length is a limitation imposed by the use of &quot;sysread()&quot;, which we use internally.</p>
<p>Returns &quot;undef&quot; on timeout, the empty string on EOF, or a string of at least one character on success (this is consistent with &quot;sysread()&quot; and Term::ReadKey).</p> <h3>write($buf, $timeout)</h3>
<p>Writes a string to the pty.</p>
<p>The first argument is the string to write, which is followed by one optional argument, the number of seconds (possibly fractional) to block for, taking the same values as &quot;read()&quot;.</p>
<p>Returns undef on timeout, 0 on failure to write, or the number of bytes actually written on success (this may be less than the number of bytes requested; this should be checked for).</p> <h3>is_active</h3>
<p>Returns whether or not a subprocess is currently running on the pty.</p> <h3>kill($sig, $non_blocking)</h3>
<p>Sends a signal to the process currently running on the pty (if any). Optionally blocks until the process dies.</p>
<p>&quot;kill()&quot; takes two optional arguments. The first is the signal to send, in any format that the perl &quot;kill()&quot; command recognizes (defaulting to &quot;TERM&quot;). The second is a boolean argument, where false means to block until the process dies, and true means to just send the signal and return.</p>
<p>Returns 1 if a process was actually signaled, and 0 otherwise.</p> <h3>close</h3>
<p>Kills any subprocesses and closes the pty. No other operations are valid after this call.</p> <h3>handle_pty_size</h3>
<p>Read/write accessor for the &quot;handle_pty_size&quot; option documented in the constructor options.</p> <h3>def_max_read_chars</h3>
<p>Read/write accessor for the &quot;def_max_read_chars&quot; option documented in the constructor options.</p> <h3>pid</h3>
<p>Returns the pid of the process currently running in the pty, or undef if no process is running.</p> <h2>BUGS</h2>
<p>No known bugs.</p>
<p>Please report any bugs through RT: email &quot;bug-io-pty-easy at rt.cpan.org&quot;, or browse to &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=IO-Pty-Easy&gt;.</p> <h2>SEE ALSO</h2>
<p>IO::Pty</p>
<p>(This module is based heavily on the <i>try</i> script bundled with IO::Pty.)</p>
<p>Expect</p>
<p>IO::Pty::HalfDuplex</p> <h2>SUPPORT</h2>
<p>You can find this documentation for this module with the perldoc command.</p>

<pre>    perldoc IO::Pty::Easy
</pre>
<p>You can also look for information at:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/IO-Pty-Easy&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/IO-Pty-Easy&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=IO-Pty-Easy&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/IO-Pty-Easy&gt;</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Jesse Luehrs &lt;doy at tozt dot net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Jesse Luehrs.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

---
title: "IO::Interactive(3)"
name: "io-interactive"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-interactive/"
description: "IO::Interactive – Utilities for interactive I/O"
---

<p>IO::Interactive – Utilities for interactive I/O</p> <h2>VERSION</h2>
<p>This document describes IO::Interactive version 1.02</p> <h2>SYNOPSIS</h2>
<pre><code>    use IO::Interactive qw(is_interactive interactive busy);
    if ( is_interactive() ) {
        print "Running interactively\n";
    }
    # or...
    print {interactive} "Running interactively\n";
    $fh = busy {
        do_noninteractive_stuff();
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides three utility subroutines that make it easier to develop interactive applications.</p>
<p>The &quot;ARGV&quot; filehandle, the one that &quot;&lt;&gt;&quot; or an empty readline() uses, has various magic associated with it. It's not actually opened until you try to read from it. Checking &quot;-t ARGV&quot; before you've tried to read from it might give you the wrong answer. Not only that, you might not read from &quot;ARGV&quot;. If the value in @ARGV is the magic filename &quot;-&quot; (a convention to mean the standard filehandle for input or output), &quot;ARGV&quot; might actually be &quot;STDIN&quot;. You don't want to think about all of this. This module is discussed in <i>Perl Best Practices</i> on page 218. Also see the &quot;ARGV&quot; entry in perlvar and the &quot;readline&quot; entry in perlfunc.</p>
<dl> 
<dt>is_interactive()</dt> 
<dd>This subroutine returns true if *ARGV and the currently selected filehandle (usually *STDOUT) are connected to the terminal. The test is considerably more sophisticated than:  <pre>    -t *ARGV &amp;&amp; -t *STDOUT
    </pre> <p>as it takes into account the magic behaviour of *ARGV.</p> <p>You can also pass &quot;is_interactive&quot; a writable filehandle, in which case it requires that filehandle be connected to a terminal (instead of the currently selected). The usual suspect here is *STDERR:</p>  <pre>    if ( is_interactive(*STDERR) ) {
        carp $warning;
    }
    </pre> <p>Note that &quot;is_interactive&quot; may return true in a Windows Scheduled Task. See Github #6 (https://github.com/briandfoy/io-interactive/issues/6).</p> </dd> 
<dt>interactive()</dt> 
<dd>This subroutine returns *STDOUT if &quot;is_interactive&quot; is true. If is_interactive() is false, &quot;interactive&quot; returns a filehandle that does not print. <p>This makes it easy to create applications that print out only when the application is interactive:</p>  <pre>    print {interactive} &quot;Please enter a value: &quot;;
    my $value = &lt;&gt;;
    </pre> <p>You can also pass &quot;interactive&quot; a writable filehandle, in which case it writes to that filehandle if it is connected to a terminal (instead of writing to *STDOUT). Once again, the usual suspect is *STDERR:</p>  <pre>    print {interactive(*STDERR)} $warning;
    </pre> </dd> 
<dt>&quot;busy {...}&quot;</dt> 
<dd>This subroutine takes a block as its single argument and executes that block. Whilst the block is executed, *ARGV is temporarily replaced by a closed filehandle. That is, no input from *ARGV is possible in a &quot;busy&quot; block. Furthermore, any attempts to send input into the &quot;busy&quot; block through *ARGV is intercepted and a warning message is printed to *STDERR. The &quot;busy&quot; call returns a filehandle that contains the intercepted input. <p>A &quot;busy&quot; block is therefore useful to prevent attempts at input when the program is busy at some non-interactive task.</p> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Unknown subroutine (%s) requested</dt> 
<dd>This module only exports the three subroutines described above. You asked for something else. Maybe you misspelled the subroutine you wanted.</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>IO::Interactive requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>This module requires the openhandle() subroutine from the Scalar::Util module.</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to Github &lt;https://github.com/briandfoy/io-interactive/issues&gt;.</p> <h2>SOURCE AVAILABILITY</h2>
<p>This code is in GitHub:</p>

<pre>        https://github.com/briandfoy/io-interactive
</pre> <h2>AUTHOR</h2>
<p>Damian Conway &quot;&lt;DCONWAY@cpan.org&gt;&quot;</p>
<p>Currently maintained by brian d foy &quot;&lt;briandfoy@pobox.com&gt;&quot;.</p>
<p>1.01 patch DMUEY &quot;dmuey@cpan.org&quot;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright © 2005-2021, Damian Conway &quot;&lt;DCONWAY@cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>

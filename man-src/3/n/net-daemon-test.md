---
title: "Net::Daemon::Test(3)"
name: "net-daemon-test"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-daemon-test/"
description: "Net::Daemon::Test – support functions for testing Net::Daemon servers"
---

<p>Net::Daemon::Test – support functions for testing Net::Daemon servers</p> <h2>SYNOPSIS</h2>
<pre><code>    # This is the server, stored in the file "servertask".
    #
    # Create a subclass of Net::Daemon::Test, which in turn is
    # a subclass of Net::Daemon
    use Net::Daemon::Test ();
    package MyDaemon;
    our @ISA = qw(Net::Daemon::Test);
    sub Run {
        # Overwrite this and other methods, as you like.
    }
    my $self = Net::Daemon-&gt;new(\%attr, \@options);
    eval { $self-&gt;Bind() };
    if ($@) {
        die "Server cannot bind: $!";
    }
    eval { $self-&gt;Run() };
    if ($@) {
        die "Unexpected server termination: $@";
    }
    # This is the client, the real test script, note we call the
    # "servertask" file below:
    #
    # Call the Child method to spawn a child. Don't forget to use
    # the timeout option.
    use Net::Daemon::Test ();
    my($handle, $port) = eval {
        Net::Daemon::Test-&gt;Child(5, # Number of subtests
                                 'servertask', '--timeout', '20')
    };
    if ($@) {
        print "not ok 1 $@\n";
        exit 0;
    }
    print "ok 1\n";
    # Real tests following here
    ...
    # Terminate the server
    $handle-&gt;Terminate();</code></pre><h2>DESCRIPTION</h2>
<p>This module is a frame for creating test scripts of Net::Daemon based server packages, preferably using Test::Harness, but that's your choice.</p>
<p>A test consists of two parts: The client part and the server part. The test is executed by the child part which invokes the server part, by spawning a child process and invoking an external Perl script. (Of course we wouldn't need this external file with <b>fork()</b>, but that's the best possibility to make the test scripts portable to Windows without requiring threads in the test script.)</p>
<p>The server part is a usual Net::Daemon application, for example a script like dbiproxy. The only difference is that it derives from Net::Daemon::Test and not from Net::Daemon, the main difference is that the <b>Bind</b> method attempts to allocate a port automatically. Once a port is allocated, the number is stored in the file &quot;ndtest.prt&quot;.</p>
<p>After spawning the server process, the child will wait ten seconds (hopefully sufficient) for the creation of ndtest.prt.</p> <h2>AVAILABLE METHODS</h2> <h3>Server part</h3>
<dl> 
<dt>Options</dt> 
<dd>Adds an option <b>--timeout</b> to Net::Daemon: The server's Run method will die after at most 20 seconds.</dd> 
<dt>Bind</dt> 
<dd>(Instance method) This is mainly the default Bind method, but it attempts to find and allocate a free port in two ways: First of all, it tries to call Bind with port 0, most systems will automatically choose a port in that case. If that seems to fail, ports 30000-30049 are tried. We hope, one of these will succeed. :-)</dd> 
<dt>Run</dt> 
<dd>(Instance method) Overwrites the Net::Daemon's method by adding a timeout.</dd>
</dl>
<p>sub Run ($) { <br/> my $self = shift; <br/> $self-&gt;<b>Run()</b>; }</p> <h3>Client part</h3>
<dl> 
<dt>Child</dt> 
<dd>(Class method) Attempts to spawn a server process. The server process is expected to create the file 'ndtest.prt' with the port number. <p>The method returns a process handle and a port number. The process handle offers a method <b>Terminate</b> that may later be used to stop the server process.</p> </dd>
</dl> <h2>AUTHOR AND COPYRIGHT</h2>
<pre>  Net::Daemon is Copyright (C) 1998, Jochen Wiedmann
                                     Am Eisteich 9
                                     72555 Metzingen
                                     Germany
                                     Phone: +49 7123 14887
                                     Email: joe@ispsoft.de
  All rights reserved.
</pre>
<p>You may distribute under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p><b>Net::Daemon</b>(3), <b>Test::Harness</b>(3)</p>

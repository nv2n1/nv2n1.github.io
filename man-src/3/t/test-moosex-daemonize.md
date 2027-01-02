---
title: "Test::MooseX::Daemonize(3)"
name: "test-moosex-daemonize"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-moosex-daemonize/"
description: "Test::MooseX::Daemonize – Tool to help test MooseX::Daemonize applications"
---

<p>Test::MooseX::Daemonize – Tool to help test MooseX::Daemonize applications</p> <h2>VERSION</h2>
<p>version 0.22</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::Spec::Functions;
    use File::Temp qw(tempdir);
    my $dir = tempdir( CLEANUP =&gt; 1 );
    ## Try to make sure we are in the test directory
    my $file = catfile( $dir, "im_alive" );
    my $daemon = FileMaker-&gt;new( pidbase =&gt; $dir, filename =&gt; $file );
    daemonize_ok( $daemon, 'child forked okay' );
    ok( -e $file, "$file exists" );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides some basic Test::Builder-compatible test methods to use when writing tests for your MooseX::Daemonize-based modules.</p> <h2>EXPORTED FUNCTIONS</h2>
<dl> 
<dt><b>daemonize_ok ( </b><b>$daemon</b><b>, ?$msg )</b></dt> 
<dd>This will attempt to daemonize your $daemon returning ok on success and not ok on failure.</dd> 
<dt><b>check_test_output ( </b><b>$daemon</b><b> )</b></dt> 
<dd>This is expected to be used with a $daemon which does the <b>Test::MooseX::Daemonize::Testable</b> role (included in this package -- see the source for more info). It will collect the test output from your daemon and apply it in the parent process by mucking around with Test::Builder stuff, again, read the source for more info. If we get time we will document this more thoroughly.</dd>
</dl> <h2>SEE ALSO</h2>
<p>MooseX::Daemonize</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Daemonize&gt; (or bug-MooseX-Daemonize@rt.cpan.org &lt;mailto:bug-MooseX-Daemonize@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2007 by Chris Prather.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

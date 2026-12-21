---
title: "Net::SSLeay::Handle(3)"
name: "net-ssleay-handle"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ssleay-handle/"
description: "Net::SSLeay::Handle – Perl module that lets SSL (HTTPS) sockets be handled as standard file handles."
---

<p>Net::SSLeay::Handle – Perl module that lets SSL (HTTPS) sockets be handled as standard file handles.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::SSLeay::Handle qw/shutdown/;
  my ($host, $port) = ("localhost", 443);
  tie(*SSL, "Net::SSLeay::Handle", $host, $port);
  print SSL "GET / HTTP/1.0\r\n";
  shutdown(\*SSL, 1);
  print while (&lt;SSL&gt;);
  close SSL;</code></pre><h2>DESCRIPTION</h2>
<p>Net::SSLeay::Handle allows you to request and receive HTTPS web pages using &quot;old-fashion&quot; file handles as in:</p>

<pre>    print SSL &quot;GET / HTTP/1.0\r\n&quot;;
</pre>
<p>and</p>

<pre>    print while (&lt;SSL&gt;);
</pre>
<p>If you export the shutdown routine, then the only extra code that you need to add to your program is the tie function as in:</p>

<pre>    my $socket;
    if ($scheme eq &quot;https&quot;) {
        tie(*S2, &quot;Net::SSLeay::Handle&quot;, $host, $port);
        $socket = \*S2;
    else {
        $socket = Net::SSLeay::Handle-&gt;make_socket($host, $port);
    }
    print $socket $request_headers;
    ...
</pre> <h2>FUNCTIONS</h2>
<dl> 
<dt>shutdown</dt> 
<dd> <pre>  shutdown(\*SOCKET, $mode)
    </pre> <p>Calls to the main <b>shutdown()</b> don't work with tied sockets created with this module. This shutdown should be able to distinquish between tied and untied sockets and do the right thing.</p> </dd> 
<dt>debug</dt> 
<dd> <pre>  my $debug = Net::SSLeay::Handle-&gt;debug()
  Net::SSLeay::Handle-&gt;debug(1)
    </pre> <p>Get/set debugging mode. Always returns the debug value before the function call. if an additional argument is given the debug option will be set to this value.</p> </dd> 
<dt>make_socket</dt> 
<dd> <pre>  my $sock = Net::SSLeay::Handle-&gt;make_socket($host, $port);
    </pre> <p>Creates a socket that is connected to $post using $port. It uses $Net::SSLeay::proxyhost and proxyport if set and authentificates itself against this proxy depending on $Net::SSLeay::proxyauth. It also turns autoflush on for the created socket.</p> </dd>
</dl> <h3>USING EXISTING SOCKETS</h3>
<p>One of the motivations for writing this module was to avoid duplicating socket creation code (which is mostly error handling). The calls to <b>tie()</b> above where it is passed a $host and $port is provided for convenience testing. If you already have a socket connected to the right host and port, S1, then you can do something like:</p>

<pre>    my $socket \*S1;
    if ($scheme eq &quot;https&quot;) {
        tie(*S2, &quot;Net::SSLeay::Handle&quot;, $socket);
        $socket = \*S2;
    }
    my $last_sel = select($socket); $| = 1; select($last_sel);
    print $socket $request_headers;
    ...
</pre>
<p>Note: As far as I know you must be careful with the globs in the <b>tie()</b> function. The first parameter must be a glob (*SOMETHING) and the last parameter must be a reference to a glob (\*SOMETHING_ELSE) or a scaler that was assigned to a reference to a glob (as in the example above)</p>
<p>Also, the two globs must be different. When I tried to use the same glob, I got a core dump.</p> <h3>EXPORT</h3>
<p>None by default.</p>
<p>You can export the <b>shutdown()</b> function.</p>
<p>It is suggested that you do export <b>shutdown()</b> or use the fully qualified <b>Net::SSLeay::Handle::shutdown()</b> function to shutdown SSL sockets. It should be smart enough to distinguish between SSL and non-SSL sockets and do the right thing.</p> <h2>EXAMPLES</h2>
<pre>  use Net::SSLeay::Handle qw/shutdown/;
  my ($host, $port) = (&quot;localhost&quot;, 443);
  tie(*SSL, &quot;Net::SSLeay::Handle&quot;, $host, $port);
  print SSL &quot;GET / HTTP/1.0\r\n&quot;;
  shutdown(\*SSL, 1);
  print while (&lt;SSL&gt;);
  close SSL;
</pre> <h2>TODO</h2>
<p>Better error handling. Callback routine?</p> <h2>CAVEATS</h2>
<p>Tying to a file handle is a little tricky (for me at least).</p>
<p>The first parameter to <b>tie()</b> must be a glob (*SOMETHING) and the last parameter must be a reference to a glob (\*SOMETHING_ELSE) or a scaler that was assigned to a reference to a glob ($s = \*SOMETHING_ELSE). Also, the two globs must be different. When I tried to use the same glob, I got a core dump.</p>
<p>I was able to associate attributes to globs created by this module (like *SSL above) by making a hash of hashes keyed by the file head1.</p> <h2>CHANGES</h2>
<p>Please see Net-SSLeay-Handle-0.50/Changes file.</p> <h2>BUGS</h2>
<p>If you encounter a problem with this module that you believe is a bug, please create a new issue &lt;https://github.com/radiator-software/p5-net-ssleay/issues/new&gt; in the Net-SSLeay GitHub repository. Please make sure your bug report includes the following information:</p>
<ul> <li>the code you are trying to run;</li> <li>your operating system name and version;</li> <li>the output of &quot;perl -V&quot;;</li> <li>the version of OpenSSL or LibreSSL you are using.</li>
</ul> <h2>AUTHOR</h2>
<p>Originally written by Jim Bowlin.</p>
<p>Maintained by Sampo Kellomäki between July 2001 and August 2003.</p>
<p>Maintained by Florian Ragwitz between November 2005 and January 2010.</p>
<p>Maintained by Mike McCauley between November 2005 and June 2018.</p>
<p>Maintained by Tuure Vartiainen between June 2018 and July 2018.</p>
<p>Maintained by Chris Novakovic and Heikki Vatiainen since June 2018.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001 Jim Bowlin &lt;jbowlin@linklint.org&gt;</p>
<p>Copyright (c) 2001-2003 Sampo Kellomäki &lt;sampo@iki.fi&gt;</p>
<p>Copyright (c) 2005-2010 Florian Ragwitz &lt;rafl@debian.org&gt;</p>
<p>Copyright (c) 2005-2018 Mike McCauley &lt;mikem@airspayce.com&gt;</p>
<p>Copyright (c) 2018 Tuure Vartiainen &lt;vartiait@radiatorsoftware.com&gt;</p>
<p>Copyright (c) 2018- Chris Novakovic &lt;chris@chrisn.me.uk&gt;</p>
<p>Copyright (c) 2018- Heikki Vatiainen &lt;hvn@radiatorsoftware.com&gt;</p>
<p>All rights reserved.</p> <h2>LICENSE</h2>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the &quot;LICENSE&quot; file distributed with Net-SSLeay's source code.</p> <h2>SEE ALSO</h2>
<p>Net::SSLeay, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), http://openssl.org/</p>

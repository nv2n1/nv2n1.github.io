---
title: "Sys::HostIP(3)"
name: "sys-hostip"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-hostip/"
description: "Sys::HostIP – Try extra hard to get IP address related info"
---

<p>Sys::HostIP – Try extra hard to get IP address related info</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sys::HostIP;
    my $hostip     = Sys::HostIP-&gt;new;
    my $ips        = $hostip-&gt;ips;
    my $interfaces = $hostip-&gt;interfaces;</code></pre><h2>DESCRIPTION</h2>
<p>Sys::HostIP does what it can to determine the ip address of your machine. All 3 methods work fine on every system that I've been able to test on. (Irix, OpenBSD, FreeBSD, NetBSD, Solaris, Linux, OSX, Win32, Cygwin). It does this by parsing <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8) (ipconfig on Win32/Cygwin) output.</p>
<p>It has an object oriented interface and a functional one for compatibility with older versions.</p> <h2>ATTRIBUTES</h2> <h3>ifconfig</h3>
<pre>    my $hostip = Sys::HostIP-&gt;new( ifconfig =&gt; '/path/to/your/ifconfig' );
</pre>
<p>You can set the location of ifconfig with this attribute if the code doesn't know where your ifconfig lives.</p>
<p>If you use the object oriented interface, this value is cached.</p> <h3>if_info</h3>
<p>The interface information. This is either created on new, or you can create it yourself at initialize.</p>

<pre>    # get the cached if_info
    my $if_info = $hostip-&gt;if_info;
    # create custom one at initialize
    my $hostip = Sys::HostIP-&gt;new( if_info =&gt; {...} );
</pre> <h2>METHODS</h2> <h3>ip</h3>
<pre>    my $ip = $hostip-&gt;ip;
</pre>
<p>Returns a scalar containing a best guess of your host machine's IP address. On *nix (Unix, BSD, GNU/Linux, OSX, etc.) systems, it will return the loopback interface (127.0.0.1) if it can't find anything else.</p> <h3>ips</h3>
<pre>    my $all_ips = $hostip-&gt;ips;
    foreach my $ip ( @{$all_ips} ) {
        print &quot;IP: $ip\n&quot;;
    }
</pre>
<p>Returns an array ref containing all the IP addresses of your machine.</p> <h3>interfaces</h3>
<pre>    my $interfaces = $hostip-&gt;interfaces;
    foreach my $interface ( keys %{$interfaces} ) {
        my $ip = $interfaces-&gt;{$interface};
        print &quot;$interface =&gt; $ip\n&quot;;
    }
</pre>
<p>Returns a hash ref containing all pairs of interfaces and their corresponding IP addresses Sys::HostIP could find on your machine.</p> <h3>EXPORT</h3>
<p>Nothing by default!</p>
<p>To export something explicitly, use the syntax: Nothing.</p>

<pre>    use HostIP qw/ip ips interfaces/;
    # that will get you those three subroutines, for example
</pre>
<p>All of these subroutines will match the object oriented interface methods.</p>
<ul> <li>ip  <pre>    my $ip = ip();
    </pre> </li> <li>ips  <pre>    my $ips = ips();
    </pre> </li> <li>interfaces  <pre>    my $interfaces = interfaces();
    </pre> </li>
</ul> <h2>HISTORY</h2>
<p>Originally written by Jonathan Schatz &lt;bluelines@divisionbyzero.com&gt;.</p>
<p>Currently maintained by Paul Cochrane &lt;paul@liekut.de&gt; and Sawyer X &lt;xsawyerx@cpan.org&gt;.</p> <h2>TODO</h2>
<p>I haven't tested the win32 code with dialup or wireless connections.</p>
<p>Machines with output in some languages other than English fail. Neverthless, the code has been shown to work in German, Swedish, French, Italian, and Finnish locales.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) prior to 2010, Jonathan Schatz &lt;bluelines@divisionbyzero.com&gt;.</p>
<p>Copyright (C) 2010-2019, Sawyer X &lt;xsawyerx@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<ul> <li><b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8)</li> <li>ipconfig</li>
</ul>

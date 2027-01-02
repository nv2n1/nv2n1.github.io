---
title: "LWP::Protocol::socks4(3)"
name: "lwp-protocol-socks4"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lwp-protocol-socks4/"
description: "LWP::Protocol::socks – adds support for the socks protocol and proxy facility"
---

<p>LWP::Protocol::socks – adds support for the socks protocol and proxy facility</p> <h2>SYNOPSIS</h2>
<pre><code>use LWP::Protocol::socks;</code></pre><h2>DESCRIPTION</h2>
<p>Use this package when you wish to use a socks proxy for your connections.</p>
<p>It provides some essential hooks into the LWP system to implement a socks &quot;scheme&quot; similar to http for describing your socks connection, and can be used to proxy either http or https connections.</p>
<p>The use case is to use LWP::UserAgent's proxy method to register your socks proxy like so:</p>

<pre> $ua-&gt;proxy([qw(http https)] =&gt; 'socks://socks.yahoo.com:1080');
</pre>
<p>Then just use your $ua object as usual!</p> <h2>EXAMPLES</h2>
<pre> #!/usr/local/bin/perl
 use strict;
 use LWP::UserAgent;
 my $ua = new LWP::UserAgent(agent =&gt; 'Mozilla/5.0 (Windows; U; Windows NT 5.1; en-US; rv:1.8.0.5) Gecko/20060719 Firefox/1.5.0.5');
 $ua-&gt;proxy([qw(http https)] =&gt; 'socks://socks.yahoo.com:1080');
 my $response = $ua-&gt;get(&quot;http://www.freebsd.org&quot;);
 print $response-&gt;code,' ', $response-&gt;message,&quot;\n&quot;;
 my $response = $ua-&gt;get(&quot;https://www.microsoft.com&quot;);
 print $response-&gt;code,' ', $response-&gt;message,&quot;\n&quot;;
</pre> <h2>SEE ALSO</h2>
<p>URI::socks4</p>
<p>LWP::Protocol::socks</p> <h2>AUTHORS</h2>
<p>Oleg G &lt;<i>oleg@cpan.org</i>&gt;</p>

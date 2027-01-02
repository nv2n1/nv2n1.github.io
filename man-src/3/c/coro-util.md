---
title: "Coro::Util(3)"
name: "coro-util"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coro-util/"
description: "Coro::Util – various utility functions."
---

<p>Coro::Util – various utility functions.</p> <h2>SYNOPSIS</h2>
<pre><code> use Coro::Util;</code></pre><h2>DESCRIPTION</h2>
<p>This module implements various utility functions, mostly replacing perl functions by non-blocking counterparts.</p>
<p>Many of these functions exist for the sole purpose of emulating existing interfaces, no matter how bad or limited they are (e.g. no IPv6 support).</p>
<p>This module is an AnyEvent user. Refer to the AnyEvent documentation to see how to integrate it into your own programs.</p>
<dl> 
<dt>$ipn = Coro::Util::inet_aton $hostname || $ip</dt> 
<dd>Works almost exactly like its &quot;Socket::inet_aton&quot; counterpart, except that it does not block other coroutines. <p>Does not handle multihomed hosts or IPv6 - consider using &quot;AnyEvent::Socket::resolve_sockaddr&quot; with the Coro rouse functions instead.</p> </dd> 
<dt>gethostbyname, gethostbyaddr</dt> 
<dd>Work similarly to their Perl counterparts, but do not block. Uses &quot;AnyEvent::Util::inet_aton&quot; internally. <p>Does not handle multihomed hosts or IPv6 - consider using &quot;AnyEvent::Socket::resolve_sockaddr&quot; or &quot;AnyEvent::DNS::reverse_lookup&quot; with the Coro rouse functions instead.</p> </dd> 
<dt>@result = Coro::Util::fork_eval { ... }, @args</dt> 
<dd>Executes the given code block or code reference with the given arguments in a separate process, returning the results. The return values must be serialisable with Coro::Storable. It may, of course, block. <p>Note that using event handling in the sub is not usually a good idea as you will inherit a mixed set of watchers from the parent.</p> <p>Exceptions will be correctly forwarded to the caller.</p> <p>This function is useful for pushing cpu-intensive computations into a different process, for example to take advantage of multiple CPU's. Its also useful if you want to simply run some blocking functions (such as system()) and do not care about the overhead enough to code your own pid watcher etc.</p> <p>This function might keep a pool of processes in some future version, as fork can be rather slow in large processes.</p> <p>You should also look at &quot;AnyEvent::Util::fork_eval&quot;, which is newer and more compatible to totally broken Perl implementations such as the one from ActiveState.</p> <p>Example: execute some external program (convert image to rgba raw form) and add a long computation (extract the alpha channel) in a separate process, making sure that never more then $NUMCPUS processes are being run.</p>  <pre>   my $cpulock = new Coro::Semaphore $NUMCPUS;
   sub do_it {
      my ($path) = @_;
      my $guard = $cpulock-&gt;guard;
      Coro::Util::fork_eval {
         open my $fh, &quot;convert -depth 8 \Q$path\E rgba:&quot;
            or die &quot;$path: $!&quot;;
         local $/;
         # make my eyes hurt
         pack &quot;C*&quot;, unpack &quot;(xxxC)*&quot;, &lt;$fh&gt;
      }
   }
   my $alphachannel = do_it &quot;/tmp/img.png&quot;;
    </pre> </dd>
</dl> <h2>AUTHOR/SUPPORT/CONTACT</h2>
<pre>   Marc A. Lehmann &lt;schmorp@schmorp.de&gt;
   http://software.schmorp.de/pkg/Coro.html
</pre>

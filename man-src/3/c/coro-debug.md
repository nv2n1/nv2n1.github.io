---
title: "Coro::Debug(3)"
name: "coro-debug"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coro-debug/"
description: "Coro::Debug – various functions that help debugging Coro programs"
---

<p>Coro::Debug – various functions that help debugging Coro programs</p> <h2>SYNOPSIS</h2>
<pre><code> use Coro::Debug;
 our $server = new_unix_server Coro::Debug "/tmp/socketpath";
 $ socat readline unix:/tmp/socketpath</code></pre><h2>DESCRIPTION</h2>
<p>This module is an AnyEvent user, you need to make sure that you use and run a supported event loop.</p>
<p>This module provides some debugging facilities. Most will, if not handled carefully, severely compromise the security of your program, so use it only for debugging (or take other precautions).</p>
<p>It mainly implements a very primitive debugger that is very easy to integrate in your program:</p>

<pre>   our $server = new_unix_server Coro::Debug &quot;/tmp/somepath&quot;;
   # see new_unix_server, below, for more info
</pre>
<p>It lets you list running coroutines:</p>

<pre>            state (rUnning, Ready, New or neither)
            |cctx allocated
            ||  resident set size (octets)
            ||  |   scheduled this many times
   &gt; ps     ||  |   |
        PID SC  RSS USES Description              Where
   14572344 UC  62k 128k [main::]                 [dm-support.ext:47]
   14620056 -- 2260   13 [coro manager]           [Coro.pm:358]
   14620128 -- 2260  166 [unblock_sub scheduler]  [Coro.pm:358]
   17764008 N-  152    0 [EV idle process]        -
   13990784 -- 2596  10k timeslot manager         [cf.pm:454]
   81424176 --  18k 4758 [async pool idle]        [Coro.pm:257]
   23513336 -- 2624    1 follow handler           [follow.ext:52]
   40548312 --  15k 5597 player scheduler         [player-scheduler.ext:13]
   29138032 -- 2548  431 music scheduler          [player-env.ext:77]
   43449808 -- 2260 3493 worldmap updater         [item-worldmap.ext:115]
   33352488 --  19k 2845 [async pool idle]        [Coro.pm:257]
   81530072 --  13k  43k map scheduler            [map-scheduler.ext:65]
   30751144 --  15k 2204 [async pool idle]        [Coro.pm:257]
</pre>
<p>Lets you do backtraces on about any coroutine:</p>

<pre>   &gt; bt 18334288
   coroutine is at /opt/cf/ext/player-env.ext line 77
           eval {...} called at /opt/cf/ext/player-env.ext line 77
           ext::player_env::__ANON__ called at -e line 0
           Coro::_run_coro called at -e line 0
</pre>
<p>Or lets you eval perl code:</p>

<pre>   &gt; 5+7
   12
</pre>
<p>Or lets you eval perl code within other coroutines:</p>

<pre>   &gt; eval 18334288 caller(1); $DB::args[0]-&gt;method
   1
</pre>
<p>It can also trace subroutine entry/exits for most coroutines (those not having recursed into a C function), resulting in output similar to:</p>

<pre>   &gt; loglevel 5
   &gt; trace 94652688
   2007-09-27Z20:30:25.1368 (5) [94652688] enter Socket::sockaddr_in with (8481,\x{7f}\x{00}\x{00}\x{01})
   2007-09-27Z20:30:25.1369 (5) [94652688] leave Socket::sockaddr_in returning (\x{02}\x{00}...)
   2007-09-27Z20:30:25.1370 (5) [94652688] enter Net::FCP::Util::touc with (client_get)
   2007-09-27Z20:30:25.1371 (5) [94652688] leave Net::FCP::Util::touc returning (ClientGet)
   2007-09-27Z20:30:25.1372 (5) [94652688] enter AnyEvent::Impl::Event::io with (AnyEvent,fh,GLOB(0x9256250),poll,w,cb,CODE(0x8c963a0))
   2007-09-27Z20:30:25.1373 (5) [94652688] enter Event::Watcher::__ANON__ with (Event,poll,w,fd,GLOB(0x9256250),cb,CODE(0x8c963a0))
   2007-09-27Z20:30:25.1374 (5) [94652688] enter Event::io::new with (Event::io,poll,w,fd,GLOB(0x9256250),cb,CODE(0x8c963a0))
   2007-09-27Z20:30:25.1375 (5) [94652688] enter Event::Watcher::init with (Event::io=HASH(0x8bfb120),HASH(0x9b7940))
</pre>
<p>If your program uses the Coro::Debug::log facility:</p>

<pre>   Coro::Debug::log 0, &quot;important message&quot;;
   Coro::Debug::log 9, &quot;unimportant message&quot;;
</pre>
<p>Then you can even receive log messages in any debugging session:</p>

<pre>   &gt; loglevel 5
   2007-09-26Z02:22:46 (9) unimportant message
</pre>
<p>Other commands are available in the shell, use the &quot;help&quot; command for a list.</p> <h2>FUNCTIONS</h2>
<p>None of the functions are being exported.</p>
<dl> 
<dt>log $level, $msg</dt> 
<dd>Log a debug message of the given severity level (0 is highest, higher is less important) to all interested parties.</dd> 
<dt>stderr_loglevel $level</dt> 
<dd>Set the loglevel for logging to stderr (defaults to the value of the environment variable PERL_CORO_STDERR_LOGLEVEL, or -1 if missing).</dd> 
<dt>session_loglevel $level</dt> 
<dd>Set the default loglevel for new coro debug sessions (defaults to the value of the environment variable PERL_CORO_DEFAULT_LOGLEVEL, or -1 if missing).</dd> 
<dt>trace $coro, $loglevel</dt> 
<dd>Enables tracing the given coroutine at the given loglevel. If loglevel is omitted, use 5. If coro is omitted, trace the current coroutine. Tracing incurs a very high runtime overhead. <p>It is not uncommon to enable tracing on oneself by simply calling &quot;Coro::Debug::trace&quot;.</p> <p>A message will be logged at the given loglevel if it is not possible to enable tracing.</p> </dd> 
<dt>untrace $coro</dt> 
<dd>Disables tracing on the given coroutine.</dd> 
<dt>command $string</dt> 
<dd>Execute a debugger command, sending any output to STDOUT. Used by &quot;session&quot;, below.</dd> 
<dt>session $fh</dt> 
<dd>Run an interactive debugger session on the given filehandle. Each line entered is simply passed to &quot;command&quot; (with a few exceptions).</dd> 
<dt>$server = new_unix_server Coro::Debug $path</dt> 
<dd>Creates a new unix domain socket that listens for connection requests and runs &quot;session&quot; on any connection. Normal unix permission checks and umask applies, so you can protect your socket by puttint it into a protected directory. <p>The &quot;socat&quot; utility is an excellent way to connect to this socket:</p>  <pre>   socat readline /path/to/socket
    </pre> <p>Socat also offers history support:</p>  <pre>   socat readline:history=/tmp/hist.corodebug /path/to/socket
    </pre> <p>The server accepts connections until it is destroyed, so you must keep the return value around as long as you want the server to stay available.</p> </dd> 
<dt>$server = new_tcp_server Coro::Debug $port</dt> 
<dd>Similar to &quot;new_unix_server&quot;, but binds on a TCP port. <i>Note that this is</i> <i>usually results in a gaping security hole</i>. <p>Currently, only a TCPv4 socket is created, in the future, a TCPv6 socket might also be created.</p> </dd>
</dl> <h2>AUTHOR/SUPPORT/CONTACT</h2>
<pre>   Marc A. Lehmann &lt;schmorp@schmorp.de&gt;
   http://software.schmorp.de/pkg/Coro.html
</pre>

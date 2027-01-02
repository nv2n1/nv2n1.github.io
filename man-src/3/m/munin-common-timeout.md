---
title: "Munin::Common::Timeout(3)"
name: "munin-common-timeout"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-common-timeout/"
description: "Munin::Common::Timeout – Run code with a timeout. May nest."
---

<p>Munin::Common::Timeout – Run code with a timeout. May nest.</p> <h2>SYNOPSIS</h2>
<pre><code> use Munin::Common::Timeout;
 do_with_timeout(50, sub {
     # ...
        do_with_timeout(5, sub {
                # ...
                # ...
        });
     # ...
 });</code></pre><h2>DESCRIPTION</h2>
<p>See also Time::Out, Sys::AlarmCall</p> <h2>SUBROUTINES</h2>
<dl> 
<dt><b>do_with_timeout</b></dt> 
<dd> <pre> my $finished_with_no_timeout = do_with_timeout($seconds, $code_ref)
     or die &quot;Timed out!&quot;;
    </pre> <p>Executes $block with a timeout of $seconds. Returns the return value of the $block if it completed within the timeout. If the timeout is reached and the code is still running, it halts it and returns undef.</p> <p>NB: every $code_ref should return something defined, otherwise the caller doesn't know if a timeout occurred.</p> <p>Calls to <b>do_with_timeout()</b> can be nested. Any exceptions raised by $block are propagated.</p> </dd>
</dl>

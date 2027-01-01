---
title: "Catmandu::Fix::Bind::timeout(3)"
name: "catmandu-fix-bind-timeout"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-bind-timeout/"
description: "Catmandu::Fix::Bind::timeout – run fixes that should run within a time limit"
---

<p>Catmandu::Fix::Bind::timeout – run fixes that should run within a time limit</p> <h2>SYNOPSIS</h2>
<pre><code>    # The following bind will run fix1(), fix2(), ... fixN() only if the
    # action can be done in 5 seconds
    do timeout(time:5, units:seconds)
       fix1()
       fix2()
       fix3()
       .
       .
       .
       fixN()
    end
    next_fix()</code></pre><h2>DESCRIPTION</h2>
<p>The timeout binder will run the supplied block only when all the fixes can be run within a time limit. All fixes (except side-effects) are ignored when the block can't be executed within the time limit.</p> <h2>CONFIGURATION</h2> <h3>timeout(time =&gt; VALUE , units =&gt; MICROSECOND|MILLISECONDS|SECONDS|MINUTES|HOURS)</h3>
<p>Set a timeout to VALUE. This timeout doesn't prevent a fix script to run longer than the specified value, but it does prevent fixes to have any effect when the timeout has been reached.</p>

<pre>    # This script will run 10 seconds
    do timeout(time:5, units:seconds)
       add_field(foo,ok) # This will be ignored
       sleep(10,seconds)
       set_field(foo,error) # This will be ignored
    end
</pre>
<p>At timeout a log message of level WARN will be generated.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::Bind</p>

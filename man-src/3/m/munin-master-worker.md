---
title: "Munin::Master::Worker(3)"
name: "munin-master-worker"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-master-worker/"
description: "Munin::Master::Worker – Abstract base class for workers."
---

<p>Munin::Master::Worker – Abstract base class for workers.</p> <h2>SYNOPSIS</h2>
<pre><code>See Munin::Master::ProcessManager.</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>  Munin::Master::Worker-&gt;new($identity);
    </pre> <p>Constructor. This is an abstract class, so this shouldn't be called directly.</p> <p>The optional $identity argument should be a unique identifier for the process.</p> </dd> 
<dt><b>to_string</b></dt> 
<dd> <pre>  print $worker-&gt;string;
  # Stringifies too
  print &quot;Worker $worker just died&quot;;
    </pre> <p>Returns a unique string representation of the worker.</p> </dd>
</dl>

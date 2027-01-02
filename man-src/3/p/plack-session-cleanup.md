---
title: "Plack::Session::Cleanup(3)"
name: "plack-session-cleanup"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-session-cleanup/"
description: "Plack::Session::Cleanup – Run code when the environment is destroyed"
---

<p>Plack::Session::Cleanup – Run code when the environment is destroyed</p> <h2>SYNOPSIS</h2>
<pre><code>  $env-&gt;{'run_at_cleanup'} = Plack::Session::Cleanup-&gt;new(
      sub {
          # ...
      }
  );</code></pre><h2>DESCRIPTION</h2>
<p>This provides a way for Plack::Middleware::Session to run code when the environment is cleaned up.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new ( </b><b>$coderef</b><b> )</b></dt> 
<dd>Executes the given code reference when the object is &quot;DESTROY&quot;'d. Care should be taken that the given code reference does not close over $env, creating a cycle and preventing the $env from being destroyed.</dd>
</dl>

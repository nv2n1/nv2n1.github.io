---
title: "Plack::Loader::Restarter(3)"
name: "plack-loader-restarter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-loader-restarter/"
description: "Plack::Loader::Restarter – Restarting loader"
---

<p>Plack::Loader::Restarter – Restarting loader</p> <h2>SYNOPSIS</h2>
<pre><code>  plackup -r -R paths</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Loader::Restarter is a loader backend that implements &quot;-r&quot; and &quot;-R&quot; option for the plackup script. It forks the server as a child process and the parent watches the directories for file updates, and whenever it receives the notification, kills the child server and restart.</p> <h2>SEE ALSO</h2>
<p>Plack::Runner, Catalyst::Restarter</p>

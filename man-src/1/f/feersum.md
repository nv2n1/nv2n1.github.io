---
title: "feersum(1)"
name: "feersum"
section: "1"
letter: "f"
url: "/docs/linux/man/1-feersum/"
description: "feersum – feersum app loader"
---

<p>feersum – feersum app loader</p> <h2>SYNOPSIS</h2>
<pre><code>  feersum [plackup opts] [--pre-fork=N] [app.psgi]
  feersum --native [--listen host:port] [--pre-fork=N] [app.feersum]</code></pre><h2>DESCRIPTION</h2>
<p>Loads the specified app file into a Feersum server.</p>
<p>In both cases, if &quot;--pre-fork=N&quot; is specified, that many worker processes are used to serve requests. See Feersum::Runner for details.</p>
<p>If in native mode (when running &quot;feersum --native&quot;), currently only a &quot;--listen&quot; parameter is accepted. By default, the server will listen on localhost port 5000.</p>
<p>When running in PSGI mode (non-native), Plack::Runner is used. See that module for documentation and defaults.</p>

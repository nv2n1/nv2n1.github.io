---
title: "ifup-ng(8)"
name: "ifup-ng"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ifup-ng/"
description: "ifup – bring interfaces up"
---

<p>ifup – bring interfaces up</p> <h2>SYNOPSIS</h2>
<pre><code>ifup [&lt;options&gt;...] &lt;interfaces&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>ifup</b> is used to configure interfaces according to how they are configured in the configuration database.</p> <h2>OPTIONS</h2>
<p><b>-a, --auto</b></p>
<p>Only match interfaces that are marked as <i>auto</i>.</p>
<p><b>-f, --force</b></p>
<p>Force configuration of the interface. This option exists for compatibility with other implementations.</p>
<p><b>-h, --help</b></p>
<p>Display supported options to ifquery.</p>
<p><b>-i, --interfaces</b> <i>FILE</i></p>
<p>Use <i>FILE</i> as the config database.</p>
<p><b>-n, --no-act</b></p>
<p>Show what commands would be run instead of actually running them. Useful for testing configuration changes.</p>
<p><b>-v, --verbose</b></p>
<p>Show what commands are being run as they are executed.</p>
<p><b>-E, --executor-path</b> <i>PATH</i></p>
<p>Look for executors in the given <i>PATH</i>.</p>
<p><b>-I, --include</b> <i>PATTERN</i></p>
<p>Include <i>PATTERN</i> when matching against the config or state database.</p>
<p><b>-L, --no-lock</b></p>
<p>Do not use a lockfile to serialize state changes.</p>
<p><b>-S, --state-file</b> <i>FILE</i></p>
<p>Use <i>FILE</i> as the state database.</p>
<p><b>-T, --timeout</b> <i>TIMEOUT</i></p>
<p>Wait up to <i>TIMEOUT</i> seconds for executors to complete before raising an error.</p>
<p><b>-V, --version</b></p>
<p>Print the ifupdown-ng version and exit.</p>
<p><b>-X, --exclude</b> <i>PATTERN</i></p>
<p>Exclude <i>PATTERN</i> when matching against the config or state database.</p> <h2>SEE ALSO</h2>
<p><b>ifupdown-ng.conf</b>(5) <b><a href="/docs/linux/man/8-ifdown/">ifdown</a></b>(8) <b><a href="/docs/linux/man/8-ifquery/">ifquery</a></b>(8) <b><a href="/docs/linux/man/5-interfaces/">interfaces</a></b>(5)</p> <h2>AUTHORS</h2>
<p>Ariadne Conill &lt;ariadne@dereferenced.org&gt;</p>

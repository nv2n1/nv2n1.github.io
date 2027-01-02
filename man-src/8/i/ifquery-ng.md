---
title: "ifquery-ng(8)"
name: "ifquery-ng"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ifquery-ng/"
description: "ifquery – query interface configuration and state"
---

<p>ifquery – query interface configuration and state</p> <h2>SYNOPSIS</h2>
<p>ifquery [&lt;options&gt;...] &lt;interfaces...&gt;</p><p>ifquery -L|--list</p><p>ifquery -s|--state</p><h2>DESCRIPTION</h2>
<p><b>ifquery</b> is used to extract information from the interface configuration file. It can also be used to convert from old versions of the interface configuration file to the current format.</p> <h2>OPTIONS</h2>
<p><b>-a, --auto</b></p>
<p>Only match interfaces that are marked as <i>auto</i>.</p>
<p><b>-h, --help</b></p>
<p>Display supported options to ifquery.</p>
<p><b>-i, --interfaces</b> <i>FILE</i></p>
<p>Use <i>FILE</i> as the config database.</p>
<p><b>-p, --property</b> <i>PROPERTY</i></p>
<p>Print the values of matching properties for an interface.</p>
<p><b>-r, --running</b></p>
<p>Print the interface names that are marked as running in the state database.</p>
<p><b>-s, --state</b></p>
<p>Query the state database instead of the config database.</p>
<p><b>-D, --dot</b></p>
<p>Generate a dependency graph that can be used with GraphViz <b><a href="/docs/linux/man/1-dot/">dot</a></b>(1). Used with <b>--list</b>.</p>
<p><b>-I, --include</b> <i>PATTERN</i></p>
<p>Include <i>PATTERN</i> when matching against the config or state database.</p>
<p><b>-L, --list</b></p>
<p>List interfaces which exist in the configuration database.</p>
<p><b>-P, --pretty-print</b></p>
<p>When listing interfaces, print their configuration in a format that is compatible with <b><a href="/docs/linux/man/5-interfaces/">interfaces</a></b>(5) files.</p>
<p><b>-U, --allow-undefined</b></p>
<p>Create virtual interfaces for any interfaces not explicitly defined in the configuration file. This is primarily useful for property queries.</p>
<p><b>-S, --state-file</b> <i>FILE</i></p>
<p>Use <i>FILE</i> as the state database.</p>
<p><b>-T, --timeout</b> <i>TIMEOUT</i></p>
<p>Wait up to <i>TIMEOUT</i> seconds for executors to complete before raising an error.</p>
<p><b>-V, --version</b></p>
<p>Print the ifupdown-ng version and exit.</p>
<p><b>-X, --exclude</b> <i>PATTERN</i></p>
<p>Exclude <i>PATTERN</i> when matching against the config or state database.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ifup/">ifup</a></b>(8) <br/> <b><a href="/docs/linux/man/8-ifdown/">ifdown</a></b>(8) <br/> <b><a href="/docs/linux/man/5-interfaces/">interfaces</a></b>(5)</p> <h2>AUTHORS</h2>
<p>Ariadne Conill &lt;ariadne@dereferenced.org&gt;</p>

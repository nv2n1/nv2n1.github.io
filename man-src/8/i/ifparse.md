---
title: "ifparse(8)"
name: "ifparse"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ifparse/"
description: "ifparse – redisplay interface configuration in different formats"
---

<p>ifparse – redisplay interface configuration in different formats</p> <h2>SYNOPSIS</h2>
<p>ifparse [&lt;options&gt;...] &lt;interfaces...&gt;</p><p>ifparse -A|--all</p><h2>DESCRIPTION</h2>
<p><b>ifparse</b> is used to extract information from the interface configuration file. It is intended to be used to translate the interface configuration stanzas between different formats.</p> <h2>OPTIONS</h2>
<p><b>-a, --auto</b></p>
<p>Only match interfaces that are marked as <i>auto</i>.</p>
<p><b>-h, --help</b></p>
<p>Display supported options to ifquery.</p>
<p><b>-i, --interfaces</b> <i>FILE</i></p>
<p>Use <i>FILE</i> as the config database.</p>
<p><b>-F, --format</b> <i>FORMAT</i></p>
<p>Use <i>FORMAT</i> to determine what format to use. <b>ifupdown</b> and <b>yaml-raw</b> formats are available.</p>
<p><b>-I, --include</b> <i>PATTERN</i></p>
<p>Include <i>PATTERN</i> when matching against the config or state database.</p>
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
<p><b><a href="/docs/linux/man/8-ifup/">ifup</a></b>(8) <br/> <b><a href="/docs/linux/man/8-ifdown/">ifdown</a></b>(8) <br/> <b><a href="/docs/linux/man/8-ifquery/">ifquery</a></b>(8) <br/> <b><a href="/docs/linux/man/5-interfaces/">interfaces</a></b>(5)</p> <h2>AUTHORS</h2>
<p>Ariadne Conill &lt;ariadne@dereferenced.org&gt;</p>

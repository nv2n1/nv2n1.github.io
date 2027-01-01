---
title: "pw-dump(1)"
name: "pw-dump"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pw-dump/"
description: "pw-dump – The PipeWire state dumper"
---

<p>pw-dump – The PipeWire state dumper</p>
 <h2>SYNOPSIS</h2>
<pre><code>pw-dump [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>pw-dump</i> program produces a representation of the current PipeWire state as JSON, including the information on nodes, devices, modules, ports, and other objects.</p>
 <h2>OPTIONS</h2>
<p><b>-h | --help</b></p>
<p>Show help.</p>
<p><b>-r | --remote=NAME</b></p>
<p>The name of the <i>remote</i> instance to dump. If left unspecified, a connection is made to the default PipeWire instance.</p>
<p><b>-m | --monitor</b></p>
<p>Monitor PipeWire state changes, and output JSON arrays describing changes.</p>
<p><b>-N | --no-colors</b></p>
<p>Disable color output.</p>
<p><b>-C | --color=WHEN</b></p>
<p>Whether to enable color support. WHEN is never, always, or auto.</p> <h2>AUTHORS</h2>
<p>The PipeWire Developers &lt;https://gitlab.freedesktop.org/pipewire/pipewire/issues&gt;; PipeWire is available from &lt;https://pipewire.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pipewire/">pipewire</a>(1)</b>, <b><a href="/docs/linux/man/1-pw-cli/">pw-cli</a>(1)</b>, <b>pw-top(1)</b>,</p>

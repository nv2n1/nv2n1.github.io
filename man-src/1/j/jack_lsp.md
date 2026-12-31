---

title: "jack_lsp(1)"
name: "jack_lsp"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jack_lsp/"
description: "jack_lsp – JACK toolkit client to list information on ports"
---

<p>jack_lsp – JACK toolkit client to list information on ports</p> <h2>SYNOPSIS</h2>
<pre><code>jack_lsp [ -s | --server servername ] [ -AclLptvh ]</code></pre><h2>DESCRIPTION</h2>
<p><b>jack_lsp</b> lists all known ports associated with a JACK server. It can also optionally list various kinds of information about each port.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b>, <b>--server</b> <i>servername</i></dt> 
<dd>Connect to the jack server named <i>servername</i></dd> 
<dt><b>-A</b>, <b>--aliases</b></dt> 
<dd>List aliases for each port</dd> 
<dt><b>-c</b>, <b>--connections</b></dt> 
<dd>List connections to/from each port</dd> 
<dt><b>-l</b>, <b>--latency</b></dt> 
<dd>Display per-port latency in frames at each port</dd> 
<dt><b>-L</b>, <i>--latency</i></dt> 
<dd>Display total latency in frames at each port</dd> 
<dt><b>-p</b>, <b>--properties</b></dt> 
<dd>Display port properties. Output may include input|output, can-monitor, physical, terminal</dd> 
<dt><b>-t</b>, <b>--type</b></dt> 
<dd>Display port type</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help/usage message</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Output version information and exit   </dd>
</dl>

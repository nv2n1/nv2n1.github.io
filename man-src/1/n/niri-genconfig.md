---
title: "niri-genconfig(1)"
name: "niri-genconfig"
section: "1"
letter: "n"
url: "/docs/linux/man/1-niri-genconfig/"
description: "niri-genconfig – niri-companion config generation tool"
---

<p>niri-genconfig – niri-companion config generation tool</p> <h2>SYNOPSIS</h2>
<pre><code>niri-genconfig [OPTIONS] COMMAND [ARGS]...</code></pre><h2>DESCRIPTION</h2>
<p><b>niri-genconfig</b> manages niri configuration by combining multiple KDL files. It supports grouping sources, allowing users to switch between different visual styles or monitor setups easily.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, –help</b></dt> 
<dd>Show help message and exit.</dd>
</dl> <h2>COMMANDS</h2> <h3>generate [<i>GROUP</i>]</h3>
<p>Combine source files into the final niri configuration.</p>
<dl> 
<dt><b>-u, –use-include</b></dt> 
<dd>Instead of merging file contents, write a file containing KDL include statements for each source. Useful for debugging or keeping the output file clean.</dd> 
<dt><b>GROUP</b></dt> 
<dd>Select a specific configuration group. Standalone source strings are always included. Objects matching the group name are included. Defaults to “default”.</dd>
</dl> <h3>daemon [<i>GROUP</i>]</h3>
<p>Start a daemon that monitors the watch_dir. It regenerates the configuration automatically whenever a source file is modified.</p>
<dl> 
<dt><b>GROUP</b></dt> 
<dd>The configuration group to use for automatic generation.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>Stored in ~/.config/niri-companion/settings.toml.</p> <h3>[general]</h3>
<dl> 
<dt><b>output_path</b></dt> 
<dd>Target niri config (e.g., &quot;~/.config/niri/config.kdl&quot;).</dd>
</dl> <h3>[genconfig]</h3>
<dl> 
<dt><b>watch_dir</b></dt> 
<dd>Directory to monitor (default: &quot;~/.config/niri/sources&quot;).</dd> 
<dt><b>sources</b></dt> 
<dd>List of strings (paths) or arrays of objects (groups).</dd>
</dl> <h3>Example Configuration</h3>
<dl> 
 
<dd> <pre><b>[genconfig]</b>
sources = [
  &quot;~/niri/base.kdl&quot;,
  [
    { group = &quot;default&quot;, path = &quot;~/niri/visual_standard.kdl&quot; },
    { group = &quot;cool&quot;, path = &quot;~/niri/visual_custom.kdl&quot; },
  ]
]
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Generate the default configuration:</p> <p><b>niri-genconfig generate</b></p> <p>Generate a specific group using includes:</p> <p><b>niri-genconfig generate -u cool</b></p> <h2>SEE ALSO</h2>
<p><b>niri-ipcext</b>(1), <b>niri-workspaces</b>(1)</p>

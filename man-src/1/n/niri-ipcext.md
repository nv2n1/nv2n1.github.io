---
title: "niri-ipcext(1)"
name: "niri-ipcext"
section: "1"
letter: "n"
url: "/docs/linux/man/1-niri-ipcext/"
description: "niri-ipcext – niri-companion IPC-like configuration tool"
---

<p>niri-ipcext – niri-companion IPC-like configuration tool</p> <h2>SYNOPSIS</h2>
<pre><code>niri-ipcext [OPTIONS] COMMAND [ARGS]...</code></pre><h2>DESCRIPTION</h2>
<p><b>niri-ipcext</b> simulates IPC behavior by directly modifying the niri configuration file. It is useful for making temporary visual changes (like borders or gaps) without manually editing files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, –help</b></dt> 
<dd>Show help message and exit.</dd>
</dl> <h2>COMMANDS</h2> <h3>replace <i>OLD</i> <i>NEW</i></h3>
<p>Surgically replaces a string in the config file.</p>
<dl> 
<dt><b>OLD</b></dt> 
<dd>The exact text to find. Must match spaces and indentation perfectly.</dd> 
<dt><b>NEW</b></dt> 
<dd>The replacement text.</dd>
</dl> <h3>restore</h3>
<p>Wipes manual changes and restores the config to its base state by running <b>niri-genconfig generate</b>.</p> <h2>EXAMPLES</h2>
<p>Changing border width from 2 to 10: &gt; <b>niri-ipcext replace `width</b> <b>2' `width 10'</b></p>
<p>Resetting all temporary changes: &gt; <b>niri-ipcext restore</b></p> <h2>NOTES</h2>
<p>This tool modifies the file defined in general.output_path. Because niri reloads its config when the file is touched, changes take effect immediately.</p> <h2>SEE ALSO</h2>
<p><b>niri-genconfig</b>(1), <b>niri-workspaces</b>(1)</p>

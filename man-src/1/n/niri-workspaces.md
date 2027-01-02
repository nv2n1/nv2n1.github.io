---
title: "niri-workspaces(1)"
name: "niri-workspaces"
section: "1"
letter: "n"
url: "/docs/linux/man/1-niri-workspaces/"
description: "niri-workspaces – niri-companion workspace management tool"
---

<p>niri-workspaces – niri-companion workspace management tool</p> <h2>SYNOPSIS</h2>
<pre><code>niri-workspaces</code></pre><h2>DESCRIPTION</h2>
<p><b>niri-workspaces</b> manages complex workspace layouts. It presents a list of workspaces via a dmenu-compatible picker (like rofi). Selecting a workspace triggers a sequence of commands to open specific applications on specific workspaces.</p> <h2>CONFIGURATION</h2>
<p>Stored in ~/.config/niri-companion/settings.toml.</p> <h3>[workspaces]</h3>
<dl> 
<dt><b>dmenu_command</b></dt> 
<dd>Picker command (default: &quot;rofi -dmenu&quot;).</dd> 
<dt><b>task_delay</b></dt> 
<dd>Default wait time in seconds between starting applications.</dd>
</dl> <h3>[workspaces.items]</h3>
<p>Defines the workspaces available in the picker. Each item is a list of task objects.</p> <h3>Task Object Fields</h3>
<dl> 
<dt><b>workspace</b></dt> 
<dd>Target workspace number.</dd> 
<dt><b>run</b></dt> 
<dd>Shell command to execute.</dd> 
<dt><b>task_delay</b></dt> 
<dd>(Optional) Specific delay for this task.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Example Workspace Setup</h3>
<dl> 
 
<dd> <pre><b>[workspaces.items]</b>
&quot;dev&quot; = [
  { workspace = 1, run = 'foot -e nvim' },
  { workspace = 2, run = 'brave --new-window github.com', task_delay = 1.5 }
]
    </pre> </dd>
</dl> <h3>Usage</h3>
<p>Running the tool: &gt; <b>niri-workspaces</b></p>
<p>Selecting “dev” will: 1. Open a terminal with nvim on workspace 1. 2. Wait 0.8s (default). 3. Open Brave on workspace 2. 4. Wait 1.5s (specific override).</p> <h2>SEE ALSO</h2>
<p><b>niri-genconfig</b>(1), <b>niri-ipcext</b>(1)</p>

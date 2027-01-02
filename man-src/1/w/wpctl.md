---
title: "wpctl(1)"
name: "wpctl"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wpctl/"
description: "wpctl – WirePlumber Control CLI"
---

<p>wpctl – WirePlumber Control CLI</p> <h2>SYNOPSIS</h2>
<pre><code>wpctl [COMMAND] [COMMAND_OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>wpctl</b> is a command-line control tool for WirePlumber, the PipeWire session manager. It provides an interface to inspect, control, and configure audio and video devices, nodes, and their properties within a PipeWire media server.</p>
<p>WirePlumber manages audio and video routing, device configuration, and session policies. <b>wpctl</b> allows users to interact with these components, change volume levels, set default devices, inspect object properties, and modify settings.</p> <h2>COMMANDS</h2> <h3>status</h3>
<p><b>wpctl status</b> [<b>-k</b>|<b>--nick</b>] [<b>-n</b>|<b>--name</b>]</p>
<p>Displays the current state of objects in PipeWire, including devices, sinks, sources, filters, and streams. Shows a hierarchical view of the audio/video system.</p> <dl> 
<dt><b>Options:</b></dt> 

</dl> <dl> 
<dt><b>-k</b>, <b>--nick</b></dt> 
<dd>Display device and node nicknames instead of descriptions</dd> 
<dt><b>-n</b>, <b>--name</b></dt> 
<dd>Display device and node names instead of descriptions</dd>
</dl>
<h3>list</h3>
<p><b>wpctl list</b> [<b>audio</b>|<b>video</b>] [<b>devices</b>|<b>sinks</b>|<b>sources</b>]</p>
<p>Displays a machine-readable list of PipeWire objects, optionally filtered by media type and object type. Each line of output contains tab-separated fields: object ID, name, media type/object type, and a <b>*</b> marker if the node is the current default.</p> <dl> 
<dt><b>Arguments:</b></dt> 

</dl> <dl> 
<dt><b>audio</b>|<b>video</b> (optional)</dt> 
<dd>Filter by media type</dd> 
<dt><b>devices</b>|<b>sinks</b>|<b>sources</b> (optional)</dt> 
<dd>Filter by object type (requires media type to be specified first)</dd>
</dl>
<h3>get-volume</h3>
<p><b>wpctl get-volume</b> <i>ID</i></p>
<p>Displays volume information about the specified node, including current volume level and mute state.</p> <dl> 
<dt><b>Arguments:</b></dt> 

</dl> <dl> 
<dt><b><i>ID</i></b></dt> 
<dd>Node ID or special identifier (see SPECIAL IDENTIFIERS)</dd>
</dl>
<h3>inspect</h3>
<p><b>wpctl inspect</b> <i>ID</i> [<b>-r</b>|<b>--referenced</b>] [<b>-a</b>|<b>--associated</b>]</p>
<p>Displays detailed information about the specified object, including all properties and metadata.</p> <dl> 
<dt><b>Arguments:</b></dt> 

</dl> <dl> 
<dt><b><i>ID</i></b></dt> 
<dd>Object ID or special identifier</dd>
</dl>
<dl> 
<dt><b>Options:</b></dt> 

</dl> <dl> 
<dt><b>-r</b>, <b>--referenced</b></dt> 
<dd>Show objects that are referenced in properties</dd> 
<dt><b>-a</b>, <b>--associated</b></dt> 
<dd>Show associated objects</dd>
</dl>
<h3>set-default</h3>
<p><b>wpctl set-default</b> <i>ID</i></p>
<p>Sets the specified device node to be the default target of its kind (capture or playback) for new streams that require auto-connection.</p>
<p>The selection is remembered across restarts, in the <b>default-nodes</b> state file, and takes precedence over the automatic, priority-based selection that WirePlumber would otherwise make. Use <b>clear-default</b> to undo it.</p> <dl> 
<dt><b>Arguments:</b></dt> 

</dl> <dl> 
<dt><b><i>ID</i></b></dt> 
<dd>Sink or source node ID</dd>
</dl>
<h3>set-volume</h3>
<p><b>wpctl set-volume</b> <i>ID</i> <i>VOL</i>[<b>%</b>][<b>-</b>|<b>+</b>] [<b>-p</b>|<b>--pid</b>] [<b>-l</b> <i>LIMIT</i>|<b>--limit</b> <i>LIMIT</i>]</p>
<p>Sets the volume of the specified node.</p> <dl> 
<dt><b>Arguments:</b></dt> 

</dl> <dl> 
<dt><b><i>ID</i></b></dt> 
<dd>Node ID, special identifier, or PID (with --pid)</dd> 
<dt><i>VOL</i>[<b>%</b>][<b>-</b>|<b>+</b>]</dt> 
<dd>Volume specification:</dd>
</dl> <ul> <li><i>VOL</i> - Set volume to specific value (1.0 = 100%)</li> <li><i>VOL</i><b>%</b> - Set volume to percentage (50% = 0.5)</li> <li><i>VOL</i><b>+</b> - Increase volume by value</li> <li><i>VOL</i><b>-</b> - Decrease volume by value</li> <li><i>VOL</i><b>%+</b> - Increase volume by percentage</li> <li><i>VOL</i><b>%-</b> - Decrease volume by percentage</li>
</ul>
<dl> 
<dt><b>Options:</b></dt> 

</dl> <dl> 
<dt><b>-p</b>, <b>--pid</b></dt> 
<dd>Treat ID as a process ID and affect all nodes associated with it</dd> 
<dt><b>-l</b> <i>LIMIT</i>, <b>--limit</b> <i>LIMIT</i></dt> 
<dd>Limit final volume to below this value (floating point, 1.0 = 100%)</dd>
</dl>
<dl> 
<dt><b>Examples:</b></dt> 
<dd>Set volume to 50%: <b>wpctl set-volume @DEFAULT_SINK@ 0.5</b> <p>Increase volume by 10%: <b>wpctl set-volume 42 10%+</b></p> <p>Set volume for all nodes of PID 1234: <b>wpctl set-volume --pid 1234 0.8</b></p> </dd>
</dl><h3>set-mute</h3>
<p><b>wpctl set-mute</b> <i>ID</i> <b>1</b>|<b>0</b>|<b>toggle</b> [<b>-p</b>|<b>--pid</b>]</p>
<p>Changes the mute state of the specified node.</p> <dl> 
<dt><b>Arguments:</b></dt> 

</dl> <dl> 
<dt><b><i>ID</i></b></dt> 
<dd>Node ID, special identifier, or PID (with --pid)</dd> 
<dt><b>1</b>|<b>0</b>|<b>toggle</b></dt> 
<dd>Mute state: 1 (mute), 0 (unmute), or toggle current state</dd>
</dl>
<dl> 
<dt><b>Options:</b></dt> 

</dl> <dl> 
<dt><b>-p</b>, <b>--pid</b></dt> 
<dd>Treat ID as a process ID and affect all nodes associated with it</dd>
</dl>
<h3>set-profile</h3>
<p><b>wpctl set-profile</b> <i>ID</i> <i>INDEX</i></p>
<p>Sets the profile of the specified device to the given index.</p> <dl> 
<dt><b>Arguments:</b></dt> 

</dl> <dl> 
<dt><b><i>ID</i></b></dt> 
<dd>Device ID or special identifier</dd> 
<dt><b><i>INDEX</i></b></dt> 
<dd>Profile index (integer, 0 typically means 'off')</dd>
</dl>
<h3>set-route</h3>
<p><b>wpctl set-route</b> <i>ID</i> <i>INDEX</i></p>
<p>Sets the route of the specified device to the given index.</p> <dl> 
<dt><b>Arguments:</b></dt> 

</dl> <dl> 
<dt><b><i>ID</i></b></dt> 
<dd>Device node ID or special identifier</dd> 
<dt><b><i>INDEX</i></b></dt> 
<dd>Route index (integer, 0 typically means 'off')</dd>
</dl>
<h3>clear-default</h3>
<p><b>wpctl clear-default</b> [<i>ID</i>]</p>
<p>Clears the default configured node. If no ID is specified, clears all default nodes.</p>
<p>This forgets the current and all previous <b>set-default</b> selections of that kind, so that WirePlumber goes back to choosing the default node automatically, based on the <b>priority.session</b> property of each node. It is needed whenever a configured priority appears to have no effect, since a saved selection outranks any priority. The saved selections are listed in the &quot;Default Configured Devices&quot; section of <b>status</b>.</p> <dl> 
<dt><b>Arguments:</b></dt> 

</dl> <dl> 
<dt><b><i>ID</i> (optional)</b></dt> 
<dd>Settings ID to clear (0-2 for Audio/Sink, Audio/Source, Video/Source). If omitted, clears all defaults.</dd>
</dl>
<h3>settings</h3>
<p><b>wpctl settings</b> [<i>KEY</i>] [<i>VAL</i>] [<b>-d</b>|<b>--delete</b>] [<b>-s</b>|<b>--save</b>] [<b>-r</b>|<b>--reset</b>]</p>
<p>Shows, changes, or removes WirePlumber settings.</p> <dl> 
<dt><b>Arguments:</b></dt> 

</dl> <dl> 
<dt><b><i>KEY</i> (optional)</b></dt> 
<dd>Setting key name</dd> 
<dt><b><i>VAL</i> (optional)</b></dt> 
<dd>Setting value (JSON format)</dd>
</dl>
<dl> 
<dt><b>Options:</b></dt> 

</dl> <dl> 
<dt><b>-d</b>, <b>--delete</b></dt> 
<dd>Delete the saved setting value (no KEY means delete all)</dd> 
<dt><b>-s</b>, <b>--save</b></dt> 
<dd>Save the setting value (no KEY means save all, no VAL means current value)</dd> 
<dt><b>-r</b>, <b>--reset</b></dt> 
<dd>Reset the setting to its default value</dd>
</dl>
<dl> 
<dt><b>Behavior:</b></dt> 

</dl> <ul> <li>No arguments: Show all settings</li> <li>KEY only: Show specific setting value</li> <li>KEY and VAL: Set specific setting value</li>
</ul>
<h3>set-log-level</h3>
<p><b>wpctl set-log-level</b> [<i>ID</i>] <i>LEVEL</i></p>
<p>Sets the log level of a client.</p> <dl> 
<dt><b>Arguments:</b></dt> 

</dl> <dl> 
<dt><b><i>ID</i> (optional)</b></dt> 
<dd>Client ID. If omitted, applies to WirePlumber. Use 0 for PipeWire server.</dd> 
<dt><b><i>LEVEL</i></b></dt> 
<dd>Log level (e.g., <b>0</b>, <b>1</b>, <b>2</b>, <b>3</b>, <b>4</b>, <b>5</b>, <b>E</b>, <b>W</b>, <b>N</b>, <b>I</b>, <b>D</b>, <b>T</b>). Use <b>-</b> to unset the log level.</dd>
</dl>
<h3>reset</h3>
<p><b>wpctl reset</b> [<b>-c</b>|<b>--wireplumber-config</b>] [<b>-p</b>|<b>--pipewire-config</b>] [<b>-a</b>|<b>--all</b>] [<b>-n</b>|<b>--no-restart</b>] [<b>-d</b>|<b>--dry-run</b>] [<b>-y</b>|<b>--yes</b>]</p>
<p>Resets WirePlumber (and optionally PipeWire) to defaults by removing state and configuration files. By default, only the WirePlumber state directory (<b>~/.local/state/wireplumber</b>) is removed. WirePlumber is automatically stopped before removal and restarted afterwards, unless <b>--no-restart</b> is given. A confirmation prompt is shown before any files are deleted, unless <b>--yes</b> is given.</p>
<p>This command does not require a running PipeWire session.</p> <dl> 
<dt><b>Options:</b></dt> 

</dl> <dl> 
<dt><b>-c</b>, <b>--wireplumber-config</b></dt> 
<dd>Also remove WirePlumber user configuration files (<b>~/.config/wireplumber</b>)</dd> 
<dt><b>-p</b>, <b>--pipewire-config</b></dt> 
<dd>Also remove PipeWire user configuration files (<b>~/.config/pipewire</b>) and restart the PipeWire service</dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Remove all state and configuration files (equivalent to combining <b>-c</b> and <b>-p</b>)</dd> 
<dt><b>-n</b>, <b>--no-restart</b></dt> 
<dd>Do not stop or restart services after removing files</dd> 
<dt><b>-d</b>, <b>--dry-run</b></dt> 
<dd>Show which files would be deleted without actually deleting anything or restarting services</dd> 
<dt><b>-y</b>, <b>--yes</b></dt> 
<dd>Proceed without prompting for confirmation</dd>
</dl>
<h2>SPECIAL IDENTIFIERS</h2>
<p>Instead of numeric IDs, <b>wpctl</b> accepts these special identifiers for commonly used defaults:</p> <dl> 
<dt><b>@DEFAULT_SINK@</b>, <b>@DEFAULT_AUDIO_SINK@</b></dt> 
<dd>The current default audio sink (playback device)</dd> 
<dt><b>@DEFAULT_SOURCE@</b>, <b>@DEFAULT_AUDIO_SOURCE@</b></dt> 
<dd>The current default audio source (capture device)</dd> 
<dt><b>@DEFAULT_VIDEO_SOURCE@</b></dt> 
<dd>The current default video source (camera)</dd>
</dl><p>These identifiers are resolved at runtime to the appropriate node IDs.</p> <h2>EXIT STATUS</h2>
<p><b>wpctl</b> returns the following exit codes:</p> <dl> 
<dt><b>0</b></dt> 
<dd>Success</dd> 
<dt><b>1</b></dt> 
<dd>General error (e.g., invalid arguments, connection failure)</dd> 
<dt><b>2</b></dt> 
<dd>Could not connect to PipeWire</dd> 
<dt><b>3</b></dt> 
<dd>Command-specific error (e.g., object not found)</dd>
</dl><h2>EXAMPLES</h2>
<p>Display system status:</p> 
<pre>wpctl status
</pre>
<p>Set default audio sink:</p> 
<pre>wpctl set-default 42
</pre>
<p>Set volume to 75% on default sink:</p> 
<pre>wpctl set-volume @DEFAULT_SINK@ 75%
</pre>
<p>Increase volume by 5% on a specific node:</p> 
<pre>wpctl set-volume 42 5%+
</pre>
<p>Mute the default source:</p> 
<pre>wpctl set-mute @DEFAULT_SOURCE@ 1
</pre>
<p>Toggle mute on default sink:</p> 
<pre>wpctl set-mute @DEFAULT_SINK@ toggle
</pre>
<p>Inspect a device with associated objects:</p> 
<pre>wpctl inspect --associated 30
</pre>
<p>Show all WirePlumber settings:</p> 
<pre>wpctl settings
</pre>
<p>Set a specific setting:</p> 
<pre>wpctl settings bluetooth.autoswitch true
</pre>
<p>Save all current settings:</p> 
<pre>wpctl settings --save
</pre>
<p>Set log level for WirePlumber to debug:</p> 
<pre>wpctl set-log-level D
</pre>
<p>Set log level for a specific client:</p> 
<pre>wpctl set-log-level 42 W
</pre>
<p>List all audio sinks:</p> 
<pre>wpctl list audio sinks
</pre>
<p>Reset WirePlumber state (dry run):</p> 
<pre>wpctl reset --dry-run
</pre>
<p>Reset WirePlumber state and config without prompting:</p> 
<pre>wpctl reset --wireplumber-config --yes
</pre>
<p>Reset everything (WirePlumber and PipeWire state and config):</p> 
<pre>wpctl reset --all
</pre>
<h2>NOTES</h2>
<p>Object IDs can be found using the <b>status</b> command. The hierarchical display shows IDs for devices, nodes, and other objects.</p>
<p>Volume values are floating-point numbers where 1.0 represents 100% volume. Values can exceed 1.0 to introduce volume amplification.</p>
<p>When using the <b>--pid</b> option, <b>wpctl</b> will find all audio nodes associated with the specified process ID and apply the operation to all of them.</p> <h2>SEE ALSO</h2>
<p><b>wireplumber</b>(1), <b>wpexec</b>(1), <b><a href="/docs/linux/man/1-pipewire/">pipewire</a></b>(1), <b><a href="/docs/linux/man/1-pw-cli/">pw-cli</a></b>(1), <b><a href="/docs/linux/man/1-pw-dump/">pw-dump</a></b>(1)</p>
<p>WirePlumber Documentation: &lt;https://pipewire.pages.freedesktop.org/wireplumber/&gt;</p> <h2>Author</h2>
<p>The WirePlumber Developers</p> <h2>Copyright</h2>
<p>2020-2025, Collabora &amp; contributors</p>

---

title: "i3-msg(1)"
name: "i3-msg"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i3-msg/"
description: "i3-msg – send messages to i3 window manager"
---

<p>i3-msg – send messages to i3 window manager</p> <h2>SYNOPSIS</h2>
<pre><code>i3-msg [-q] [-v] [-h] [-s socket] [-t type] [-r] [message]</code></pre><h2>OPTIONS</h2>
<p><b>-q, --quiet</b></p>
<p>Only send ipc message and suppress the output of the response.</p>
<p><b>-v, --version</b></p>
<p>Display version number and exit.</p>
<p><b>-h, --help</b></p>
<p>Display a short help-message and exit.</p>
<p><b>-s, --socket</b> <i>sock_path</i></p>
<p>i3-msg will use the environment variable I3SOCK or the socket path given here. If both fail, it will try to get the socket information from the root window and then try /tmp/i3-ipc.sock before exiting with an error.</p>
<p><b>-t</b> <i>type</i></p>
<p>Send ipc message, see below. This option defaults to &quot;command&quot;.</p>
<p><b>-m</b>, <b>--monitor</b></p>
<p>Instead of exiting right after receiving the first subscribed event, wait indefinitely for all of them. Can only be used with &quot;-t subscribe&quot;. See the &quot;subscribe&quot; IPC message type below for details.</p>
<p><b>-r, --raw</b></p>
<p>Display the raw JSON reply instead of pretty-printing errors (for commands) or displaying the top-level config file contents (for GET_CONFIG).</p>
<p><b>message</b></p>
<p>Send ipc message, see below.</p> <h2>IPC MESSAGE TYPES</h2>
<p>command</p>
<p>The payload of the message is a command for i3 (like the commands you can bind to keys in the configuration file) and will be executed directly after receiving it.</p>
<p>get_workspaces</p>
<p>Gets the current workspaces. The reply will be a JSON-encoded list of workspaces.</p>
<p>get_outputs</p>
<p>Gets the current outputs. The reply will be a JSON-encoded list of outputs (see the reply section of docs/ipc, e.g. at <b>https://i3wm.org/docs/ipc.html#_receiving_replies_from_i3</b>).</p>
<p>get_tree</p>
<p>Gets the layout tree. i3 uses a tree as data structure which includes every container. The reply will be the JSON-encoded tree.</p>
<p>get_marks</p>
<p>Gets a list of marks (identifiers for containers to easily jump to them later). The reply will be a JSON-encoded list of window marks.</p>
<p>get_bar_config</p>
<p>Gets the configuration (as JSON map) of the workspace bar with the given ID. If no ID is provided, an array with all configured bar IDs is returned instead.</p>
<p>get_binding_modes</p>
<p>Gets a list of configured binding modes.</p>
<p>get_version</p>
<p>Gets the version of i3. The reply will be a JSON-encoded dictionary with the major, minor, patch and human-readable version.</p>
<p>get_config</p>
<p>Gets the currently loaded i3 configuration.</p>
<p>send_tick</p>
<p>Sends a tick to all IPC connections which subscribe to tick events.</p>
<p>subscribe</p>
<p>The payload of the message describes the events to subscribe to. Upon reception, each event will be dumped as a JSON-encoded object. See the -m option for continuous monitoring.</p> <h2>DESCRIPTION</h2>
<p>i3-msg is a sample implementation for a client using the unix socket IPC interface to i3.</p> <h3>Exit status:</h3>
<p>0: if OK, 1: if invalid syntax or unable to connect to ipc-socket 2: if i3 returned an error processing your command(s)</p> <h2>EXAMPLES</h2> <pre># Use 1-px border for current client
i3-msg &quot;border 1pixel&quot;
# You can leave out the quotes
i3-msg border normal
# Dump the layout tree
i3-msg -t get_tree
# Monitor window changes
i3-msg -t subscribe -m '[ &quot;window&quot; ]'</pre> <h2>ENVIRONMENT</h2> <h3>I3SOCK</h3>
<p>If no ipc-socket is specified on the commandline, this variable is used to determine the path, at which the unix domain socket is expected, on which to connect to i3.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-i3/">i3</a>(1)</p> <h2>AUTHOR</h2>
<p>Michael Stapelberg and contributors</p>

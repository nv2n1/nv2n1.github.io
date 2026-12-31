---

title: "pw-cli(1)"
name: "pw-cli"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pw-cli/"
description: "pw-cli – The PipeWire Command Line Interface"
---

<p>pw-cli – The PipeWire Command Line Interface</p>
 <h2>SYNOPSIS</h2>
<pre><code>pw-cli [command]</code></pre><h2>DESCRIPTION</h2>
<p>Interact with a PipeWire instance.</p>

<p>When a command is given, <b>pw-cli</b> will execute the command and exit</p>

<p>When no command is given, <b>pw-cli</b> starts an interactive session with the default PipeWire instance <i>pipewire-0</i>.</p>

<p>Connections to other, remote instances can be made. The current instance name is displayed at the prompt.</p>

<p>Note that <b>pw-cli</b> also creates a local PipeWire instance. Some commands operate on the current (remote) instance and some on the local instance, such as module loading.</p>

<p>Use the 'help' command to list the available commands.</p>
 <h2>GENERAL COMMANDS</h2>
<p><b>help | h</b></p>
<p>Show a quick help on the commands available. It also lists the aliases for many commands.</p>
<p><b>quit | q</b></p>
<p>Exit from <b>pw-cli</b></p>
<p><b>list-vars</b></p>
<p>List all currently known variables and their type. Some commands create objects that are identified with a variable.</p> <h2>MODULE MANAGEMENT</h2>
<p>Modules are loaded and unloaded in the local instance, thus the pw-cli binary itself and can add functionality or objects to the local instance. It is not possible in PipeWire to load modules in another instance.</p>

<p><b>load-module </b><i>name</i><b> [</b><i>arguments...</i><b>]</b><i></i></p>
<p>Load a module specified by its name and arguments in the local instance. For most modules it is OK to be loaded more than once.</p>
<p>This command returns a module variable that can be used to unload the module.</p>

<p>The local module is <i>not</i> visible in the remote instance. It is not possible in PipeWire to load modules in a remote instance.</p> <p><b>unload-module </b><i>module-var</i><b></b><i></i></p>
<p>Unload a module, specified by its variable.</p> <h2>OBJECT INTROSPECTION</h2>
<p><b>list-objects</b></p>
<p>List the objects of the current instance.</p>
<p>Objects are listed with their <i>id</i>, <i>type</i> and <i>version</i>.</p>

<p><b>info </b><i>id</i><b> | </b><i>all</i><b></b><i></i></p>
<p>Get information about a specific object or <i>all</i> objects.</p>
<p>Requesting info about an object will also notify you of changes.</p>
 <h2>WORKING WITH REMOTES</h2>
<p><b>connect [</b><i>remote-name</i><b>]</b><i></i></p>
<p>Connect to a remote instance and make this the new current instance.</p>
<p>If no remote name is specified, a connection is made to the default remote instance, usually <i>pipewire-0</i>.</p>

<p>The special remote name called <i>internal</i> can be used to connect to the local <b>pw-cli</b> PipeWire instance.</p>

<p>This command returns a remote var that can be used to disconnect or switch remotes.</p> <p><b>disconnect [</b><i>remote-var</i><b>]</b><i></i></p>
<p>Disconnect from a <i>remote instance</i>.</p>
<p>If no remote name is specified, the current instance is disconnected.</p> <p><b>list-remotes</b></p>
<p>List all <i>remote instances</i>.</p>
<p><b>switch-remote [</b><i>remote-var</i><b>]</b><i></i></p>
<p>Make the specified <i>remote</i> the current instance.</p>
<p>If no remote name is specified, the first instance is made current.</p> <h2>NODE MANAGEMENT</h2>
<p><b>create-node </b><i>factory-name</i><b> [</b><i>properties...</i><b>]</b><i></i></p>
<p>Create a node from a factory in the current instance.</p>
<p>Properties are key=value pairs separated by whitespace.</p>

<p>This command returns a <i>node variable</i>.</p> <p><b>export-node </b><i>node-id</i><b> [</b><i>remote-var</i><b>]</b><i></i></p>
<p>Export a node from the local instance to the specified instance. When no instance is specified, the node will be exported to the current instance.</p> <h2>DEVICE MANAGEMENT</h2>
<p><b>create-device </b><i>factory-name</i><b> [</b><i>properties...</i><b>]</b><i></i></p>
<p>Create a device from a factory in the current instance.</p>
<p>Properties are key=value pairs separated by whitespace.</p>

<p>This command returns a <i>device variable</i>.</p> <h2>LINK MANAGEMENT</h2>
<p><b>create-link </b><i>node-id</i><b> </b><i>port-id</i><b> </b><i>node-id</i><b> </b><i>port-id</i><b> [</b><i>properties...</i><b>]</b><i></i></p>
<p>Create a link between 2 nodes and ports.</p>
<p>Port <i>ids</i> and Node <i>ids</i> can be set to - to automatically select a node or a port.</p>

<p>Port <i>ids</i> can be * to automatically link matching ports ids in the nodes.</p>

<p>Properties are key=value pairs separated by whitespace.</p>

<p>This command returns one or more <i>link variables</i>.</p> <h2>GLOBALS MANAGEMENT</h2>
<p><b>destroy </b><i>object-id</i><b></b><i></i></p>
<p>Destroy a global object.</p> <h2>PARAMETER MANAGEMENT</h2>
<p><b>enum-params </b><i>object-id</i><b> </b><i>param-id</i><b></b><i></i></p>
<p>Enumerate params of an object.</p>
<p><i>param-id</i> can also be given as the param short name.</p> <p><b>set-param </b><i>object-id</i><b> </b><i>param-id</i><b> </b><i>param-json</i><b></b><i></i></p>
<p>Set param of an object.</p>
<p><i>param-id</i> can also be given as the param short name.</p> <h2>PERMISSION MANAGEMENT</h2>
<p><b>permissions </b><i>client-id</i><b> </b><i>object-id</i><b> </b><i>permission</i><b></b><i></i></p>
<p>Set permissions for a client.</p>
<p><i>object-id</i> can be <i>-1</i> to set the default permissions.</p> <p><b>get-permissions </b><i>client-id</i><b></b><i></i></p>
<p>Get permissions of a client.</p> <h2>COMMAND MANAGEMENT</h2>
<p><b>send-command </b><i>object-id</i><b></b><i></i></p>
<p>Send a command to an object.</p> <h2>AUTHORS</h2>
<p>The PipeWire Developers &lt;https://gitlab.freedesktop.org/pipewire/pipewire/issues&gt;; PipeWire is available from &lt;https://pipewire.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pipewire/">pipewire</a>(1)</b>, <b><a href="/docs/linux/man/1-pw-mon/">pw-mon</a>(1)</b>,</p>

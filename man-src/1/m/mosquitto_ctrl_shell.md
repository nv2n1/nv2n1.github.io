---
title: "mosquitto_ctrl_shell(1)"
name: "mosquitto_ctrl_shell"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mosquitto_ctrl_shell/"
description: "mosquitto_ctrl_shell – a interactive shell for configuring a Mosquitto broker instance"
---

<p>mosquitto_ctrl_shell – a interactive shell for configuring a Mosquitto broker instance</p> <h2>SYNOPSIS</h2>
<pre><code>mosquitto_ctrl [-h hostname] [-p port-number] [-u username] [-P password] [-i client-id] [--cafile file] [--capath dir] [--cert file --key file]</code></pre><h2>DESCRIPTION</h2>
<p><b>mosquitto_ctrl</b> is a tool for helping configure a Mosquitto broker instance.</p>
<p>This man page describes how to use the interactive shell. For information on the pure command line mode, see <b>mosquitto_ctrl</b>(1). The interactive shell makes most operations very straightforward and is recommended for ease of use.</p>
<p>To run in interactive mode, run <b>mosquitto_ctrl</b> with no module or command, i.e. with at most the set of options described in the synopsis above. The shell will start and you will be presented with a prompt.</p> <h2>ENCRYPTED CONNECTIONS</h2>
<p><b>mosquitto_ctrl</b> supports TLS encrypted connections. It is strongly recommended that you use an encrypted connection for all remote use of mosquitto_ctrl.</p>
<p>To enable TLS connections, connect using the <b>mqtts://</b> or <b>wss://</b> scheme inside the shell, or use either <b>--cafile</b> or <b>--capath</b> when starting mosquitto_ctrl on the command line - this also allows custom CA certificates to be used.</p>
<p>Client certificates may be used for additional security. To enable this, use the <b>--cert</b> and <b>--key</b> options.</p> <h2>EXAMPLE SHELL WORKFLOW</h2>
<p><b>Example 1. </b></p>
<p>The typical workflow for using the interactive shell is to configure authentication and connect to a broker, then switch to the mode you are interested in and run its commands. For example, to create a new group in the dynamic-security plugin:</p>
 <pre>$ mosquitto_ctrl
mosquitto_ctrl shell v2.1.0
&gt; auth
username: admin
password:
&gt; connect mqtt://localhost
mqtt://localhost:1883&gt; dynsec
mqtt://localhost:1883|dynsec&gt; createGroup newgroup
OK</pre> <h2>SHELL BEHAVIOUR</h2>
<p>The interactive shell operates in a set of different modes which have different commands available. The shell has tab completion for the commands and their arguments, where possible. It should usually be possible to press the tab key twice to be able to be shown a list of the currently available commmands or arguments.</p>
<p>The shell has a history of commands that can be accessed by pressing the up and down arrow keys. The history is not saved to disk.</p>
<p>Help can be obtained for any command by typing <b>help</b> followed by the command name. For example: <b>help createGroup</b>.</p>
<p>The different modes are:</p>
<p><b>Pre-connection</b></p>
<p>In this mode it is possible to set the authentication details, connect to a broker, read help and exit.</p>
<p><b>Post-connection</b></p>
<p>In this mode, mosquitto_ctrl is connected to a broker and you can switch between different control modules, view help or exit.</p>
<p><b>dynsec</b></p>
<p>Allows you to create, delete, and modify users, groups, roles, and ACLs.</p>
<p><b>broker</b></p>
<p>Allows you to view listener and plugin information.</p> <h2>AUTHENTICATION</h2>
<p><b>mosquitto_ctrl</b> supports authentication via username and password, or via x509 client certificates. If you are using username and password authentication, then you must set the username and password before connecting. This can be done in one of two ways. The first is by using the <b>-u</b> and <b>-P</b> options on the command line. The second is by using the <b>auth</b> command in the shell.</p>
<p>Authentication in the shell can done in one of two ways. The first is by using the <b>auth</b> command, which will then prompt for a username and password. The second is by using the <b>auth</b> <i>username</i> command, which will then prompt for a password.</p> <h2>CONNECTION</h2>
<p>To connect to a broker, use the <b>connect</b> command.</p>

<p>•Connect to the broker at localhost on port 1883.</p> <pre>&gt; connect</pre> 
<p>•Connect to a specific broker using the default port 1883.</p> <pre>&gt; connect mqtt://test.mosquitto.org</pre> 
<p>•Connect to a specific broker using the specific port 1884.</p> <pre>&gt; connect mqtt://test.mosquitto.org:1884</pre> 
<p>•Connect to a specific broker using TLS.</p> <pre>&gt; connect mqtts://test.mosquitto.org</pre> 
<p>•Connect to a specific broker using websockets.</p> <pre>&gt; connect ws://test.mosquitto.org</pre> 
<p>•Connect to a specific broker using websockets over TLS.</p> <pre>&gt; connect wss://test.mosquitto.org</pre> <p>If the <b>-h</b> option is used on the command line, the shell will immediately attempt to connect to the host specified.</p> <h2>DYNAMIC-SECURITY MODE</h2>
<p>Once connected, you can use the command <b>dynsec</b> to switch to the dynamic-security mode. This will only work if the broker has the dynamic-security plugin loaded, and you have permission to use it.</p>
<p>The dynamic-security mode has commands to create, delete, and modify users, groups, roles, and ACLs. The commands can be discovered by pressing the tab key twice. Usernames, group names, and role names can be auto-completed for the appropriate commands by pressing the tab key. Help is available for each command by using <b>help</b> followed by the command name.</p>
<p>To leave the dynamic-security mode, use the <b>return</b> command, or use the <b>exit</b> command to exit the shell.</p> <h2>BROKER MODE</h2>
<p>Use the command <b>broker</b> to switch to the broker mode. This will only work if the broker has the <b>enable_control_api</b> option set to true.</p>
<p>The broker mode has the commands <b>listListeners</b>, to show currently configured listener configuration, and <b>listPlugins</b>, to show currently loaded plugins.</p>
<p>To leave the broker mode, use the <b>return</b> command, or use the <b>exit</b> command to exit the shell.</p> <h2>CONNECTION OPTIONS</h2>
<p>The options below may be given on the command line</p>
<p><b>--cafile</b></p>
<p>Define the path to a file containing PEM encoded CA certificates that are trusted. Used to enable SSL communication.</p><p>See also <b>--capath</b></p> <p><b>--capath</b></p>
<p>Define the path to a directory containing PEM encoded CA certificates that are trusted. Used to enable SSL communication.</p><p>For <b>--capath</b> to work correctly, the certificate files must have &quot;.crt&quot; as the file ending and you must run &quot;openssl rehash &lt;path to capath&gt;&quot; each time you add/remove a certificate.</p>
<p>See also <b>--cafile</b></p> <p><b>--cert</b></p>
<p>Define the path to a file containing a PEM encoded certificate for this client, if required by the server.</p><p>See also <b>--key</b> and the Encrypted Connections section.</p> <p><b>--ciphers</b></p>
<p>An openssl compatible list of TLS ciphers to support in the client. See <b>ciphers</b>(1) for more information.</p>
<p><b>--help</b></p>
<p>Display usage information.</p>
<p><b>-h</b>, <b>--host</b></p>
<p>Specify the host to connect to. Defaults to localhost.</p>
<p><b>-i</b>, <b>--id</b></p>
<p>The id to use for this client. If not given, a client id will be generated depending on the MQTT version being used. For v3.1.1/v3.1, the client generates a client id in the format <b>mosq-XXXXXXXXXXXXXXXXXX</b>, where the <b>X</b> are replaced with random alphanumeric characters. For v5.0, the client sends a zero length client id, and the server will generate a client id for the client.</p>
<p><b>--key</b></p>
<p>Define the path to a file containing a PEM encoded private key for this client, carrying out mutual TLS with the server.</p><p>See also <b>--cert</b> and the Encrypted Connections section.</p> <p><b>-p</b>, <b>--port</b></p>
<p>Connect to the port specified. If not given, the default of 1883 for plain MQTT or 8883 for MQTT over TLS will be used.</p>
<p><b>-u</b>, <b>--username</b></p>
<p>Provide a username to be used for authenticating with the broker.</p><p>See also the <b>--pw</b> argument.</p> <h2>EXIT STATUS</h2>
<p>mosquitto_ctrl returns zero on success, or non-zero on error.</p> <h2>BUGS</h2>
<p><b>mosquitto</b> bug information can be found at <b>https://github.com/eclipse-mosquitto/mosquitto/issues</b></p> <h2>SEE ALSO</h2>
<p><b>mosquitto</b>(7), <b><a href="/docs/linux/man/7-mqtt/">mqtt</a></b>(7), <b>mosquitto_ctrl</b>(1), <b>mosquitto_rr</b>(1), <b><a href="/docs/linux/man/1-mosquitto_pub/">mosquitto_pub</a></b>(1), <b><a href="/docs/linux/man/1-mosquitto_sub/">mosquitto_sub</a></b>(1), <b><a href="/docs/linux/man/8-mosquitto/">mosquitto</a></b>(8), <b><a href="/docs/linux/man/3-libmosquitto/">libmosquitto</a></b>(3), <b><a href="/docs/linux/man/7-mosquitto-tls/">mosquitto-tls</a></b>(7)</p> <h2>AUTHOR</h2>
<p>Roger Light &lt;roger@atchoo.org&gt;</p>

---
title: "stonith_admin(8)"
name: "stonith_admin"
section: "8"
letter: "s"
url: "/docs/linux/man/8-stonith_admin/"
description: "Pacemaker – Part of the Pacemaker cluster resource manager"
---

<p>Pacemaker – Part of the Pacemaker cluster resource manager</p> <h2>SYNOPSIS</h2>
<pre><code>stonith_admin &lt;command&gt; [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>stonith_admin - Access the Pacemaker fencing API</p> <h2>OPTIONS</h2> <h3>Help Options:</h3>
<dl> 
<dt>-?, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-output</b></dt> 
<dd>Show output help</dd> 
<dt><b>--help-definition</b></dt> 
<dd>Show device definition help</dd> 
<dt><b>--help-queries</b></dt> 
<dd>Show query help</dd> 
<dt><b>--help-fence</b></dt> 
<dd>Show fence help</dd> 
<dt><b>--help-additional</b></dt> 
<dd>Show additional options</dd>
</dl> <h3>Output Options:</h3>
<dl> 
<dt><b>--output-as</b>=<i>FORMAT</i></dt> 
<dd>Specify output format as one of: text (default), html, xml</dd> 
<dt><b>--output-to</b>=<i>DEST</i></dt> 
<dd>Specify file name for output (or &quot;-&quot; for stdout)</dd> 
<dt><b>--html-cgi</b></dt> 
<dd>Add CGI headers (requires <b>--output-as</b>=<i>html</i>)</dd> 
<dt><b>--html-stylesheet</b>=<i>URI</i></dt> 
<dd>Link to an external stylesheet (requires <b>--output-as</b>=<i>html</i>)</dd> 
<dt><b>--html-title</b>=<i>TITLE</i></dt> 
<dd>Specify a page title (requires <b>--output-as</b>=<i>html</i>)</dd>
</dl> <h3>Device Definition Commands:</h3>
<dl> 
<dt><b>-R</b>, <b>--register</b>=<i>DEVICE</i></dt> 
<dd>Register the named stonith device. Requires: <b>--agent</b>. Optional: <b>--option</b>, <b>--env-option</b>.</dd> 
<dt><b>-D</b>, <b>--deregister</b>=<i>DEVICE</i></dt> 
<dd>De-register the named stonith device.</dd> 
<dt><b>-r</b>, <b>--register-level</b>=<i>TARGET</i></dt> 
<dd>Register a stonith level for the named target, specified as one of NAME, @PATTERN, or ATTR=VALUE. Requires: <b>--index</b> and one or more <b>--device</b> entries.</dd> 
<dt><b>-d</b>, <b>--deregister-level</b>=<i>TARGET</i></dt> 
<dd>Unregister a stonith level for the named target, specified as for <b>--register-level</b>. Requires: <b>--index</b></dd>
</dl> <h3>Queries:</h3>
<dl> 
<dt><b>-l</b>, <b>--list</b>=<i>HOST</i></dt> 
<dd>List devices that can terminate the specified host. Optional: <b>--timeout</b></dd> 
<dt><b>-L</b>, <b>--list-registered</b></dt> 
<dd>List all registered devices. Optional: <b>--timeout</b>.</dd> 
<dt><b>-I</b>, <b>--list-installed</b></dt> 
<dd>List all installed devices. Optional: <b>--timeout</b>.</dd> 
<dt><b>-s</b>, <b>--list-targets</b>=<i>DEVICE</i></dt> 
<dd>List the targets that can be fenced by the named device. Optional: <b>--timeout</b>.</dd> 
<dt><b>-M</b>, <b>--metadata</b></dt> 
<dd>Show agent metadata. Requires: <b>--agent</b>. Optional: <b>--timeout</b>.</dd> 
<dt><b>-Q</b>, <b>--query</b>=<i>DEVICE</i></dt> 
<dd>Check the named device's status. Optional: <b>--timeout</b>.</dd> 
<dt><b>-H</b>, <b>--history</b>=<i>NODE</i></dt> 
<dd>Show last successful fencing operation for named node (or '*' for all nodes). Optional: <b>--timeout</b>, <b>--cleanup</b>, <b>--quiet</b> (show only the operation's epoch timestamp), <b>--verbose</b> (show all recorded and pending operations), <b>--broadcast</b> (update history from all nodes available).</dd> 
<dt><b>-h</b>, <b>--last</b>=<i>NODE</i></dt> 
<dd>Indicate when the named node was last fenced. Optional: <b>--as-node-id</b>.</dd> 
<dt><b>-K</b>, <b>--validate</b></dt> 
<dd>Validate a fence device configuration. Requires: <b>--agent</b>. Optional: <b>--option</b>, <b>--env-option</b>, <b>--quiet</b> (print no output, only return status).</dd>
</dl> <h3>Fencing Commands:</h3>
<dl> 
<dt><b>-F</b>, <b>--fence</b>=<i>HOST</i></dt> 
<dd>Fence named host. Optional: <b>--timeout</b>, <b>--tolerance</b>, <b>--delay</b>.</dd> 
<dt><b>-U</b>, <b>--unfence</b>=<i>HOST</i></dt> 
<dd>Unfence named host. Optional: <b>--timeout</b>, <b>--tolerance</b>, <b>--delay</b>.</dd> 
<dt><b>-B</b>, <b>--reboot</b>=<i>HOST</i></dt> 
<dd>Reboot named host. Optional: <b>--timeout</b>, <b>--tolerance</b>, <b>--delay</b>.</dd> 
<dt><b>-C</b>, <b>--confirm</b>=<i>HOST</i></dt> 
<dd>Tell cluster that named host is now safely down.</dd>
</dl> <h3>Additional Options:</h3>
<dl> 
<dt><b>-c</b>, <b>--cleanup</b></dt> 
<dd>Cleanup wherever appropriate. Requires <b>--history</b>.</dd> 
<dt><b>-b</b>, <b>--broadcast</b></dt> 
<dd>Broadcast wherever appropriate.</dd> 
<dt><b>-a</b>, <b>--agent</b>=<i>AGENT</i></dt> 
<dd>The agent to use (for example, fence_xvm; with <b>--register</b>, <b>--metadata</b>, <b>--validate</b>).</dd> 
<dt><b>-o</b>, <b>--option</b>=<i>PARAM</i></dt> 
<dd>Specify a device configuration parameter as NAME=VALUE (may be specified multiple times; with <b>--register</b>, <b>--validate</b>).</dd> 
<dt><b>-e</b>, <b>--env-option</b>=<i>PARAM</i></dt> 
<dd>Specify a device configuration parameter with the specified name, using the value of the environment variable of the same name prefixed with OCF_RESKEY_ (may be specified multiple times; with <b>--register</b>, <b>--validate</b>).</dd> 
<dt><b>-T</b>, <b>--tag</b>=<i>TAG</i></dt> 
<dd>Identify fencing operations in logs with the specified tag; useful when multiple entities might invoke stonith_admin (used with most commands).</dd> 
<dt><b>-v</b>, <b>--device</b>=<i>DEVICE</i></dt> 
<dd>Device ID (with <b>--register-level</b>, device to associate with a given host and level; may be specified multiple times) (with <b>--validate</b>, name to use to load CIB secrets).</dd> 
<dt><b>-i</b>, <b>--index</b>=<i>LEVEL</i></dt> 
<dd>The stonith level (1-9) (with <b>--register-level</b>, <b>--deregister-level</b>).</dd> 
<dt><b>-t</b>, <b>--timeout</b>=<i>SECONDS</i></dt> 
<dd>Operation timeout in seconds (default 120; used with most commands).</dd> 
<dt><b>-y</b>, <b>--delay</b>=<i>SECONDS</i></dt> 
<dd>Apply a fencing delay in seconds. Any static/random delays from pcmk_delay_base/max will be added, otherwise all disabled with the value <b>-1</b> (default 0; with <b>--fence</b>, <b>--reboot</b>, <b>--unfence</b>).</dd> 
<dt><b>-n</b>, <b>--as-node-id</b></dt> 
<dd>(Advanced) The supplied node is the corosync node ID (with <b>--last</b>).</dd> 
<dt><b>--tolerance</b>=<i>SECONDS</i></dt> 
<dd>(Advanced) Do nothing if an equivalent <b>--fence</b> request succeeded less than this many seconds earlier (with <b>--fence</b>, <b>--unfence</b>, <b>--reboot</b>).</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt>-$, <b>--version</b></dt> 
<dd>Display software version and exit</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Increase debug output (may be specified multiple times)</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Be less descriptive in output.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Andrew Beekhof and the Pacemaker project contributors</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://bugs.clusterlabs.org/enter_bug.cgi?product=Pacemaker</p>

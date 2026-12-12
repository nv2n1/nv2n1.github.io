---
title: "stonith_admin(8)"
name: "stonith_admin"
section: "8"
letter: "s"
url: "/docs/linux/man/8-stonith_admin/"
description: "Pacemaker – Part of the Pacemaker cluster resource manager"
---

<p>Pacemaker &#8211; Part of the Pacemaker cluster resource manager</p>
<h2>Synopsis</h2>
<p><code>stonith_admin</code> <i>mode </i>[<i>options</i>]</p>
<h2>Description</h2>
<p>stonith_admin &#8211; Provides access to the stonith-ng API. </p>
<p> Allows the administrator to add/remove/list devices, check device and host status and fence hosts</p>
<h2>Options</h2>
<dl>
<dt>-?, <code>--help</code></dt>
<dd>This text</dd>
<dt>-$, <code>--version</code></dt>
<dd>Version information</dd>
<dt><code>-V</code>, <code>--verbose</code></dt>
<dd>Increase debug output</dd>
<dt><code>-q</code>, <code>--quiet</code></dt>
<dd>Print only essential output</dd></dl>
<h3>Commands:</h3>
<dl>
<dt><code>-l</code>, <code>--list</code>=<i>value</i></dt>
<dd>List devices that can terminate the specified host</dd>
<dt><code>-L</code>, <code>--list-registered</code></dt>
<dd>List all registered devices</dd>
<dt><code>-I</code>, <code>--list-installed</code></dt>
<dd>List all installed devices</dd>
<dt> <code>-M</code>, <code>--metadata</code> Check the device&#8217;s metadata</dt>
<dt><code>-Q</code>, <code>--query</code>=<i>value</i></dt>
<dd>Check the device&#8217;s status</dd>
<dt><code>-F</code>, <code>--fence</code>=<i>value</i></dt>
<dd>Fence the named host</dd>
<dt><code>-U</code>, <code>--unfence</code>=<i>value</i></dt>
<dd>Unfence the named host</dd>
<dt><code>-B</code>, <code>--reboot</code>=<i>value</i></dt>
<dd>Reboot the named host</dd>
<dt><code>-C</code>, <code>--confirm</code>=<i>value</i></dt>
<dd>Confirm the named host is now safely down</dd>
<dt><code>-H</code>, <code>--history</code>=<i>value</i></dt>
<dd>Retrieve last fencing operation for specified node (or &#8216;*&#8217; for all)</dd>
<dt><code>-h</code>, <code>--last</code>=<i>value</i></dt>
<dd>Indicate when the named node was last fenced. Optional: <code>--as-node-id</code></dd>
<dt><code>-R</code>, <code>--register</code>=<i>value</i></dt>
<dd>Register the named stonith device. Requires: <code>--agent</code>, optional: <code>--option</code></dd>
<dt> <code>-D</code>, <code>--deregister</code>=<i>value</i> De-register the named stonith device</dt>
<dt><code>-r</code>, <code>--register-level</code>=<i>value</i></dt>
<dd>Register a stonith level for the named target, specified as one of:</dd>
<dd>NAME, @PATTERN, or ATTR=VALUE. Requires: <code>--index</code>, one or more <code>--device</code> entries</dd>
<dt><code>-d</code>, <code>--deregister-level</code>=<i>value</i></dt>
<dd>De-register a stonith level for the named target</dd>
<dd>Target is specified as for <code>--register-level</code>. Requires: <code>--index</code></dd></dl>
<h3>Options and modifiers:</h3>
<dl>
<dt><code>-a</code>, <code>--agent</code>=<i>value</i></dt>
<dd>The agent (eg. fence_xvm) to instantiate when calling with <code>--register</code></dd>
<dt> <code>-e</code>, <code>--env-option</code>=<i>value</i></dt>
<dt> <code>-o</code>, <code>--option</code>=<i>value</i></dt>
<dt><code>-T</code>, <code>--tag</code>=<i>value</i></dt>
<dd>Identify fencing operations with the specified tag.</dd>
<dd>Useful when there are multiple entities that might be invoking <a href="/docs/linux/man/8-stonith_admin/">stonith_admin</a>(8)</dd>
<dt><code>-v</code>, <code>--device</code>=<i>value</i></dt>
<dd>A device to associate with a given host and stonith level</dd>
<dt><code>-i</code>, <code>--index</code>=<i>value</i></dt>
<dd>The stonith level (1-9)</dd>
<dt><code>-t</code>, <code>--timeout</code>=<i>value</i></dt>
<dd>Operation timeout in seconds</dd>
<dt><code>-n</code>, <code>--as-node-id</code></dt>
<dd>(Advanced) The supplied node is the corosync nodeid (Only for use with <code>--last</code>)</dd>
<dt><code>--tolerance</code>=<i>value</i></dt>
<dd>(Advanced) Do nothing if an equivalent <code>--fence</code> request succeeded less than N seconds earlier</dd>
<dt> <code>-L</code>, <code>--list-all</code> legacy alias for <code>--list-registered</code></dt></dl>
<h2>Author</h2>
<dd>Written by Andrew Beekhof</dd>
<h2>Reporting Bugs</h2>
<p>Report bugs to pacemaker [at] oss.clusterlabs.org</p>

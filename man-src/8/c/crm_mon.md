---
title: "crm_mon(8)"
name: "crm_mon"
section: "8"
letter: "c"
url: "/docs/linux/man/8-crm_mon/"
description: "Pacemaker – Part of the Pacemaker cluster resource manager"
---

<p>Pacemaker &#8211; Part of the Pacemaker cluster resource manager</p>
<h2>Synopsis</h2>
<p><code>crm_mon</code> <i>mode </i>[<i>options</i>]</p>
<h2>Description</h2>
<p>crm_mon &#8211; Provides a summary of cluster&#8217;s current state. </p>
<p> Outputs varying levels of detail in a number of different formats.</p>
<h2>Options</h2>
<dl>
<dt>-?, <code>--help</code></dt>
<dd>This text</dd>
<dt>-$, <code>--version</code></dt>
<dd>Version information</dd>
<dt><code>-V</code>, <code>--verbose</code></dt>
<dd>Increase debug output</dd>
<dt><code>-Q</code>, <code>--quiet</code></dt>
<dd>Display only essential output</dd></dl>
<h3>Modes:</h3>
<dl>
<dt><code>-h</code>, <code>--as-html</code>=<i>value</i></dt>
<dd>Write cluster status to the named html file</dd>
<dt><code>-X</code>, <code>--as-xml</code></dt>
<dd>Write cluster status as xml to stdout. This will enable one-shot mode.</dd>
<dt><code>-w</code>, <code>--web-cgi</code></dt>
<dd>Web mode with output suitable for cgi</dd>
<dt><code>-s</code>, <code>--simple-status</code></dt>
<dd>Display the cluster status once as a simple one line output (suitable for nagios)</dd></dl>
<h3>Display Options:</h3>
<dl>
<dt><code>-n</code>, <code>--group-by-node</code></dt>
<dd>Group resources by node</dd>
<dt><code>-r</code>, <code>--inactive</code></dt>
<dd>Display inactive resources</dd>
<dt><code>-f</code>, <code>--failcounts</code></dt>
<dd>Display resource fail counts</dd>
<dt><code>-o</code>, <code>--operations</code></dt>
<dd>Display resource operation history</dd>
<dt><code>-t</code>, <code>--timing-details</code></dt>
<dd>Display resource operation history with timing details</dd>
<dt><code>-c</code>, <code>--tickets</code></dt>
<dd>Display cluster tickets</dd>
<dt><code>-W</code>, <code>--watch-fencing</code></dt>
<dd>Listen for fencing events. For use with <code>--external-agent</code>, <code>--mail-to</code> and/or <code>--snmp-traps</code> where supported</dd>
<dt><code>-L</code>, <code>--neg-locations</code>[=<i>value</i>]</dt>
<dd>Display negative location constraints [optionally filtered by id prefix]</dd>
<dt><code>-A</code>, <code>--show-node-attributes</code></dt>
<dd>Display node attributes</dd>
<dt><code>-D</code>, <code>--hide-headers</code></dt>
<dd>Hide all headers</dd>
<dt><code>-R</code>, <code>--show-detail</code></dt>
<dd>Show more details (node IDs, individual clone instances)</dd>
<dt><code>-b</code>, <code>--brief</code></dt>
<dd>Brief output</dd>
<dt><code>-j</code>, <code>--pending</code></dt>
<dd>Display pending state if &#8216;record-pending&#8217; is enabled</dd></dl>
<h3>Additional Options:</h3>
<dl>
<dt><code>-i</code>, <code>--interval</code>=<i>value</i></dt>
<dd>Update frequency in seconds</dd>
<dt><code>-1</code>, <code>--one-shot</code></dt>
<dd>Display the cluster status once on the console and exit</dd>
<dt><code>-N</code>, <code>--disable-ncurses</code></dt>
<dd>Disable the use of ncurses</dd>
<dt><code>-d</code>, <code>--daemonize</code></dt>
<dd>Run in the background as a daemon</dd>
<dt><code>-p</code>, <code>--pid-file</code>=<i>value</i></dt>
<dd>(Advanced) Daemon pid file location</dd>
<dt><code>-E</code>, <code>--external-agent</code>=<i>value</i></dt>
<dd>A program to run when resource operations take place.</dd>
<dt> <code>-e</code>, <code>--external-recipient</code>=<i>value</i> A recipient for your program (assuming you want the program to send something to someone).</dt></dl>
<h2>Examples</h2>
<dd>Display the cluster status on the console with updates as they occur:</dd>
<dl>
<dd># crm_mon</dd></dl>
<p> Display the cluster status on the console just once then exit:</p>
<dl>
<dd># crm_mon -1</dd></dl>
<p> Display your cluster status, group resources by node, and include inactive resources in the list:</p>
<dl>
<dd># crm_mon &#8211;group-by-node &#8211;inactive</dd></dl>
<p> Start crm_mon as a background daemon and have it write the cluster status to an HTML file:</p>
<dl>
<dd># crm_mon &#8211;daemonize &#8211;as-html /path/to/docroot/filename.html</dd></dl>
<p> Start crm_mon and export the current cluster status as xml to stdout, then exit.:</p>
<dl>
<dd># crm_mon &#8211;as-xml</dd></dl>
<h2>Author</h2>
<p>Written by Andrew Beekhof</p>
<h2>Reporting Bugs</h2>
<p>Report bugs to pacemaker [at] oss.clusterlabs.org</p>

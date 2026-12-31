---
title: "crm_mon(8)"
name: "crm_mon"
section: "8"
letter: "c"
url: "/docs/linux/man/8-crm_mon/"
description: "Pacemaker – Part of the Pacemaker cluster resource manager"
---

<p>Pacemaker – Part of the Pacemaker cluster resource manager</p> <h2>SYNOPSIS</h2>
<pre><code>crm_mon [options]</code></pre><h2>DESCRIPTION</h2>
<p>Provides a summary of cluster's current state.</p>
<p>Outputs varying levels of detail in a number of different formats.</p> <h2>OPTIONS</h2> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-output</b></dt> 
<dd>Show output help</dd> 
<dt><b>--help-display</b></dt> 
<dd>Show display options</dd> 
<dt><b>--help-additional</b></dt> 
<dd>Show additional options</dd> 
<dt><b>--help-deprecated</b></dt> 
<dd>Show deprecated options</dd>
</dl> <h3>Output Options:</h3>
<dl> 
<dt><b>--output-as</b>=<i>FORMAT</i></dt> 
<dd>Specify output format as one of: console (default), html, text, xml, none</dd> 
<dt><b>--output-to</b>=<i>DEST</i></dt> 
<dd>Specify file name for output (or &quot;-&quot; for stdout)</dd> 
<dt><b>--html-cgi</b></dt> 
<dd>Add CGI headers (requires <b>--output-as</b>=<i>html</i>)</dd> 
<dt><b>--html-stylesheet</b>=<i>URI</i></dt> 
<dd>Link to an external stylesheet (requires <b>--output-as</b>=<i>html</i>)</dd> 
<dt><b>--html-title</b>=<i>TITLE</i></dt> 
<dd>Specify a page title (requires <b>--output-as</b>=<i>html</i>)</dd>
</dl> <h3>Display Options:</h3>
<dl> 
<dt><b>-I</b>, <b>--include</b>=<i>SECTION</i>(s)</dt> 
<dd>A list of sections to include in the output. See `Output Control` help for more information.</dd> 
<dt><b>-U</b>, <b>--exclude</b>=<i>SECTION</i>(s)</dt> 
<dd>A list of sections to exclude from the output. See `Output Control` help for more information.</dd> 
<dt><b>--node</b>=<i>NODE</i></dt> 
<dd>When displaying information about nodes, show only what's related to the given node, or to all nodes tagged with the given tag</dd> 
<dt><b>--resource</b>=<i>RSC</i></dt> 
<dd>When displaying information about resources, show only what's related to the given resource, or to all resources tagged with the given tag</dd> 
<dt><b>-n</b>, <b>--group-by-node</b></dt> 
<dd>Group resources by node</dd> 
<dt><b>-r</b>, <b>--inactive</b></dt> 
<dd>Display inactive resources</dd> 
<dt><b>-f</b>, <b>--failcounts</b></dt> 
<dd>Display resource fail counts</dd> 
<dt><b>-o</b>, <b>--operations</b></dt> 
<dd>Display resource operation history</dd> 
<dt><b>-t</b>, <b>--timing-details</b></dt> 
<dd>Display resource operation history with timing details</dd> 
<dt><b>-c</b>, <b>--tickets</b></dt> 
<dd>Display cluster tickets</dd> 
<dt><b>-m</b>, <b>--fence-history</b>=<i>LEVEL</i></dt> 
<dd>Show fence history: 0=off, 1=failures and pending (default without option), 2=add successes (default without value for option), 3=show full history without reduction to most recent of each flavor</dd> 
<dt><b>-L</b>, <b>--neg-locations</b></dt> 
<dd>Display negative location constraints [optionally filtered by id prefix]</dd> 
<dt><b>-A</b>, <b>--show-node-attributes</b></dt> 
<dd>Display node attributes</dd> 
<dt><b>-D</b>, <b>--hide-headers</b></dt> 
<dd>Hide all headers</dd> 
<dt><b>-R</b>, <b>--show-detail</b></dt> 
<dd>Show more details (node IDs, individual clone instances)</dd> 
<dt><b>--show-description</b></dt> 
<dd>Show resource descriptions</dd> 
<dt><b>-b</b>, <b>--brief</b></dt> 
<dd>Brief output</dd>
</dl> <h3>Additional Options:</h3>
<dl> 
<dt><b>-i</b>, <b>--interval</b>=<i>TIMESPEC</i></dt> 
<dd>Update frequency (default is 5 seconds). Note: When run interactively on a live cluster, the display will be updated automatically whenever the cluster configuration or status changes.</dd> 
<dt><b>-1</b>, <b>--one-shot</b></dt> 
<dd>Display the cluster status once and exit</dd> 
<dt><b>-d</b>, <b>--daemonize</b></dt> 
<dd>Run in the background as a daemon. Requires at least one of <b>--output-to</b> and <b>--external-agent</b>.</dd> 
<dt><b>-p</b>, <b>--pid-file</b>=<i>FILE</i></dt> 
<dd>(Advanced) Daemon pid file location</dd> 
<dt><b>-E</b>, <b>--external-agent</b>=<i>FILE</i></dt> 
<dd>A program to run when resource operations take place</dd> 
<dt><b>-e</b>, <b>--external-recipient</b>=<i>RCPT</i></dt> 
<dd>A recipient for your program (assuming you want the program to send something to someone).</dd> 
<dt><b>-W</b>, <b>--watch-fencing</b></dt> 
<dd>Listen for fencing events. For use with <b>--external-agent</b>.</dd>
</dl> <h3>Deprecated Options:</h3>
<dl> 
<dt><b>-X</b>, <b>--as-xml</b></dt> 
<dd>Write cluster status as XML to stdout. This will enable one-shot mode. Use <b>--output-as</b>=<i>xml</i> instead.</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt>-$, <b>--version</b></dt> 
<dd>Display software version and exit</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Increase debug output (may be specified multiple times)</dd> 
<dt><b>-Q</b>, <b>--quiet</b></dt> 
<dd>Be less descriptive in output.</dd>
</dl> <h2>NOTES</h2>
<p>Time Specification:</p>
<p>The TIMESPEC in any command line option can be specified in many different formats. It can be an integer number of seconds, a number plus units (us/usec/ms/msec/s/sec/m/min/h/hr), or an ISO 8601 period specification.</p> <h2>OUTPUT CONTROL</h2>
<p>By default, a particular set of sections are written to the output destination. The default varies based on the output format: XML includes all sections by default, while other output formats include less. This set can be modified with the <b>--include</b> and <b>--exclude</b> command line options. Each option may be passed multiple times, and each can specify a comma-separated list of sections. The options are applied to the default set, in order from left to right as they are passed on the command line. For a list of valid sections, pass <b>--include</b>=<i>list</i> or <b>--exclude</b>=<i>list</i>.</p> <h2>INTERACTIVE USE</h2>
<p>When run interactively, crm_mon can be told to hide and show various sections of output. To see a help screen explaining the options, press '?'. Any key stroke aside from those listed will cause the screen to refresh.</p> <h2>EXAMPLES</h2>
<p>Display the cluster status on the console with updates as they occur:</p>
<dl> 
 
<dd>crm_mon</dd>
</dl>
<p>Display the cluster status once and exit:</p>
<dl> 
 
<dd>crm_mon -1</dd>
</dl>
<p>Display the cluster status, group resources by node, and include inactive resources in the list:</p>
<dl> 
 
<dd>crm_mon --group-by-node --inactive</dd>
</dl>
<p>Start crm_mon as a background daemon and have it write the cluster status to an HTML file:</p>
<dl> 
 
<dd>crm_mon --daemonize --output-as html --output-to /path/to/docroot/filename.html</dd>
</dl>
<p>Display the cluster status as XML:</p>
<dl> 
 
<dd>crm_mon --output-as xml</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Andrew Beekhof and the Pacemaker project contributors</p>

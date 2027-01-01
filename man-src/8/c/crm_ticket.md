---
title: "crm_ticket(8)"
name: "crm_ticket"
section: "8"
letter: "c"
url: "/docs/linux/man/8-crm_ticket/"
description: "Pacemaker – Part of the Pacemaker cluster resource manager"
---

<p>Pacemaker – Part of the Pacemaker cluster resource manager</p> <h2>SYNOPSIS</h2>
<pre><code>crm_ticket &lt;query&gt;|&lt;command&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p>Perform tasks related to cluster tickets</p>
<p>Allows ticket attributes to be queried, modified and deleted.</p> <h2>OPTIONS</h2> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-output</b></dt> 
<dd>Show output help</dd> 
<dt><b>--help-queries</b></dt> 
<dd>Show queries</dd> 
<dt><b>--help-commands</b></dt> 
<dd>Show command options</dd> 
<dt><b>--help-advanced</b></dt> 
<dd>Show advanced options</dd> 
<dt><b>--help-additional</b></dt> 
<dd>Show additional options</dd> 
<dt><b>--help-deprecated</b></dt> 
<dd>Show deprecated options</dd>
</dl> <h3>Output Options:</h3>
<dl> 
<dt><b>--output-as</b>=<i>FORMAT</i></dt> 
<dd>Specify output format as one of: text (default), xml</dd> 
<dt><b>--output-to</b>=<i>DEST</i></dt> 
<dd>Specify file name for output (or &quot;-&quot; for stdout)</dd>
</dl> <h3>Queries:</h3>
<dl> 
<dt><b>-l</b>, <b>--info</b></dt> 
<dd>Display the information of ticket(s)</dd> 
<dt><b>-L</b>, <b>--details</b></dt> 
<dd>Display the details of ticket(s)</dd> 
<dt><b>-w</b>, <b>--raw</b></dt> 
<dd>Display the IDs of ticket(s)</dd> 
<dt><b>-q</b>, <b>--query-xml</b></dt> 
<dd>Query the XML of ticket(s)</dd> 
<dt><b>-c</b>, <b>--constraints</b></dt> 
<dd>Display the rsc_ticket constraints that apply to ticket(s)</dd>
</dl> <h3>Commands:</h3>
<dl> 
<dt><b>-g</b>, <b>--grant</b></dt> 
<dd>Grant a ticket to this cluster site</dd> 
<dt><b>-r</b>, <b>--revoke</b></dt> 
<dd>Revoke a ticket from this cluster site</dd> 
<dt><b>-s</b>, <b>--standby</b></dt> 
<dd>Tell this cluster site this ticket is standby</dd> 
<dt><b>-a</b>, <b>--activate</b></dt> 
<dd>Tell this cluster site this ticket is active</dd>
</dl> <h3>Advanced Options:</h3>
<dl> 
<dt><b>-G</b>, <b>--get-attr</b>=<i>ATTRIBUTE</i></dt> 
<dd>Display the named attribute for a ticket</dd> 
<dt><b>-S</b>, <b>--set-attr</b>=<i>ATTRIBUTE</i></dt> 
<dd>Set the named attribute for a ticket</dd> 
<dt><b>-D</b>, <b>--delete-attr</b>=<i>ATTRIBUTE</i></dt> 
<dd>Delete the named attribute for a ticket</dd> 
<dt><b>-C</b>, <b>--cleanup</b></dt> 
<dd>Delete all state of a ticket at this cluster site</dd>
</dl> <h3>Additional Options:</h3>
<dl> 
<dt><b>-v</b>, <b>--attr-value</b>=<i>VALUE</i></dt> 
<dd>Attribute value to use with <b>-S</b></dd> 
<dt><b>-d</b>, <b>--default</b>=<i>VALUE</i></dt> 
<dd>(Advanced) Default attribute value to display if none is found (for use with <b>-G</b>)</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>(Advanced) Force the action to be performed</dd> 
<dt><b>-t</b>, <b>--ticket</b>=<i>ID</i></dt> 
<dd>Ticket ID</dd>
</dl> <h3>Deprecated Options:</h3>
<dl> 
<dt><b>-n</b>, <b>--set-name</b>=<i>ID</i></dt> 
<dd>(Advanced) ID of the instance_attributes object to change</dd> 
<dt><b>-i</b>, <b>--nvpair</b>=<i>ID</i></dt> 
<dd>(Advanced) ID of the nvpair object to change/delete</dd> 
<dt><b>-Q</b>, <b>--quiet</b></dt> 
<dd>Print only the value on stdout</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt>-$, <b>--version</b></dt> 
<dd>Display software version and exit</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Increase debug output (may be specified multiple times)</dd>
</dl> <h2>EXAMPLES</h2>
<p>Display the info of tickets:</p>
<dl> 
 
<dd>crm_ticket --info</dd>
</dl>
<p>Display the detailed info of tickets:</p>
<dl> 
 
<dd>crm_ticket --details</dd>
</dl>
<p>Display the XML of 'ticketA':</p>
<dl> 
 
<dd>crm_ticket --ticket ticketA --query-xml</dd>
</dl>
<p>Display the rsc_ticket constraints that apply to 'ticketA':</p>
<dl> 
 
<dd>crm_ticket --ticket ticketA --constraints</dd>
</dl>
<p>Grant 'ticketA' to this cluster site:</p>
<dl> 
 
<dd>crm_ticket --ticket ticketA --grant</dd>
</dl>
<p>Revoke 'ticketA' from this cluster site:</p>
<dl> 
 
<dd>crm_ticket --ticket ticketA --revoke</dd>
</dl>
<p>Make 'ticketA' standby (the cluster site will treat a granted 'ticketA' as 'standby', and the dependent resources will be stopped or demoted gracefully without triggering loss-policies):</p>
<dl> 
 
<dd>crm_ticket --ticket ticketA --standby</dd>
</dl>
<p>Activate 'ticketA' from being standby:</p>
<dl> 
 
<dd>crm_ticket --ticket ticketA --activate</dd>
</dl>
<p>Get the value of the 'granted' attribute for 'ticketA':</p>
<dl> 
 
<dd>crm_ticket --ticket ticketA --get-attr granted</dd>
</dl>
<p>Set the value of the 'standby' attribute for 'ticketA':</p>
<dl> 
 
<dd>crm_ticket --ticket ticketA --set-attr standby --attr-value true</dd>
</dl>
<p>Delete the 'granted' attribute for 'ticketA':</p>
<dl> 
 
<dd>crm_ticket --ticket ticketA --delete-attr granted</dd>
</dl>
<p>Erase the operation history of 'ticketA' at this cluster site, causing the cluster site to 'forget' the existing ticket state:</p>
<dl> 
 
<dd>crm_ticket --ticket ticketA --cleanup</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Andrew Beekhof and the Pacemaker project contributors</p>

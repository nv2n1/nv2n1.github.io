---
title: "crm_shadow(8)"
name: "crm_shadow"
section: "8"
letter: "c"
url: "/docs/linux/man/8-crm_shadow/"
description: "Pacemaker – Part of the Pacemaker cluster resource manager"
---

<p>Pacemaker – Part of the Pacemaker cluster resource manager</p> <h2>SYNOPSIS</h2>
<pre><code>crm_shadow &lt;query&gt;|&lt;command&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p>perform Pacemaker configuration changes in a sandbox</p>
<p>This command sets up an environment in which configuration tools (cibadmin, crm_resource, etc.) work offline instead of against a live cluster, allowing changes to be previewed and tested for side effects.</p> <h2>OPTIONS</h2> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-output</b></dt> 
<dd>Show output help</dd> 
<dt><b>--help-queries</b></dt> 
<dd>Show query help</dd> 
<dt><b>--help-commands</b></dt> 
<dd>Show command help</dd> 
<dt><b>--help-additional</b></dt> 
<dd>Show additional options</dd>
</dl> <h3>Output Options:</h3>
<dl> 
<dt><b>--output-as</b>=<i>FORMAT</i></dt> 
<dd>Specify output format as one of: text (default), xml</dd> 
<dt><b>--output-to</b>=<i>DEST</i></dt> 
<dd>Specify file name for output (or &quot;-&quot; for stdout)</dd>
</dl> <h3>Queries:</h3>
<dl> 
<dt><b>-w</b>, <b>--which</b></dt> 
<dd>Indicate the active shadow copy</dd> 
<dt><b>-p</b>, <b>--display</b></dt> 
<dd>Display the contents of the active shadow copy</dd> 
<dt><b>-d</b>, <b>--diff</b></dt> 
<dd>Display the changes in the active shadow copy</dd> 
<dt><b>-F</b>, <b>--file</b></dt> 
<dd>Display the location of the active shadow copy file</dd>
</dl> <h3>Commands:</h3>
<dl> 
<dt><b>-c</b>, <b>--create</b>=<i>name</i></dt> 
<dd>Create the named shadow copy of the active cluster configuration</dd> 
<dt><b>-e</b>, <b>--create-empty</b>=<i>name</i></dt> 
<dd>Create the named shadow copy with an empty cluster configuration. Optional: <b>--validate-with</b></dd> 
<dt><b>-C</b>, <b>--commit</b>=<i>name</i></dt> 
<dd>Upload the contents of the named shadow copy to the cluster</dd> 
<dt><b>-D</b>, <b>--delete</b>=<i>name</i></dt> 
<dd>Delete the contents of the named shadow copy</dd> 
<dt><b>-E</b>, <b>--edit</b></dt> 
<dd>Edit the contents of the active shadow copy with your favorite $EDITOR</dd> 
<dt><b>-r</b>, <b>--reset</b>=<i>name</i>. Required: <b>--force</b>.</dt> 
<dd>Recreate named shadow copy from the active cluster configuration</dd> 
<dt><b>-s</b>, <b>--switch</b>=<i>name</i></dt> 
<dd>(Advanced) Switch to the named shadow copy</dd>
</dl> <h3>Additional Options:</h3>
<dl> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>(Advanced) Force the action to be performed</dd> 
<dt><b>-b</b>, <b>--batch</b></dt> 
<dd>(Advanced) Don't spawn a new shell</dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>(Advanced) Upload entire CIB, including status, with <b>--commit</b></dd> 
<dt><b>-v</b>, <b>--validate-with</b></dt> 
<dd>(Advanced) Create an older configuration version</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt>-$, <b>--version</b></dt> 
<dd>Display software version and exit</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Increase debug output (may be specified multiple times)</dd>
</dl> <h2>EXAMPLES</h2>
<p>Create a blank shadow configuration:</p>
<dl> 
 
<dd># crm_shadow --create-empty myShadow</dd>
</dl>
<p>Create a shadow configuration from the running cluster</p>
<dl> 
 
<dd># crm_shadow --create myShadow</dd>
</dl>
<p>Display the current shadow configuration:</p>
<dl> 
 
<dd># crm_shadow --display</dd>
</dl>
<p>Discard the current shadow configuration (named myShadow):</p>
<dl> 
 
<dd># crm_shadow --delete myShadow --force</dd>
</dl>
<p>Upload current shadow configuration (named myShadow) to running cluster:</p>
<dl> 
 
<dd># crm_shadow --commit myShadow</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Andrew Beekhof and the Pacemaker project contributors</p>

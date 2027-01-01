---
title: "condor_qusers(1)"
name: "condor_qusers"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_qusers/"
description: "condor_qusers – HTCondor Manual"
---

<p>condor_qusers – HTCondor Manual</p>
<p>add, enable and disable or show Users in the AP</p>
 <h2>SYNOPSIS</h2>
<pre><code>condor_qusers [-help] [-version] [-debug ] [-name schedd-name] [-pool pool-name] [-long | -af {attrs} | -format fmt attr | -usage] [-projects[:also] ] [-user username | -constraint expression] [-add | -remove | -enable | -disable [-reason reason-string]] {names} [-edit {edits}]</code></pre><h2>DESCRIPTION</h2>
<p><i>condor_qusers</i> adds, removes, edits, enables, disables or shows User or Project records in the AP. Which records are specified by name or by constraint. The tool will do only one of these things at a time. It will print User records if run with no options.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Print useage then exit.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the version and then exit.</dd> 
<dt><b>-debug</b></dt> 
<dd>Causes debugging information to be sent to <b>stderr</b>, based on the value of the configuration variable TOOL_DEBUG &lt;href=&quot;../admin-manual/configuration/global.html#TOOL_DEBUG&quot;&gt;.</dd> 
<dt><b>-name</b> <i>schedd-name</i></dt> 
<dd>Modify job attributes in the queue of the specified schedd</dd> 
<dt><b>-pool</b> <i>pool-name</i></dt> 
<dd>Modify job attributes in the queue of the schedd specified in the specified pool</dd> 
<dt><b>-user</b> <i>username</i></dt> 
<dd>Operate on or query the given User ClassAd</dd> 
<dt><b>-projects[:also]</b></dt> 
<dd>Operate on or query Project ClassAds. Use optional <b>:also</b> to query both User and Project ClassAds.</dd> 
<dt><b>-constraint</b> <i>expression</i></dt> 
<dd>Operate on or query all User or Project ClassAds matching the given constraint expression.</dd> 
<dt><b>-long[:json|jsonl|new|newl|xml|long]</b></dt> 
<dd>Print ClassAds in the specified form. If no form is specified, long form will be used.</dd> 
<dt><b>-format</b> <i>fmt</i> <i>attr</i></dt> 
<dd>Print selected attribute of the User or Project ClassAds using the given format.</dd> 
<dt><b>-autoformat[:lhVrTY,tng]</b> <i>attr1 [attr2 ...]</i> or <b>-af[:lhVrTY,tng]</b> <i>attr1 [attr2 ...]</i></dt> 
<dd>(output option) Display attribute(s) or expression(s) formatted in a default way according to attribute types. This option takes an arbitrary number of attribute names as arguments, and prints out their values, with a space between each value and a newline character after the last value. It is like the <b>-format</b> option without format strings. This output option does not work in conjunction with any of the options <b>-add</b>, <b>-enable</b>, or <b>-disable</b> <p>It is assumed that no attribute names begin with a dash character, so that the next word that begins with dash is the start of the next option. The <b>autoformat</b> option may be followed by a colon character and formatting qualifiers to deviate the output formatting from the default:</p> <p><b>l</b> label each field,</p> <p><b>h</b> print column headings before the first line of output,</p> <p><b>V</b> use %V rather than %v for formatting (string values are quoted),</p> <p><b>r</b> print &quot;raw&quot;, or unevaluated values,</p> <p><b>,</b> add a comma character after each field,</p> <p><b>t</b> add a tab character before each field instead of the default space character,</p> <p><b>n</b> add a newline character after each field,</p> <p><b>g</b> add a newline character between ClassAds, and suppress spaces before each field.</p> <p>Use <b>-af:h</b> to get tabular values with headings.</p> <p>Use <b>-af:lrng</b> to get -long equivalent format.</p> <p>The newline and comma characters may not be used together. The <b>l</b> and <b>h</b> characters may not be used together.</p> </dd> 
<dt><b>-aaf[:VrTY]</b> <i>attr1 [attr2 ...]</i></dt> 
<dd>(output option) Like <b>-autoformat</b>, but instead of replacing the standard output columns, appends the specified attribute(s) as additional columns after whatever standard format or <b>-print-format* file is in</b> <b>effect.</b> <b>Accepts the **-autoformat</b> V, r, T or Y format qualifiers which will affect only the appended columns. This option allows adding extra information to the default <i>condor_status</i> output without losing the standard columns. Appended columns will use the column separator and row terminator characters from the format that is appended to.</dd> 
<dt><b>-usage</b></dt> 
<dd>Display CPU and Slot usage. The <b>Completed</b> and <b>Removed</b> columns as well as the <b>CpuTime</b> and <b>SlotTime</b> columns only count jobs that have left the Schedd. Jobs that have completed or been removed but have not yet left the Schedd are counted as <b>Pending</b>.</dd> 
<dt><b>-add</b> <i>name1 [name2 ...]</i></dt> 
<dd>Add User or Project ClassAds with the given names.</dd> 
<dt><b>-remove</b> <i>name1 [name2 ...]</i></dt> 
<dd>Remove User or Project ClassAds with the given names.</dd> 
<dt><b>-edit</b> <i>attr=expr [attr2=expr2]</i></dt> 
<dd>Add custom attributes to User or Project ClassAds. Use with a <b>-constraint</b> or <i>name</i> argument to select which records to edit.</dd> 
<dt><b>-enable</b> <i>name1 [name2 ...]</i></dt> 
<dd>Enable the given users, adding them if necessary. Enabling a project currently has no effect.</dd> 
<dt><b>-disable</b> <i>name1 [name2 ...]</i></dt> 
<dd>Disable the given users. Disabled users cannot submit jobs. Disabling a project currently has no effect.</dd> 
<dt><b>-reason</b> <i>reason-string</i></dt> 
<dd>Provide a reason for disabling when used with <b>-disable</b>. The disable reason will be included in the error message when submit fails because a user is disabled.</dd>
</dl>
<h2>EXAMPLES</h2> 
<pre>$ condor_qusers -name north.cs.wisc.edu -pool condor.cs.wisc.edu
Print users from AP north.cs.wisc.edu in the condor.cs.wisc.edu pool
$ condor_qusers -name perdita
Print users from AP perdita in the local pool
% condor_qusers -add bob
Add user bob to the local AP
% condor_qusers -disable bob -reason &quot;talk to admin&quot;
Disable user bob in the local AP with the reason &quot;talk to admin&quot;
% condor_qusers -user bob -edit 'Department=&quot;Math&quot;'
Add a Department attribute that has the value &quot;Math&quot; to user bob
</pre>
<h2>GENERAL REMARKS</h2>
<p>An APs User ClassAds have attributes that count the number of jobs in the queue submitted by that user. The full set of attributes can be viewed with</p> 
<pre>$ condor_qusers -long
</pre>
<p>An APs Project ClassAds also have attributes that count the number of jobs in the queue associated with that project. The full set of attributes can be viewed with</p> 
<pre>$ condor_qusers -projects -long
</pre>
<h2>EXIT STATUS</h2>
<p><i>condor_qusers</i> will exit with a status value of 0 (zero) upon success, and it will exit with a non-zero value upon failure.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>

---
title: "corosync-quorumtool(8)"
name: "corosync-quorumtool"
section: "8"
letter: "c"
url: "/docs/linux/man/8-corosync-quorumtool/"
description: "corosync-quorumtool – Set and display quorum settings."
---

<p>corosync-quorumtool – Set and display quorum settings.</p> <h2>SYNOPSIS</h2>
<pre><code>corosync-quorumtool [-s] [-m] [-l] [-p] [-v votes] [-n nodeid] [-e expected] [-H] [-i] [-o &lt;a|n|i&gt;] [-a] [-f] [-h] [-V]</code></pre><h2>DESCRIPTION</h2>
<p>Display the current state of quorum in the cluster and set vote quorum options.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b></dt> 
<dd>show quorum status</dd> 
<dt><b>-m</b></dt> 
<dd>constantly monitor quorum status</dd> 
<dt><b>-l</b></dt> 
<dd>list nodes</dd> 
<dt><b>-p</b></dt> 
<dd>when used with -s or -l, generates machine parsable output</dd> 
<dt><b>-v &lt;votes&gt;</b></dt> 
<dd>change the number of votes for a node *</dd> 
<dt><b>-n &lt;nodeid&gt;</b></dt> 
<dd>optional nodeid of node for -v</dd> 
<dt><b>-e &lt;expected&gt;</b></dt> 
<dd>change expected votes for the cluster *</dd> 
<dt><b>-H</b></dt> 
<dd>show nodeids in hexadecimal rather than decimal</dd> 
<dt><b>-i</b></dt> 
<dd>show node IP addresses instead of the resolved name</dd> 
<dt><b>-p</b></dt> 
<dd>when used with -s or -l, generates machine parsable output</dd> 
<dt><b>-o &lt;a|n|i&gt;</b></dt> 
<dd>Orders the output of the nodes list. By default or with -oa nodes are listed in IP address order: as they come from corosync. -on will order the nodes based on their name, and -oi will order them based on their node ID.</dd> 
<dt><b>-a</b></dt> 
<dd>Show the name or IP address (see -i above) of all interfaces in use on the nodes, rather than just the first one.</dd> 
<dt><b>-f</b></dt> 
<dd>forcefully unregister a quorum device *DANGEROUS* *</dd> 
<dt><b>-h (if no other argument)</b></dt> 
<dd>show this help text</dd> 
<dt><b>-V</b></dt> 
<dd>show version and exit</dd>
</dl>
<p>* Starred items only work if votequorum is the quorum provider for corosync</p> <h2>EXIT STATUS</h2>
<p>corosync-quorumtool may return one of several error codes if it encounters problems.</p>
<dl> 
<dt>0</dt> 
<dd>No problems occurred (quorate for <b>-s</b> operation).</dd> 
<dt>1</dt> 
<dd>Generic error code.</dd> 
<dt>2</dt> 
<dd>Not quorate (returned only for <b>-s</b> operation).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>corosync_overview</b>(7), <b>votequorum_overview</b>(3),</p> <h2>AUTHOR</h2>
<p>Angus Salkeld</p>

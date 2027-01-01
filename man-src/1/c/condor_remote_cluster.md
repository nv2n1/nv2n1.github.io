---
title: "condor_remote_cluster(1)"
name: "condor_remote_cluster"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_remote_cluster/"
description: "condor_remote_cluster – HTCondor Manual"
---

<p>condor_remote_cluster – HTCondor Manual</p>
<p>Manage and configure the clusters to be accessed.</p>

 <h2>SYNOPSIS</h2>
<p>condor_remote_cluster [-h || --help]</p><p>condor_remote_cluster [-l || --list] [-a || --add &lt;host&gt; [schedd]] [-r || --remove &lt;host&gt;] [-s || --status &lt;host&gt;] [-t || --test &lt;host&gt;]</p><h2>DESCRIPTION</h2>
<p><i>condor_remote_cluster</i> is part of a feature for accessing high throughput computing resources from a local desktop using only an SSH connection.</p>
<p><i>condor_remote_cluster</i> enables management and configuration of the access point of the remote computing resource. After initial setup, jobs can be submitted to the local job queue, which are then forwarded to the remote system.</p>
<p>A <b>&lt;host&gt;</b> is of the form <b>[user@]fqdn.example.com[:22]</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Print usage information and exit.</dd> 
<dt><b>-list</b></dt> 
<dd>List all installed clusters.</dd> 
<dt><b>-remove</b> <i>&lt;host&gt;</i></dt> 
<dd>Remove an already installed cluster, where the cluster is identified by <i>&lt;host&gt;</i>.</dd> 
<dt><b>-add</b> <i>&lt;host&gt; [scheduler]</i></dt> 
<dd>Install and add a cluster defined by <i>&lt;host&gt;</i>. The optional <i>scheduler</i> specifies the scheduler on the cluster. Valid values are <b>pbs</b>, <b>lsf</b>, <b>condor</b>, <b>sge</b> or <b>slurm</b>. If not given, the default will be <b>pbs</b>.</dd> 
<dt><b>-status</b> <i>&lt;host&gt;</i></dt> 
<dd>Query and print the status of an already installed cluster, where the cluster is identified by <i>&lt;host&gt;</i>.</dd> 
<dt><b>-test</b> <i>&lt;host&gt;</i></dt> 
<dd>Attempt to submit a test job to an already installed cluster, where the cluster is identified by <i>&lt;host&gt;</i>.</dd>
</dl>
<h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>

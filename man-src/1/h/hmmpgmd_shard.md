---
title: "hmmpgmd_shard(1)"
name: "hmmpgmd_shard"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hmmpgmd_shard/"
description: "hmmpgmd_shard – sharded daemon for database search web services"
---

<p>hmmpgmd_shard – sharded daemon for database search web services</p>

 <h2>SYNOPSIS</h2>
<pre><code>hmmpgmd_shard [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>hmmpgmd_shard</b> program provides a sharded version of the <b>hmmpgmd</b> program that we use internally to implement high-performance HMMER services that can be accessed via the internet. See the <b>hmmpgmd</b> man page for a discussion of how the base <b>hmmpgmd</b> program is used. This man page discusses differences between <b>hmmpgmd_shard</b> and <b>hmmpgmd.</b> The base <b>hmmpgmd</b> program loads the entirety of its database file into RAM on every worker node, in spite of the fact that each worker node searches a predictable fraction of the database(s) contained in that file when performing searches. This wastes RAM, particularly when many worker nodes are used to accelerate searches of large databases.</p>

<p><b>Hmmpgmd_shard</b> addresses this by dividing protein sequence database files into shards. Each worker node loads only 1/Nth of the database file, where N is the number of worker nodes attached to the master. HMM database files are not sharded, meaning that every worker node will load the entire database file into RAM. Current HMM databases are much smaller than current protein sequence databases, and easily fit into the RAM of modern servers even without sharding.</p>

<p><b>Hmmpgmd_shard</b> is used in the same manner as <b>hmmpgmd</b> , except that it takes one additional argument: <b>--num_shards</b><i> &lt;n&gt;</i> , which specifies the number of shards that protein databases will be divided into, and defaults to 1 if unspecified. This argument is only valid for the master node of a <b>hmmpgmd</b> system (i.e., when <b>--master</b> is passed to the <b>hmmpgmd</b> program), and must be equal to the number of worker nodes that will connect to the master node. <b>Hmmpgmd_shard</b> will signal an error if more than <b>num_shards</b> worker nodes attempt to connect to the master node or if a search is started when fewer than <b>num_shards</b> workers are connected to the master.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Help; print a brief reminder of command line usage and all available options.  </dd> 
<dt><b>--master</b></dt> 
<dd>Run as the master server.  </dd> 
<dt><b>--worker</b><i> &lt;s&gt;</i></dt> 
<dd>Run as a worker, connecting to the master server that is running on IP address <i>&lt;s&gt;</i>.  </dd> 
<dt><b>--cport</b><i> &lt;n&gt;</i></dt> 
<dd>Port to use for communication between clients and the master server. The default is 51371.  </dd> 
<dt><b>--wport</b><i> &lt;n&gt;</i></dt> 
<dd>Port to use for communication between workers and the master server. The default is 51372.  </dd> 
<dt><b>--ccncts</b><i> &lt;n&gt;</i></dt> 
<dd>Maximum number of client connections to accept. The default is 16.  </dd> 
<dt><b>--wcncts</b><i> &lt;n&gt;</i></dt> 
<dd>Maximum number of worker connections to accept. The default is 32.  </dd> 
<dt><b>--pid</b><i> &lt;f&gt;</i></dt> 
<dd>Name of file into which the process id will be written.  </dd> 
<dt><b>--seqdb</b><i> &lt;f&gt;</i></dt> 
<dd>Name of the file (in <b>hmmpgmd</b> format) containing protein sequences. The contents of this file will be cached for searches.  </dd> 
<dt><b>--hmmdb</b><i> &lt;f&gt;</i></dt> 
<dd>Name of the file containing protein HMMs. The contents of this file will be cached for searches.  </dd> 
<dt><b>--cpu</b><i> &lt;n&gt;</i></dt> 
<dd>Number of parallel threads to use (for <b>--worker</b> ).  </dd> 
<dt><b>--num_shards</b><i> &lt;n&gt;</i></dt> 
<dd>Number of shards to divide cached sequence database(s) into. HMM databases are not sharded, due to their small size. This option is only valid when the <b>--master</b> option is present, and defaults to 1 if not specified. <b>Hmmpgmd_shard</b> requires that the number of shards be equal to the number of worker nodes, and will give errors if more than <b>num_shards</b> workers attempt to connect to the master node or if a search is started with fewer than <b>num_shards</b> workers connected to the master.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>See <b>hmmmpgmd</b>(1) for a description of the base hmmpgmd command and how the daemon should be used.</p>
<p><b>hmmer</b>(1) for a master man page with a list of all the individual man pages for programs in the HMMER package.</p>

<p>For complete documentation, see the user guide that came with your HMMER distribution (Userguide.pdf); or see the HMMER web page (http://hmmer.org/).</p>

 <h2>COPYRIGHT</h2>
<pre>Copyright (C) 2023 Howard Hughes Medical Institute.
Freely distributed under the BSD open source license.</pre>
<p>For additional information on copyright and licensing, see the file called COPYRIGHT in your HMMER source distribution, or see the HMMER web page (http://hmmer.org/).</p>

 <h2>AUTHOR</h2>
<pre>http://eddylab.org</pre>

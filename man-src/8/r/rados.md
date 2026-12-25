---
title: "rados(8)"
name: "rados"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rados/"
description: "rados – rados object storage utility"
---

<p>rados – rados object storage utility</p> <h2>SYNOPSIS</h2>
<pre><code>rados [ options ] [ command ]</code></pre><h2>DESCRIPTION</h2>
<p><b>rados</b> is a utility for interacting with a Ceph object storage cluster (RADOS), part of the Ceph distributed storage system.</p> <h2>GLOBAL OPTIONS</h2> <dl> 
<dt><b>--object-locator object_locator</b></dt> 
<dd>Set object_locator for operation.</dd>
</dl><dl> 
<dt><b>-p pool, --pool pool</b></dt> 
<dd>Interact with the given pool. Required by most commands.</dd>
</dl><dl> 
<dt><b>--target-pool pool</b></dt> 
<dd>Select target pool by name.</dd>
</dl><dl> 
<dt><b>--pgid</b></dt> 
<dd>As an alternative to <b>--pool</b>, <b>--pgid</b> also allow users to specify the PG id to which the command will be directed. With this option, certain commands like <b>ls</b> allow users to limit the scope of the command to the given PG.</dd>
</dl><dl> 
<dt><b>-N namespace, --namespace namespace</b></dt> 
<dd>Specify the rados namespace to use for the object.</dd>
</dl><dl> 
<dt><b>--all</b></dt> 
<dd>Use with ls to list objects in all namespaces. Put in CEPH_ARGS environment variable to make this the default.</dd>
</dl><dl> 
<dt><b>--default</b></dt> 
<dd>Use with ls to list objects in default namespace. Takes precedence over --all in case --all is in environment.</dd>
</dl><dl> 
<dt><b>-s snap, --snap snap</b></dt> 
<dd>Read from the given pool snapshot. Valid for all pool-specific read operations.</dd>
</dl><dl> 
<dt><b>--create</b></dt> 
<dd>Create the pool or directory that was specified.</dd>
</dl><dl> 
<dt><b>-i infile</b></dt> 
<dd>will specify an input file to be passed along as a payload with the command to the monitor cluster. This is only used for specific monitor commands.</dd>
</dl><dl> 
<dt><b>-m monaddress[:port]</b></dt> 
<dd>Connect to specified monitor (instead of looking through ceph.conf).</dd>
</dl><dl> 
<dt><b>-b block_size</b></dt> 
<dd>Set the block size for put/get/append ops and for write benchmarking.</dd>
</dl><dl> 
<dt><b>--striper</b></dt> 
<dd>Uses the striping API of rados rather than the default one. Available for stat, stat2, get, put, append, truncate, rm, ls and all xattr related operation.</dd>
</dl><dl> 
<dt><b>-O object_size, --object-size object_size</b></dt> 
<dd>Set the object size for put/get ops and for write benchmarking.</dd>
</dl><dl> 
<dt><b>--max-objects</b></dt> 
<dd>Set the max number of objects for write benchmarking.</dd>
</dl><dl> 
<dt><b>--lock-cookie locker-cookie</b></dt> 
<dd>Will set the lock cookie for acquiring advisory lock (lock get command). If the cookie is not empty, this option must be passed to lock break command to find the correct lock when releasing lock.</dd>
</dl><dl> 
<dt><b>--target-locator</b></dt> 
<dd>Use with cp to specify the locator of the new object.</dd>
</dl><dl> 
<dt><b>--target-nspace</b></dt> 
<dd>Use with cp to specify the namespace of the new object.</dd>
</dl><h2>BENCH OPTIONS</h2> <dl> 
<dt><b>-t N, --concurrent-ios=N</b></dt> 
<dd>Set number of concurrent I/O operations.</dd>
</dl><dl> 
<dt><b>--show-time</b></dt> 
<dd>Prefix output with date/time.</dd>
</dl><dl> 
<dt><b>--no-verify</b></dt> 
<dd>Do not verify contents of read objects.</dd>
</dl><dl> 
<dt><b>--write-object</b></dt> 
<dd>Write contents to the objects.</dd>
</dl><dl> 
<dt><b>--write-omap</b></dt> 
<dd>Write contents to the omap.</dd>
</dl><dl> 
<dt><b>--write-xattr</b></dt> 
<dd>Write contents to the extended attributes.</dd>
</dl><h2>LOAD GEN OPTIONS</h2> <dl> 
<dt><b>--num-objects</b></dt> 
<dd>Total number of objects.</dd>
</dl><dl> 
<dt><b>--min-object-size</b></dt> 
<dd>Min object size.</dd>
</dl><dl> 
<dt><b>--max-object-size</b></dt> 
<dd>Max object size.</dd>
</dl><dl> 
<dt><b>--min-op-len</b></dt> 
<dd>Min io size of operations.</dd>
</dl><dl> 
<dt><b>--max-op-len</b></dt> 
<dd>Max io size of operations.</dd>
</dl><dl> 
<dt><b>--max-ops</b></dt> 
<dd>Max number of operations.</dd>
</dl><dl> 
<dt><b>--max-backlog</b></dt> 
<dd>Max backlog size.</dd>
</dl><dl> 
<dt><b>--read-percent</b></dt> 
<dd>Percent of operations that are read.</dd>
</dl><dl> 
<dt><b>--target-throughput</b></dt> 
<dd>Target throughput (in bytes).</dd>
</dl><dl> 
<dt><b>--run-length</b></dt> 
<dd>Total time (in seconds).</dd>
</dl><dl> 
<dt><b>--offset-align</b></dt> 
<dd>At what boundary to align random op offsets.</dd>
</dl><h2>CACHE POOLS OPTIONS</h2> <dl> 
<dt><b>--with-clones</b></dt> 
<dd>Include clones when doing flush or evict.</dd>
</dl><h2>OMAP OPTIONS</h2> <dl> 
<dt><b>--omap-key-file file</b></dt> 
<dd>Read the omap key from a file.</dd>
</dl><h2>GENERIC OPTIONS</h2> <dl> 
<dt><b>-c FILE, --conf FILE</b></dt> 
<dd>Read configuration from the given configuration file.</dd>
</dl><dl> 
<dt><b>--id ID</b></dt> 
<dd>Set ID portion of a client entity. e.g. admin for client.admin</dd>
</dl><dl> 
<dt><b>-n TYPE.ID, --name TYPE.ID</b></dt> 
<dd>Set the full entity name. e.g. client.admin</dd>
</dl><dl> 
<dt><b>--cluster NAME</b></dt> 
<dd>Set cluster name (default: ceph).</dd>
</dl><dl> 
<dt><b>--setuser USER</b></dt> 
<dd>Set uid to user or uid (and gid to user's gid).</dd>
</dl><dl> 
<dt><b>--setgroup GROUP</b></dt> 
<dd>Set gid to group or gid.</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>Show version and quit.</dd>
</dl><h2>GLOBAL COMMANDS</h2> <dl> 
<dt><b>lspools</b></dt> 
<dd>List object pools</dd> 
<dt><b>df</b></dt> 
<dd>Show utilization statistics, including disk usage (bytes) and object counts, over the entire system and broken down by pool.</dd> 
<dt><b>list-inconsistent-pg</b> <i>pool</i></dt> 
<dd>List inconsistent PGs in given pool.</dd> 
<dt><b>list-inconsistent-obj</b> <i>pgid</i></dt> 
<dd>List inconsistent objects in given PG.</dd> 
<dt><b>list-inconsistent-snapset</b> <i>pgid</i></dt> 
<dd>List inconsistent snapsets in given PG.</dd>
</dl><h2>POOL SPECIFIC COMMANDS</h2> <dl> 
<dt><b>get</b> <i>name</i> <i>outfile</i></dt> 
<dd>Read object name from the cluster and write it to outfile.</dd> 
<dt><b>put</b> <i>name</i> <i>infile</i> [--offset offset]</dt> 
<dd>Write object name with start offset (default:0) to the cluster with contents from infile. <b>Warning:</b> The put command creates a single RADOS object, sized just as large as your input file. Unless your objects are of reasonable and consistent sizes, that is probably not what you want -- consider using RGW/S3, CephFS, or RBD instead.</dd> 
<dt><b>append</b> <i>name</i> <i>infile</i></dt> 
<dd>Append object name to the cluster with contents from infile.</dd> 
<dt><b>rm</b> [--force-full] <i>name</i> ...</dt> 
<dd>Remove object(s) with name(s). With <b>--force-full</b> will remove when cluster is marked full.</dd> 
<dt><b>listwatchers</b> <i>name</i></dt> 
<dd>List the watchers of object name.</dd> 
<dt><b>ls</b> <i>outfile</i></dt> 
<dd>List objects in the given pool and write to outfile. Instead of <b>--pool</b> if <b>--pgid</b> will be specified, <b>ls</b> will only list the objects in the given PG.</dd> 
<dt><b>lssnap</b></dt> 
<dd>List snapshots for given pool.</dd> 
<dt><b>mksnap</b> <i>foo</i></dt> 
<dd>Create pool snapshot named <i>foo</i>.</dd> 
<dt><b>rmsnap</b> <i>foo</i></dt> 
<dd>Remove pool snapshot named <i>foo</i>.</dd> 
<dt><b>bench</b> <i>seconds</i> <i>mode</i> [ -b <i>objsize</i> ] [ -t <i>threads</i> ]</dt> 
<dd>Benchmark for <i>seconds</i>. The mode can be <i>write</i>, <i>seq</i>, or <i>rand</i>. <i>seq</i> and <i>rand</i> are read benchmarks, either sequential or random. Before running one of the reading benchmarks, run a write benchmark with the <i>--no-cleanup</i> option. The default object size is 4 MB, and the default number of simulated threads (parallel writes) is 16. The <i>--run-name &lt;label&gt;</i> option is useful for benchmarking a workload test from multiple clients. The <i>&lt;label&gt;</i> is an arbitrary object name. It is &quot;benchmark_last_metadata&quot; by default, and is used as the underlying object name for &quot;read&quot; and &quot;write&quot; ops. Note: -b <i>objsize</i> option is valid only in <i>write</i> mode. Note: <i>write</i> and <i>seq</i> must be run on the same host otherwise the objects created by <i>write</i> will have names that will fail <i>seq</i>.</dd> 
<dt><b>cleanup</b> [ --run-name <i>run_name</i> ] [ --prefix <i>prefix</i> ]</dt> 
<dd>Clean up a previous benchmark operation. Note: the default run-name is &quot;benchmark_last_metadata&quot;</dd> 
<dt><b>listxattr</b> <i>name</i></dt> 
<dd>List all extended attributes of an object.</dd> 
<dt><b>getxattr</b> <i>name</i> <i>attr</i></dt> 
<dd>Dump the extended attribute value of <i>attr</i> of an object.</dd> 
<dt><b>setxattr</b> <i>name</i> <i>attr</i> <i>value</i></dt> 
<dd>Set the value of <i>attr</i> in the extended attributes of an object.</dd> 
<dt><b>rmxattr</b> <i>name</i> <i>attr</i></dt> 
<dd>Remove <i>attr</i> from the extended attributes of an object.</dd> 
<dt><b>stat</b> <i>name</i></dt> 
<dd>Get stat (ie. mtime, size) of given object</dd> 
<dt><b>stat2</b> <i>name</i></dt> 
<dd>Get stat (similar to stat, but with high precision time) of given object</dd> 
<dt><b>listomapkeys</b> <i>name</i></dt> 
<dd>List all the keys stored in the object map of object name.</dd> 
<dt><b>listomapvals</b> <i>name</i></dt> 
<dd>List all key/value pairs stored in the object map of object name. The values are dumped in hexadecimal.</dd> 
<dt><b>getomapval</b> [ --omap-key-file <i>file</i> ] <i>name</i> <i>key</i> [ <i>out-file</i> ]</dt> 
<dd>Dump the hexadecimal value of key in the object map of object name. If the optional <i>out-file</i> argument is not provided, the value will be written to standard output.</dd> 
<dt><b>setomapval</b> [ --omap-key-file <i>file</i> ] <i>name</i> <i>key</i> [ <i>value</i> ]</dt> 
<dd>Set the value of key in the object map of object name. If the optional <i>value</i> argument is not provided, the value will be read from standard input.</dd> 
<dt><b>rmomapkey</b> [ --omap-key-file <i>file</i> ] <i>name</i> <i>key</i></dt> 
<dd>Remove key from the object map of object name.</dd> 
<dt><b>getomapheader</b> <i>name</i></dt> 
<dd>Dump the hexadecimal value of the object map header of object name.</dd> 
<dt><b>setomapheader</b> <i>name</i> <i>value</i></dt> 
<dd>Set the value of the object map header of object name.</dd> 
<dt><b>export</b> <i>filename</i></dt> 
<dd>Serialize pool contents to a file or standard output.n&quot;</dd> 
<dt><b>import</b> [--dry-run] [--no-overwrite] &lt; filename | - &gt;</dt> 
<dd>Load pool contents from a file or standard input</dd>
</dl><h2>EXAMPLES</h2>
<p>To view cluster utilization:</p> 
<pre>rados df
</pre>
<p>To get a list object in pool foo sent to stdout:</p> 
<pre>rados -p foo ls -
</pre>
<p>To get a list of objects in PG 0.6:</p> 
<pre>rados --pgid 0.6 ls
</pre>
<p>To write an object:</p> 
<pre>rados -p foo put myobject blah.txt
</pre>
<p>To create a snapshot:</p> 
<pre>rados -p foo mksnap mysnap
</pre>
<p>To delete the object:</p> 
<pre>rados -p foo rm myobject
</pre>
<p>To read a previously snapshotted version of an object:</p> 
<pre>rados -p foo -s mysnap get myobject blah.txt.old
</pre>
<p>To list inconsistent objects in PG 0.6:</p> 
<pre>rados list-inconsistent-obj 0.6 --format=json-pretty
</pre>
<h2>AVAILABILITY</h2>
<p><b>rados</b> is part of Ceph, a massively scalable, open-source, distributed storage system. Please refer to the Ceph documentation at &lt;https://docs.ceph.com&gt; for more information.</p> <h2>SEE ALSO</h2>
<p>ceph &lt;&gt;(8)</p> <h2>Copyright</h2>
<p>2010-2014, Inktank Storage, Inc. and contributors. Licensed under Creative Commons Attribution Share Alike 3.0 (CC-BY-SA-3.0)</p>

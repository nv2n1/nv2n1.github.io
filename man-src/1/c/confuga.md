---
title: "confuga(1)"
name: "confuga"
section: "1"
letter: "c"
url: "/docs/linux/man/1-confuga/"
description: "Confuga – An active storage cluster file system."
---

<p><b>Confuga</b> - An active storage cluster file system.</p>
 <h2>SYNOPSIS</h2>
<pre><code>chirp_server --jobs --root=&lt;Confuga URI&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p>Configures and starts a Chirp server to act as the head node for a Confuga storage cluster.</p>

<p>For complete details with examples, see the Confuga User's Manual (<b>http://ccl.cse.nd.edu/software/manuals/confuga.html</b>).</p>
 <h2>OPTIONS</h2>
<p>A Chirp server acting as the Confuga head node uses normal <b>chirp_server(1)</b> options. In order to run the Chirp server as the Confuga head node, use the <b>--root</b> switch with the Confuga URI. You must also enable job execution with the <b>--jobs</b> switch.</p>

<p>The format for the Confuga URI is: <b>confuga:///path/to/workspace?option1=value&amp;option2=value</b>. The workspace path is the location Confuga maintains metadata and databases for the head node. Confuga specific options are also passed through the URI, documented below. Examples demonstrating how to start Confuga and a small cluster are at the end of this manual.</p>

<dl> 
<dt><b> --auth=<i>&lt;method&gt;</i></b></dt> 
<dd>Enable this method for Head Node to Storage Node authentication. The default is to enable all available authentication mechanisms.</dd> 
<dt><b> --concurrency=<i>&lt;limit&gt;</i></b></dt> 
<dd>Limits the number of concurrent jobs executed by the cluster. The default is 0 for limitless.</dd> 
<dt><b> --pull-threshold=<i>&lt;bytes&gt;</i></b></dt> 
<dd>Sets the threshold for pull transfers. The default is 128MB.</dd> 
<dt><b> --replication=<i>&lt;type&gt;</i></b></dt> 
<dd>Sets the replication mode for satisfying job dependencies. <b>type</b> may be <b>push-sync</b> or <b>push-async-N</b>. The default is <b>push-async-1</b>.</dd> 
<dt><b> --scheduler=<i>&lt;type&gt;</i></b></dt> 
<dd>Sets the scheduler used to assign jobs to storage nodes. The default is <b>fifo-0</b>.</dd> 
<dt><b> --tickets=<i>&lt;tickets&gt;</i></b></dt> 
<dd>Sets tickets to use for authenticating with storage nodes. Paths must be absolute.   </dd>
</dl> <h2>STORAGE NODES</h2>
<p>Confuga uses regular Chirp servers as storage nodes. Each storage node is added to the cluster using the <b>confuga_adm(1)</b> command. All storage node Chirp servers must be run with:</p>

<ul> <li>Ticket authentication enabled (<b>--auth=ticket</b>). Remember by default all authentication mechanisms are enabled.</li> <li>Job execution enabled (<b>--jobs</b>).</li> <li>Job concurrency of at least two (<b>--job-concurrency=2</b>).   </li>
</ul>
<p>These options are also suggested but not required:</p>

<ul> <li>More frequent Catalog updates (<b>--catalog-update=30s</b>).</li> <li>Project name for the cluster (<b>--project-name=foo</b>).   </li>
</ul>
<p>You must also ensure that the storage nodes and the Confuga head node are using the same <b>catalog_server(1)</b>. By default, this should be the case. The <b>EXAMPLES</b> section below includes an example cluster using a manually hosted catalog server.</p>
 <h3>ADDING STORAGE NODES</h3>
<p>To add storage nodes to the Confuga cluster, use the <b>confuga_adm(1)</b> administrative tool.</p>
 <h2>EXECUTING WORKFLOWS</h2>
<p>The easiest way to execute workflows on Confuga is through <b>makeflow(1)</b>. Only two options to Makeflow are required, <b>--batch-type</b> and <b>--working-dir</b>. Confuga uses the Chirp job protocol, so the batch type is <b>chirp</b>. It is also necessary to define the executing server, the Confuga Head Node, and the <i>namespace</i> the workflow executes in. For example:</p>

<dl> 
 
<dd> <pre>makeflow --batch-type=chirp --working-dir=chirp://confuga.example.com:9094/<b>path/to/workflow</b></pre> </dd>
</dl>
<p>The workflow namespace is logically prepended to all file paths defined in the Makeflow specification. So for example, if you have this Makeflow file:</p>

<dl> 
 
<dd> <pre>a: exe
    ./exe &gt; a</pre> </dd>
</dl>
<p>Confuga will execute <b>/path/to/workflow/exe</b> and produce the output file <b>/path/to/workflow/a</b>.</p>

<p>Unlike other batch systems used with Makeflow, like Condor or Work Queue, <i>all files used by a workflow must be in the Confuga file system</i>. Condor and Work Queue both stage workflow files from the submission site to the execution sites. In Confuga, the entire workflow dataset, including executables, is already resident. So when executing a new workflow, you need to upload the workflow dataset to Confuga. The easiest way to do this is using the <b>chirp(1)</b> command line tool:</p>

<dl> 
 
<dd> <pre>chirp confuga.example.com put workflow/ /path/to/</pre> </dd>
</dl>
<p>Finally, Confuga does not save the <i>stdout</i> or <i>stderr</i> of jobs. If you want these files for debugging purposes, you must explicitly save them. To streamline the process, you may use Makeflow's <b>--wrapper</b> options to save <i>stdout</i> and <i>stderr</i>:</p>

<dl> 
 
<dd> <pre>makeflow --batch-type=chirp \
         --working-dir=chirp://confuga.example.com/ \
         --wrapper=$'{\n{}\n} &gt; stdout.%% 2&gt; stderr.%%' \
         --wrapper-output='stdout.%%' \
         --wrapper-output='stderr.%%'</pre> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Launch a head node with Confuga state stored in <b>./confuga.root</b>:</p>

<dl> 
 
<dd> <pre>chirp_server --jobs --root=&quot;confuga://$(pwd)/confuga.root/&quot;</pre> </dd>
</dl>
<p>Launch a head node with workspace <b>/tmp/confuga.root</b> using storage nodes <b>chirp://localhost:10001</b> and <b>chirp://localhost:10002/u/joe/confuga</b>:</p>

<dl> 
 
<dd> <pre>chirp_server --jobs --root='confuga:///tmp/confuga.root/'
confuga_adm confuga:///tmp/confuga.root/ sn-add address localhost:10001
confuga_adm confuga:///tmp/confuga.root/ sn-add -r /u/joe/confuga address localhost:10001</pre> </dd>
</dl>
<p>Run a simple test cluster on your workstation:</p>

<dl> 
 
<dd> <pre># start a catalog server in the background
catalog_server --history=catalog.history \
               --update-log=catalog.update \
               --interface=127.0.0.1 \
               &amp;
# sleep for a time so catalog can start
sleep 1
# start storage node 1 in the background
chirp_server --advertise=localhost \
             --catalog-name=localhost \
             --catalog-update=10s \
             --interface=127.0.0.1 \
             --jobs \
             --job-concurrency=10 \
             --root=./root.1 \
             --port=9001 \
             --project-name=test \
             --transient=./tran.1 \
             &amp;
# start storage node 2 in the background
chirp_server --advertise=localhost \
             --catalog-name=localhost \
             --catalog-update=10s \
             --interface=127.0.0.1 \
             --jobs \
             --job-concurrency=10 \
             --root=./root.2 \
             --port=9002 \
             --project-name=test \
             --transient=./tran.2 \
             &amp;
# sleep for a time so catalog can receive storage node status
sleep 5
confuga_adm confuga:///$(pwd)/confuga.root/ sn-add address localhost:9001
confuga_adm confuga:///$(pwd)/confuga.root/ sn-add address localhost:9002
# start the Confuga head node
chirp_server --advertise=localhost \
             --catalog-name=localhost \
             --catalog-update=30s \
             --debug=confuga \
             --jobs \
             --root=&quot;confuga://$(pwd)/confuga.root/?auth=unix&quot; \
             --port=9000</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>
<p><b>confuga_adm(1)</b></p>
<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Chirp User Manual</b></li> <li><b>chirp(1)</b> <b>chirp_status(1)</b> <b>chirp_fuse(1)</b> <b>chirp_get(1)</b> <b>chirp_put(1)</b> <b>chirp_stream_files(1)</b> <b>chirp_distribute(1)</b> <b>chirp_benchmark(1)</b> <b>chirp_server(1)</b>    </li>
</ul>

---
title: "hmmpgmd(1)"
name: "hmmpgmd"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hmmpgmd/"
description: "hmmpgmd – daemon for database search web services"
---

<p>hmmpgmd – daemon for database search web services</p>

 <h2>SYNOPSIS</h2>
<pre><code>hmmpgmd [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>hmmpgmd</b> program is the daemon that we use internally for the hmmer.org web server. It essentially stands in front of the search programs <b>phmmer</b>, <b>hmmsearch</b>, and <b>hmmscan</b>.</p>

<p>To use <b>hmmpgmd</b>, first an instance must be started up as a master server, and provided with at least one sequence database (using the <b>--seqdb</b> flag) and/or an HMM database (using the <b>--hmmdb</b> flag). A sequence database must be in hmmpgmd format, which may be produced using <b>esl-reformat</b>. An HMM database is of the form produced by <b>hmmbuild</b>. The input database(s) will be loaded into memory by the master. When the master has finished loading the database(s), it prints the line: &quot;Data loaded into memory. Master is ready.&quot;</p>

<p>After the master is ready, one or more instances of hmmpgmd may be started as workers. These workers may be (and typically are) on different machines from the master, but must have access to the same database file(s) provided to the master, with the same path. As with the master, each worker loads the database(s) into memory, and indicates completion by printing: &quot;Data loaded into memory. Worker is ready.&quot;</p>

<p>The master process and workers are expected to remain running. One or more clients then connect to the master and submit possibly many queries. The master distributes the work of a query among the workers, collects results, and merges them before responding to the client. Two example client programs are included in the HMMER src directory - the C program <b>hmmc2</b> and the perl script <b>hmmpgmd_client_example.pl</b>. These are intended as examples only, and should be extended as necessary to meet your needs.</p>

<p>A query is submitted to the master from the client as a character string. Queries may be the sort that would normally be handled by <b>phmmer</b> (protein sequence vs protein database), <b>hmmsearch</b> (protein HMM query vs protein database), or <b>hmmscan</b> (protein query vs protein HMM database).</p>

<p>The general form of a client query is to start with a single line of the form <b>@[options]</b>, followed by multiple lines of text representing either the query HMM or fasta-formatted sequence. The final line of each query is the separator <b>//</b>.</p>

<p>For example, to perform a <b>phmmer</b> type search of a sequence against a sequence database file, the first line is of the form <b>@--seqdb 1</b>, then the fasta-formatted query sequence starting with the header line <b>&gt;sequence-name</b>, followed by one or more lines of sequence, and finally the closing <b>//</b>.</p>

<p>To perform an <b>hmmsearch</b> type search, the query sequence is replaced by the full text of a HMMER-format query HMM.</p>

<p>To perform an <b>hmmscan</b> type search, the text matches that of the <b>phmmer</b> type search, except that the first line changes to <b>@--hmmdb 1</b>.</p>

<p>In the hmmpgmd-formatted sequence database file, each sequence can be associated with one or more sub-databases. The <b>--seqdb</b> flag indicates which of these sub-databases will be queried. The HMM database format does not support sub-databases.</p>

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
<dd>Number of parallel threads to use (for <b>--worker</b> ).   </dd>
</dl> <h2>SEE ALSO</h2>
<p>See <b>hmmer</b>(1) for a master man page with a list of all the individual man pages for programs in the HMMER package.</p>

<p>For complete documentation, see the user guide that came with your HMMER distribution (Userguide.pdf); or see the HMMER web page (http://hmmer.org/).</p>

 <h2>COPYRIGHT</h2>
<pre>Copyright (C) 2023 Howard Hughes Medical Institute.
Freely distributed under the BSD open source license.</pre>
<p>For additional information on copyright and licensing, see the file called COPYRIGHT in your HMMER source distribution, or see the HMMER web page (http://hmmer.org/).</p>

 <h2>AUTHOR</h2>
<pre>http://eddylab.org</pre>

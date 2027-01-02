---
title: "sprio(1)"
name: "sprio"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sprio/"
description: "sprio – view the factors that comprise a job's scheduling priority"
---

<p>sprio – view the factors that comprise a job's scheduling priority</p>
 <h2>SYNOPSIS</h2>
<pre><code>sprio [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p><b>sprio</b> is used to view the components of a job's scheduling priority when the multi-factor priority plugin is installed. <b>sprio</b> is a read-only utility that extracts information from the multi-factor priority plugin. By default, <b>sprio</b> returns information for all pending jobs. Options exist to display specific jobs by job ID and user name.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-M</b>, <b>--clusters</b>=&lt;<i>string</i>&gt;</dt> 
<dd>The cluster to issue commands to. Only one cluster name may be specified. Note that the <b>slurmdbd</b> must be up for this option to work properly, unless running in a federation with either <b>FederationParameters=fed_display</b> configured or the <b>--federation</b> option set. This option implicitly sets the <b>--local</b> option.</dd>
</dl>
<dl> 
<dt><b>--federation</b></dt> 
<dd>Show jobs in federation if a member of one.</dd>
</dl>
<dl> 
<dt><b>-o</b>, <b>--format</b>=&lt;<i>output_format</i>&gt;</dt> 
<dd>Specify the information to be displayed, its size and position (right or left justified). The default formats when all factors have been assigned non-zero weights are</dd>
</dl> <dl> 
<dt><i>default</i></dt> 
<dd>&quot;%.15i %9r %.10Y %.10S %.10A %.10B %.10F %.10J %.10P %.10Q %20T&quot;</dd>
</dl>
<dl> 
<dt><i>-l, --long</i></dt> 
<dd>&quot;%.15i %9r %.8u %.8o %.10Y %.10S %.10A %.10B %.10F %.10J %.10P %.10n %.10Q %.11N %.20T&quot;;</dd>
</dl> <p>The format of each field is &quot;%[.][size]type&quot;.</p> <dl> 
<dt><i>size</i></dt> 
<dd>is the minimum field size. If no size is specified, whatever is needed to print the information will be used.</dd>
</dl>
<dl> 
<dt><i> .</i></dt> 
<dd>indicates the output should be left justified. By default, output is right justified.</dd>
</dl> <p>Valid <i>type</i> specifications include:</p> <dl> 
<dt><b>%a</b></dt> 
<dd>Normalized age priority</dd>
</dl>
<dl> 
<dt><b>%A</b></dt> 
<dd>Weighted age priority</dd>
</dl>
<dl> 
<dt><b>%b</b></dt> 
<dd>Normalized association priority</dd>
</dl>
<dl> 
<dt><b>%B</b></dt> 
<dd>Weighted association priority</dd>
</dl>
<dl> 
<dt><b>%c</b></dt> 
<dd>Cluster name. Only applicable for federated clusters</dd>
</dl>
<dl> 
<dt><b>%f</b></dt> 
<dd>Normalized fair-share priority</dd>
</dl>
<dl> 
<dt><b>%F</b></dt> 
<dd>Weighted fair-share priority</dd>
</dl>
<dl> 
<dt><b>%i</b></dt> 
<dd>Job ID</dd>
</dl>
<dl> 
<dt><b>%j</b></dt> 
<dd>Normalized job size priority</dd>
</dl>
<dl> 
<dt><b>%J</b></dt> 
<dd>Weighted job size priority</dd>
</dl>
<dl> 
<dt><b>%n</b></dt> 
<dd>QOS name</dd>
</dl>
<dl> 
<dt><b>%N</b></dt> 
<dd>Nice adjustment</dd>
</dl>
<dl> 
<dt><b>%o</b></dt> 
<dd>Account name</dd>
</dl>
<dl> 
<dt><b>%p</b></dt> 
<dd>Normalized partition priority</dd>
</dl>
<dl> 
<dt><b>%P</b></dt> 
<dd>Weighted partition priority</dd>
</dl>
<dl> 
<dt><b>%q</b></dt> 
<dd>Normalized quality of service priority</dd>
</dl>
<dl> 
<dt><b>%Q</b></dt> 
<dd>Weighted quality of service priority</dd>
</dl>
<dl> 
<dt><b>%r</b></dt> 
<dd>Partition name</dd>
</dl>
<dl> 
<dt><b>%s</b></dt> 
<dd>SLUID assigned to the job.</dd>
</dl>
<dl> 
<dt><b>%S</b></dt> 
<dd>Weighted admin priority.</dd>
</dl>
<dl> 
<dt><b>%t</b></dt> 
<dd>Normalized TRES priorities</dd>
</dl>
<dl> 
<dt><b>%T</b></dt> 
<dd>Weighted TRES priorities</dd>
</dl>
<dl> 
<dt><b>%u</b></dt> 
<dd>User name for a job</dd>
</dl>
<dl> 
<dt><b>%Y</b></dt> 
<dd>Job priority</dd>
</dl>
<dl> 
<dt><b>%y</b></dt> 
<dd>Normalized job priority</dd>
</dl>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print a help message describing all options <b>sprio</b>.</dd>
</dl>
<dl> 
<dt><b>-j</b>, <b>--jobs</b>=&lt;<i>job_id_list</i>&gt;</dt> 
<dd>Requests a comma separated list of job ids to display. Defaults to all jobs. Jobs may be specified by numeric job ID or by SLUID.</dd>
</dl>
<dl> 
<dt><b>--local</b></dt> 
<dd>Show only jobs local to this cluster. Ignore other clusters in this federation (if any). Overrides --federation.</dd>
</dl>
<dl> 
<dt><b>-l</b>, <b>--long</b></dt> 
<dd>Report more of the available information for the selected jobs.</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--noheader</b></dt> 
<dd>Do not print a header on the output.</dd>
</dl>
<dl> 
<dt><b>-n</b>, <b>--norm</b></dt> 
<dd>Display the normalized priority factors for the selected jobs.</dd>
</dl>
<dl> 
<dt><b>-p</b>, <b>--partition</b>=&lt;<i>partition_list</i>&gt;</dt> 
<dd>Requests a comma separated list of partitions to display. Defaults to all partitions.</dd>
</dl>
<dl> 
<dt><b>--sibling</b></dt> 
<dd>Show all sibling jobs on a federated cluster. Without this option in a federated cluster, each job in each partition will have its priority and its components reported for only one cluster. Each sibling job on the various clusters in the federation may have different priority, which will not be reported without using this option. Implicitly adds &quot;%c&quot; (cluster name) to the output format.</dd>
</dl>
<dl> 
<dt><b>-S</b>, <b>--sort</b>=&lt;<i>sort_list</i>&gt;</dt> 
<dd>Specification of the order in which jobs should be reported. This uses the same field specification as &lt;output_format&gt;. Multiple sorts may be performed by listing multiple sort fields separated by commas. The field specifications may be preceded by &quot;+&quot; or &quot;-&quot; for ascending (default) or descending respectively. For example, a &lt;sort_list&gt; of &quot;u,r,-y&quot; will sort the job priority reports by username, partition name, and descending job priority, in that order. The default &lt;sort_list&gt; is &quot;i&quot; (ascending job id).</dd>
</dl>
<dl> 
<dt><b>--usage</b></dt> 
<dd>Print a brief help message listing the <b>sprio</b> options.</dd>
</dl>
<dl> 
<dt><b>-u</b>, <b>--user</b>=&lt;<i>user_list</i>&gt;</dt> 
<dd>Request jobs from a comma separated list of users. The list can consist of user names or user id numbers.</dd>
</dl>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Report details of sprios actions.</dd>
</dl>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information and exit.</dd>
</dl>
<dl> 
<dt><b>-w</b>, <b>--weights</b></dt> 
<dd>Display the configured weights for each factor. This is for information purposes only. Actual job data is suppressed.</dd>
</dl> <h2>PERFORMANCE</h2>
<p>Executing <b>sprio</b> sends a remote procedure call to <b>slurmctld</b>. If enough calls from <b>sprio</b> or other Slurm client commands that send remote procedure calls to the <b>slurmctld</b> daemon come in at once, it can result in a degradation of performance of the <b>slurmctld</b> daemon, possibly resulting in a denial of service.</p>
<p>Do not run <b>sprio</b> or other Slurm client commands that send remote procedure calls to <b>slurmctld</b> from loops in shell scripts or other programs. Ensure that programs limit calls to <b>sprio</b> to the minimum necessary for the information you are trying to gather.</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<p>If no corresponding command line option is specified, <b>sprio</b> will use the value of the following environment variables.</p>

<dl> 
<dt><b>SLURM_CLUSTERS</b></dt> 
<dd>Same as <b>--clusters</b></dd>
</dl>
<dl> 
<dt><b>SLURM_CONF</b></dt> 
<dd>The location of the Slurm configuration file.</dd>
</dl>
<dl> 
<dt><b>SLURM_DEBUG_FLAGS</b></dt> 
<dd>Specify debug flags for sprio to use. See DebugFlags in the <b>slurm.conf</b>(5) man page for a full list of flags. The environment variable takes precedence over the setting in the slurm.conf.</dd>
</dl>
<dl> 
<dt><b>SPRIO_FEDERATION</b></dt> 
<dd>Same as <b>--federation</b></dd>
</dl>
<dl> 
<dt><b>SPRIO_FORMAT</b></dt> 
<dd>Same as <b>-o &lt;output_format&gt;, --format=&lt;output_format&gt;</b></dd>
</dl>
<dl> 
<dt><b>SPRIO_LOCAL</b></dt> 
<dd>Same as <b>--local</b></dd>
</dl>
<dl> 
<dt><b>SPRIO_SIBLING</b></dt> 
<dd>Same as <b>--sibling</b></dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Print the list of all pending jobs with their weighted priorities</dt> 

<dd> <pre>$ sprio
  JOBID   PRIORITY        AGE  FAIRSHARE    JOBSIZE  PARTITION        QOS
  65539      62664          0      51664       1000      10000          0
  65540      62663          0      51663       1000      10000          0
  65541      62662          0      51662       1000      10000          0</pre>  </dd></dl>
<dl> 
<dt>Print the list of all pending jobs with their normalized priorities</dt> 

<dd> <pre>$ sprio -n
  JOBID PRIORITY   AGE        FAIRSHARE  JOBSIZE    PARTITION  QOS
  65539 0.00001459 0.0007180  0.5166470  1.0000000  1.0000000  0.0000000
  65540 0.00001459 0.0007180  0.5166370  1.0000000  1.0000000  0.0000000
  65541 0.00001458 0.0007180  0.5166270  1.0000000  1.0000000  0.0000000</pre>  </dd></dl>
<dl> 
<dt>Print the job priorities for specific jobs</dt> 

<dd> <pre>$ sprio --jobs=65548,65547
  JOBID   PRIORITY        AGE  FAIRSHARE    JOBSIZE  PARTITION        QOS
  65547      62078          0      51078       1000      10000          0
  65548      62077          0      51077       1000      10000          0</pre>  </dd></dl>
<dl> 
<dt>Print the job priorities for jobs of specific users</dt> 

<dd> <pre>$ sprio --users=fred,sally
  JOBID     USER  PRIORITY       AGE  FAIRSHARE   JOBSIZE  PARTITION     QOS
  65548     fred     62079         1      51077      1000      10000       0
  65549    sally     62080         1      51078      1000      10000       0</pre>  </dd></dl>
<dl> 
<dt>Print the configured weights for each priority component</dt> 

<dd> <pre>$ sprio -w
  JOBID   PRIORITY        AGE  FAIRSHARE    JOBSIZE  PARTITION        QOS
  Weights                1000     100000       1000      10000          1</pre>  </dd></dl> <h2>COPYING</h2>
<p>Copyright (C) 2009 Lawrence Livermore National Security. Produced at Lawrence Livermore National Laboratory (cf, DISCLAIMER). <br/> Copyright (C) 2010-2022 SchedMD LLC.</p>
<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>SEE ALSO</h2>
<p><b>squeue</b>(1), <b>sshare</b>(1)</p>

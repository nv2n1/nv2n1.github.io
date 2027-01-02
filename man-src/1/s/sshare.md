---
title: "sshare(1)"
name: "sshare"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sshare/"
description: "sshare – Tool for listing the shares of associations to a cluster."
---

<p>sshare – Tool for listing the shares of associations to a cluster.</p>
 <h2>SYNOPSIS</h2>
<pre><code>sshare [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p><b>sshare</b> is used to view Slurm share information. This command is only viable when running with the priority/multifactor plugin. The sshare information is derived from a database with the interface being provided by <b>slurmdbd</b> (Slurm Database daemon) which is read in from the slurmctld and used to process the shares available to a given association. sshare provides Slurm share information of Account, User, Raw Shares, Normalized Shares, Raw Usage, Normalized Usage, Effective Usage, the Fair-share factor, the GrpTRESMins limit, Partitions and accumulated currently running TRES-minutes for each association.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b>, <b>--accounts</b>=&lt;<i>account</i>&gt;</dt> 
<dd>Display information for specific accounts (comma separated list).</dd>
</dl>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Display information for all users.</dd>
</dl>
<dl> 
<dt><b>-M</b>, <b>--clusters</b>=&lt;<i>string</i>&gt;</dt> 
<dd>Clusters to issue commands to. Note that the <b>slurmdbd</b> must be up for this option to work properly, unless running in a federation with <b>FederationParameters=fed_display</b> configured.</dd>
</dl>
<dl> 
<dt><b>-o</b>, <b>--format</b>=&lt;<i>output_format</i>&gt;</dt> 
<dd>Comma separated list of fields (use &quot;--helpformat&quot; for a list of available fields).</dd>
</dl>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display a description of sshare options and commands.</dd>
</dl>
<dl> 
<dt><b>-l</b>, <b>--long</b></dt> 
<dd>Long listing - includes the normalized usage information.</dd>
</dl>
<dl> 
<dt><b>--json</b>, <b>--json</b>=<i>list</i>, <b>--json</b>=&lt;<i>data_parser</i>&gt;</dt> 
<dd>Dump information as JSON using the default data_parser plugin or explicit data_parser with parameters. Sorting and formatting arguments will be ignored.</dd>
</dl>
<dl> 
<dt><b>-n</b>, <b>--noheader</b></dt> 
<dd>No header will be added to the beginning of the output.</dd>
</dl>
<dl> 
<dt><b>-p</b>, <b>--parsable</b></dt> 
<dd>Output will be '|' delimited with a '|' at the end.</dd>
</dl>
<dl> 
<dt><b>-P</b>, <b>--parsable2</b></dt> 
<dd>Output will be '|' delimited without a '|' at the end.</dd>
</dl>
<dl> 
<dt><b>-m</b>, <b>--partition</b></dt> 
<dd>If there are association based partitions in the system print their names.</dd>
</dl>
<dl> 
<dt><b>--usage</b></dt> 
<dd>Display a description of sshare options and commands.</dd>
</dl>
<dl> 
<dt><b>-u</b>, <b>--users</b>=&lt;<i>user_list</i>&gt;</dt> 
<dd>Display information for specific users (comma separated list).</dd>
</dl>
<dl> 
<dt><b>-U</b>, <b>--Users</b></dt> 
<dd>If specified only the users information are printed, the parent and ancestors are not displayed.</dd>
</dl>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display more information about the specified options.</dd>
</dl>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display the version number of sshare.</dd>
</dl>
<dl> 
<dt><b>--yaml</b>, <b>--yaml</b>=<i>list</i>, <b>--yaml</b>=&lt;<i>data_parser</i>&gt;</dt> 
<dd>Dump information as YAML using the default data_parser plugin or explicit data_parser with parameters. Sorting and formatting arguments will be ignored.</dd>
</dl> <h2>SSHARE OUTPUT FIELDS</h2>
<dl> 
<dt><b>Account</b></dt> 
<dd>The Account.</dd>
</dl>
<dl> 
<dt><b>User</b></dt> 
<dd>The User.</dd>
</dl>
<dl> 
<dt><b>Raw Shares</b></dt> 
<dd>The raw shares assigned to the user or account.</dd>
</dl>
<dl> 
<dt><b>Norm Shares</b></dt> 
<dd>The shares assigned to the user or account normalized to the total number of assigned shares.</dd>
</dl>
<dl> 
<dt><b>Raw Usage</b></dt> 
<dd>The number of tres-seconds (cpu-seconds if TRESBillingWeights is not defined) of all the jobs charged to the account or user. This number will decay over time when PriorityDecayHalfLife is defined.</dd>
</dl>
<dl> 
<dt><b>Norm Usage</b> (only appears with <b>sshare -l</b> option)</dt> 
<dd>The Raw Usage normalized to the total number of tres-seconds of all jobs run on the cluster, subject to the PriorityDecayHalfLife decay when defined.</dd>
</dl>
<dl> 
<dt><b>Effectv Usage</b></dt> 
<dd>The Effective Usage augments the normalized usage to account for usage from sibling accounts.</dd>
</dl>
<dl> 
<dt><b>FairShare</b></dt> 
<dd>The Fair-Share factor, based on a user's assigned shares and the effective usage charged to them.</dd>
</dl>
<dl> 
<dt><b>GrpTRESMins</b></dt> 
<dd>The TRES-minutes limit set on the account. The total number of cpu minutes that can possibly be used by past, present and future jobs running from this account and its children.</dd>
</dl>
<dl> 
<dt><b>GrpTRESRaw</b></dt> 
<dd>The raw TRES usage that has been used by jobs running from this account and its children.</dd>
</dl>
<dl> 
<dt><b>TRESRunMins</b></dt> 
<dd>The number of TRES-minutes allocated by jobs currently running against the account. Used to limit the combined total number of TRES minutes used by all jobs running with this account and its children. This takes into consideration time limit of running jobs and consumes it, if the limit is reached no new jobs are started until other jobs finish to allow time to free up.</dd>
</dl> <h2>FAIR_TREE MODIFICATIONS</h2>
<p>When PriorityFlags=FAIR_TREE is set (the default, unless NO_FAIR_TREE is set), calculations are done differently. As a result, the following fields are added or modified:</p>

<dl> 
<dt><b>Norm Shares</b></dt> 
<dd>The shares assigned to the user or account normalized to the total number of assigned shares within the level.</dd>
</dl>
<dl> 
<dt><b>Effectv Usage</b></dt> 
<dd>Effectv Usage is the association's usage normalized with its parent.</dd>
</dl>
<dl> 
<dt><b>Level FS</b> (only appears with <b>sshare -l</b> option)</dt> 
<dd>This is the association's fairshare value compared to its siblings, calculated as Norm Shares / Effectv Usage. If an association is over-served, the value is between 0 and 1. If an association is under-served, the value is greater than 1. Associations with no usage receive the highest possible value, infinity.</dd>
</dl>
<p>More information about Fair Tree can be found in doc/html/fair_tree.html or at https://slurm.schedmd.com/fair_tree.html</p>
 <h2>PERFORMANCE</h2>
<p>Executing <b>sshare</b> sends a remote procedure call to <b>slurmctld</b>. If enough calls from <b>sshare</b> or other Slurm client commands that send remote procedure calls to the <b>slurmctld</b> daemon come in at once, it can result in a degradation of performance of the <b>slurmctld</b> daemon, possibly resulting in a denial of service.</p>
<p>Do not run <b>sshare</b> or other Slurm client commands that send remote procedure calls to <b>slurmctld</b> from loops in shell scripts or other programs. Ensure that programs limit calls to <b>sshare</b> to the minimum necessary for the information you are trying to gather.</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<p>Some <b>sshare</b> options may be set via environment variables. These environment variables, along with their corresponding options, are listed below. (Note: Command line options will always override these settings.)</p>

<dl> 
<dt><b>SLURM_CONF</b></dt> 
<dd>The location of the Slurm configuration file.</dd>
</dl>
<dl> 
<dt><b>SLURM_DEBUG_FLAGS</b></dt> 
<dd>Specify debug flags for sshare to use. See DebugFlags in the <b>slurm.conf</b>(5) man page for a full list of flags. The environment variable takes precedence over the setting in the slurm.conf.</dd>
</dl>
<dl> 
<dt><b>SLURM_JSON</b></dt> 
<dd>Control JSON serialization:</dd>
</dl> <dl> 
<dt><b>compact</b></dt> 
<dd>Output JSON as compact as possible.</dd>
</dl>
<dl> 
<dt><b>pretty</b></dt> 
<dd>Output JSON in pretty format to make it more readable.</dd>
</dl> 
<dl> 
<dt><b>SLURM_YAML</b></dt> 
<dd>Control YAML serialization:</dd>
</dl> <dl> 
<dt><b>compact</b> Output YAML as compact as possible.</dt> 

</dl>
<dl> 
<dt><b>pretty</b> Output YAML in pretty format to make it more readable.</dt> 

</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Display information about users in a particular account:</dt> 

<dd> <pre>$ sshare -A &lt;Account&gt;</pre>  </dd></dl>
<dl> 
<dt>Display information about a specific user in a parsable format:</dt> 

<dd> <pre>$ sshare --parsable --users=&lt;User&gt;</pre>  </dd></dl> <h2>COPYING</h2>
<p>Copyright (C) 2008 Lawrence Livermore National Security. Produced at Lawrence Livermore National Laboratory (cf, DISCLAIMER). <br/> Copyright (C) 2010-2022 SchedMD LLC.</p>
<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b>slurm.conf</b>(5), <b>slurmdbd</b>(8)</p>

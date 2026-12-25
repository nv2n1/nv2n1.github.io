---
title: "mountstats(8)"
name: "mountstats"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mountstats/"
description: "mountstats – Displays various NFS client per-mount statistics"
---

<p>mountstats – Displays various NFS client per-mount statistics</p> <h2>SYNOPSIS</h2>
<p>mountstats [-h|--help] [-v|--version] [-f|--file infile] [-S|--since sincefile] [ [-n|--nfs] | [-r|--rpc] | [-R|--raw] | [-x|--xprt] ] [mountpoint]...</p><p>mountstats iostat [-h|--help] [-v|--version] [-f|--file infile] [-S|--since sincefile] [interval] [count] [mountpoint]...</p><p>mountstats nfsstat [-h|--help] [-v|--version] [-f|--file infile] [-S|--since sincefile] [-3] [-4] [mountpoint]...</p><h2>DESCRIPTION</h2>
<p>The <b>mountstats</b> command displays various NFS client statistics for each given <i>mountpoint</i>.</p>
<p>If no <i>mountpoint</i> is given, statistics will be displayed for all NFS mountpoints on the client.</p> <h3>Sub-commands</h3>
<p>Valid <b><a href="/docs/linux/man/8-mountstats/">mountstats</a></b>(8) subcommands are:</p>
<dl> 
<dt><b>mountstats</b></dt> 
<dd>Display a combination of per-op RPC statistics, NFS event counts, and NFS byte counts. This is the default sub-command that will be executed if no sub-command is given.</dd> 
<dt><b>iostat</b></dt> 
<dd>Display iostat-like statistics.</dd> 
<dt><b>nfsstat</b></dt> 
<dd>Display nfsstat-like statistics.</dd>
</dl> <h2>OPTIONS</h2> <h3>Options valid for all sub-commands</h3>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>show the help message and exit</dd> 
<dt><b>-v, --version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-f </b><i>infile</i>, <b>--file </b><i>infile</i></dt> 
<dd>Read stats from <i>infile</i> instead of <i>/proc/self/mountstats</i>. <i>infile</i> must be in the same format as <i>/proc/self/mountstats</i>. This may be used with the <b>-S</b>|<b>--since</b> options to display the delta between two different points in time. This may not be used with the <i>interval</i> or <i>count</i> options of the <b>iostat</b> sub-command.</dd> 
<dt><b>-S </b><i>sincefile</i>, <b>--since </b><i>sincefile</i></dt> 
<dd>Show difference between current stats and those in <i>sincefile</i>. <i>sincefile</i> must be in the same format as <i>/proc/self/mountstats</i>. This may be used with the <b>-f</b>|<b>--file</b> options to display the delta between two different points in time. This may not be used with the <i>interval</i> or <i>count</i> options of the <b>iostat</b> sub-command.</dd>
</dl> <h3>Options specific to the mountstats sub-command</h3>
<p><b>-n, --nfs</b> Display only the NFS statistics</p>
<dl> 
<dt><b>-r, --rpc</b></dt> 
<dd>Display only the RPC statistics</dd> 
<dt><b>-R, --raw</b></dt> 
<dd>Display only the raw statistics. This is intended for use with the <b>-f</b>|<b>--file</b> and <b>-S</b>|<b>--since</b> options.</dd> 
<dt><b>-x, --xprt</b></dt> 
<dd>Display only the transport statistics</dd>
</dl> <h3>Options specific to the iostat sub-command</h3>
<dl> 
<dt><i>interval</i></dt> 
<dd>Specifies the amount of time in seconds between each report. The first report contains statistics for the time since each file system was mounted. Each subsequent report contains statistics collected during the interval since the previous report. This may not be used with the <b>-f</b>|<b>--file</b> or <b>-S</b>|<b>--since</b> options.</dd> 
<dt><i>count</i></dt> 
<dd>Determines the number of reports generated at <i>interval</i> seconds apart. If the <i>interval</i> parameter is specified without the <i>count</i> parameter, the command generates reports continuously. This may not be used with the <b>-f</b>|<b>--file</b> or <b>-S</b>|<b>--since</b> options.</dd>
</dl> <h3>Options specific to the nfsstat sub-command</h3>
<dl> 
<dt><b>-3</b></dt> 
<dd>Show only NFS version 3 statistics. The default is to show both version 3 and version 4 statistics.</dd> 
<dt><b>-4</b></dt> 
<dd>Show only NFS version 4 statistics. The default is to show both version 3 and version 4 statistics.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/proc/self/mountstats</b></dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>iostat</b>(8), <b><a href="/docs/linux/man/8-nfsiostat/">nfsiostat</a></b>(8), <b><a href="/docs/linux/man/8-nfsstat/">nfsstat</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Chuck Lever &lt;chuck.lever@oracle.com&gt;</p>

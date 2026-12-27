---
title: "atoprc(5)"
name: "atoprc"
section: "5"
letter: "a"
url: "/docs/linux/man/5-atoprc/"
description: "atoprc – atop/atopsar related rcfile"
---

<p><b>atoprc</b> - atop/atopsar related rcfile</p> <h2>DESCRIPTION</h2>
<p>This manual page documents the rcfile of the <i>atop</i> and <i>atopsar</i> commands. These commands can be used to monitor the system and process load on a Linux system.</p>
<p>The atoprc file contains the default settings. These settings are read during startup, first from the system-wide rcfile <i>/etc/atoprc</i> and after that from the user-specific rcfile <i>~/.atoprc</i> (so system-wide settings can be overruled by an individual user). The options in both rcfiles are identical.</p> <h2>OPTIONS</h2>
<p>The rcfile contains keyword-value pairs, one on every line (blank lines and lines starting with a #-sign are ignored). <br/> The following keywords can be specified:</p>
<dl> 
<dt><b>flags</b></dt> 
<dd>A list of default flags for <b>atop</b> can be defined here. The flags which are allowed are 't', 'B', 'H', 'G', '2' till '9', 'g', 'm', 'd', 'n', 'u', 'p', 's', 'c', 'v', 'C', 'M', 'D', 'N', 'A', 'a', 'y', 'Y', 'f', 'F', 'R', '1', 'e', 'E' and 'x'.</dd> 
<dt><b>twindir</b></dt> 
<dd>The default absolute path name of the temporary directory in which the twin file should be allocated.</dd> 
<dt><b>interval</b></dt> 
<dd>The default interval value in seconds.</dd> 
<dt><b>linelen</b></dt> 
<dd>The length of a screen line when sending output to a file or pipe (default 80).</dd> 
<dt><b>username</b></dt> 
<dd>Regular expression or one numerical UID to select the users for which (active) processes will be shown.</dd> 
<dt><b>procname</b></dt> 
<dd>The default regular expression for the process names to be shown.</dd> 
<dt><b>maxlinecpu</b></dt> 
<dd>The maximum number of active CPUs that will be shown.</dd> 
<dt><b>maxlinegpu</b></dt> 
<dd>The maximum number of active GPUs that will be shown.</dd> 
<dt><b>maxlinelvm</b></dt> 
<dd>The maximum number of active logical volumes that will be shown.</dd> 
<dt><b>maxlinemdd</b></dt> 
<dd>The maximum number of active multiple devices that will be shown.</dd> 
<dt><b>maxlinedisk</b></dt> 
<dd>The maximum number of active disks that will be shown.</dd> 
<dt><b>maxlinenfsm</b></dt> 
<dd>The maximum number of NFS mounts that will be shown on an NFS client.</dd> 
<dt><b>maxlineintf</b></dt> 
<dd>The maximum number of active network interfaces that will be shown.</dd> 
<dt><b>maxlinecont</b></dt> 
<dd>The maximum number of active containers that will be shown.</dd> 
<dt><b>maxlineifb</b></dt> 
<dd>The maximum number of Infiniband ports that will be shown.</dd> 
<dt><b>maxlinenuma</b></dt> 
<dd>The maximum number of NUMA node metrics that will be shown. Notice that two lines are shown for each NUMA node.</dd> 
<dt><b>maxlinellc</b></dt> 
<dd>The maximum number of lines with LLC metrics that will be shown.</dd> 
<dt><b>cpucritperc</b></dt> 
<dd>The busy percentage considered critical for a processor (see section COLORS in the man-page of the <i>atop</i> command). This percentage is used to determine a weighted percentage for line coloring and sorting of active processes in text mode. When this value is zero, no line coloring or automatic sorting is performed for this resource.</dd> 
<dt><b>dskcritperc</b></dt> 
<dd>The busy percentage considered critical for a disk (see section COLORS in the man-page of the <i>atop</i> command). This percentage is used to determine a weighted percentage for line coloring and sorting of active processes in text mode. When this value is zero, no line coloring or automatic sorting is performed for this resource.</dd> 
<dt><b>netcritperc</b></dt> 
<dd>The busy percentage considered critical for a network interface (see section COLORS in the man-page of the <i>atop</i> command). This percentage is used to determine a weighted percentage for line coloring and sorting of active processes in text mode. When this value is zero, no line coloring or automatic sorting is performed for this resource.</dd> 
<dt><b>memcritperc</b></dt> 
<dd>The percentage considered critical for memory utilization (see section COLORS in the man-page of the <i>atop</i> command). This percentage is used to determine a weighted percentage for line coloring and sorting of active processes in text mode. When this value is zero, no line coloring or automatic sorting is performed for this resource.</dd> 
<dt><b>swpcritperc</b></dt> 
<dd>The occupation percentage considered critical for swap space (see section COLORS in the man-page of the <i>atop</i> command). This percentage is used to determine a weighted percentage for line coloring and sorting of active processes in text mode. When this value is zero, no line coloring or automatic sorting is performed for this resource.</dd> 
<dt><b>swoutcritsec</b></dt> 
<dd>The number of pages swapped out per second considered critical for for memory utilization (see section COLORS in the man-page of the <i>atop</i> command). This threshold is used in combination with 'memcritperc' to determine a weighted percentage for line coloring and sorting of active processes in text mode. When this value is zero, no line coloring or automatic sorting is performed for this resource.</dd> 
<dt><b>almostcrit</b></dt> 
<dd>A percentage of the critical percentage to determine if the resource is almost critical (see section COLORS in the man-page of the <i>atop</i> command). When this value is zero, no line coloring for `almost critical' is performed.</dd> 
<dt><b>cpubarwidth</b></dt> 
<dd>Number of columns used per bar in the processor bar graph. The default value is 0 which means that the bar width will be scaled automatically (the wider the terminal, the more columns per bar up to a maximum of three). With the value 1, 2 or 3 the number of bars can be statically pinned to that number of columns, with one column of white space in between the bars.</dd> 
<dt><b>colorinfo</b></dt> 
<dd>Definition of color name for information messages (default: green) in text mode. <br/> Allowed colors are: red green yellow blue magenta cyan black white.</dd> 
<dt><b>colorthread</b></dt> 
<dd>Definition of color name for thread-specific lines when using the 'y' option (default: yellow). <br/> Allowed colors are: red green yellow blue magenta cyan black white.</dd> 
<dt><b>coloralmost</b></dt> 
<dd>Definition of color name for almost critical resources (default: cyan) in text mode. <br/> Allowed colors are: red green yellow blue magenta cyan black white.</dd> 
<dt><b>colorcritical</b></dt> 
<dd>Definition of color name for critical resources (default: red) in text mode. <br/> Allowed colors are: red green yellow blue magenta cyan black white.</dd> 
<dt><b>atopsarflags</b></dt> 
<dd>A list of default flags for <b>atopsar</b> can be defined here. The flags that are allowed are 'S', 'x', 'C', 'M', 'H', 'a', 'A' and the flags to select one or more specific reports.</dd> 
<dt><b>perfevents</b></dt> 
<dd>Defines whether or not the CPU cycle counter should be retrieved by <b>atop</b> via the 'perf' counters. The values 'auto' (default), 'enable' or 'disable' can be specified. In case of 'auto', the CPU cycle counter will not be retrieved on virtual machines due to the overhead of reading this counter in a guest.</dd> 
<dt><b>pacctdir</b></dt> 
<dd>The name of the topdirectory used by the <b>atopacctd</b> daemon. In this directory, the daemon creates a subdirectory <b>pacct_shadow.d</b> in which files will be written containing the process accounting records. The default topdirectory is <b>/run</b> and this option only has to be specified when the <b>atopacctd</b> daemon is started with an alternative topdirectory as command line argument. <br/> This option can only be specified in the <b>/etc/atoprc</b> file (on system level)!</dd>
</dl>
<p>An example of the <b>/etc/atoprc</b> or <b>~/.atoprc</b> file:</p>
<dl> 
<dt> </dt> 
<dd>flags         Aaf <br/> interval      5 <br/> username <br/> procname <br/> maxlinecpu    4 <br/> maxlinedisk   10 <br/> maxlineintf   5 <br/> cpucritperc   80 <br/> almostcrit    90 <br/> atopsarflags  CMH <br/> ownprocline   PID:50 VGROW:40 RGROW:45 COMMAND-LINE:50 <br/> ownpagline    PAGSCAN:3 BLANKBOX:0 PAGSWIN:3 PAGSWOUT:7</dd>
</dl>
<p>The keywords 'ownprocline' and 'ownpagline' are explained in the subsequent section.</p> <h2>OWN DEFINITION OF OUTPUT LINE</h2>
<p>Via the rcfile it is possible to define the layout of the output lines yourself, i.e. you can define the layout of one line with process information with the keyword 'ownprocline' (to be selected with the key 'o' or the flag -o) and you can redefine all lines with system information.</p>
<p>The layout of an output-line can be defined as follows (notice that this should be specified as one line in the rcfile):</p>
<p>   keyword   &lt;columnid&gt;:&lt;prio&gt; [&lt;columnid&gt;:&lt;prio&gt; ...]</p>
<p>The <b>columnid</b> is the symbolic name of a column that should shown at this position in the output line. <br/> The <b>prio</b> is a positive integer value that determines which columns have precedence whenever not all specified columns fit into the current screen-width. The higher value, the higher priority. <br/> The column-specifications should be separated by a space. The order in which columns have been specified is the order in which they will be shown, with respect to their priority (columns that do not fit, will be dropped dynamically).</p>
<p>A special columnid for system lines is 'BLANKBOX'. This indicates that an empty column is required at this position. Also this special columnid is followed by a priority (usually low).</p>
<p>The following definition can be specified for process information:</p>
<dl> 
<dt><b>ownprocline</b></dt> 
<dd>The columnids are the names of the columns that are shown in the normal output of the process-related lines that are shown by <i>atop</i> such as 'PID', 'CMD', 'S', .... The only exception is the special columnid 'SORTITEM' that is used to show one of the columns CPU%/DSK%/MEM%/NET%, depending on the chosen sort-criterium. <br/> An example of a user-defined process line:</dd> 
<dt> </dt> 
<dd>ownprocline   PID:20 PPID:10 SYSCPU:15 USRCPU:15 VGROW:14 VSIZE:12 RGROW:14 RSIZE:12 ST:8 EXC:7 S:11 SORTITEM:18 CMD:20</dd>
</dl>
<p>The following definitions are used internally by <i>atop</i> as the default system lines (you can redefine each of them in the rcfile as one line):</p>
<dl> 
<dt><b>ownsysprcline</b></dt> 
<dd>Redefinition of line labeled with 'PRC':</dd> 
<dt> </dt> 
<dd>ownsysprcline   PRCSYS:8 PRCUSER:8 BLANKBOX:0 PRCNPROC:7 PRCNZOMBIE:5 PRCCLONES:4 BLANKBOX:0 PRCNNEXIT:6</dd> 
<dt><b>ownallcpuline</b></dt> 
<dd>Redefinition of line labeled with 'CPU' for total CPU-utilization:</dd> 
<dt> </dt> 
<dd>ownallcpuline   CPUSYS:8 CPUUSER:7 CPUIRQ:4 BLANKBOX:0 CPUIDLE:5 CPUWAIT:6 BLANKBOX:0 CPUSTEAL:1 CPUGUEST:3</dd> 
<dt><b>ownonecpuline</b></dt> 
<dd>Redefinition of line labeled with 'CPU' for utilization of one CPU:</dd> 
<dt> </dt> 
<dd>ownonecpuline   CPUISYS:8 CPUIUSER:7 CPUIIRQ:4 BLANKBOX:0 CPUIIDLE:5 CPUIWAIT:6 BLANKBOX:0 CPUISTEAL:1 CPUIGUEST:3</dd> 
<dt><b>owncplline</b></dt> 
<dd>Redefinition of line labeled with 'CPL':</dd> 
<dt> </dt> 
<dd>owncplline   CPLAVG1:4 CPLAVG5:3 CPLAVG15:2 BLANKBOX:0 CPLCSW:6 CPLINTR:5 BLANKBOX:0 CPLNUMCPU:1</dd> 
<dt><b>ownmemline</b></dt> 
<dd>Redefinition of line labeled with 'MEM':</dd> 
<dt> </dt> 
<dd>ownmemline   MEMTOT:2 MEMFREE:5 MEMCACHE:3 MEMDIRTY:1 MEMBUFFER:3 MEMSLAB:3 BLANKBOX:0 BLANKBOX:0 BLANKBOX:0 BLANKBOX:0</dd> 
<dt><b>ownswpline</b></dt> 
<dd>Redefinition of line labeled with 'SWP':</dd> 
<dt> </dt> 
<dd>ownswpline   SWPTOT:3 SWPFREE:4 BLANKBOX:0 BLANKBOX:0 BLANKBOX:0 BLANKBOX:0 BLANKBOX:0 BLANKBOX:0 SWPCOMMITTED:5 SWPCOMMITLIM:6</dd> 
<dt><b>ownpagline</b></dt> 
<dd>Redefinition of line labeled with 'PAG':</dd> 
<dt> </dt> 
<dd>ownpagline   PAGSCAN:3 PAGSTALL:1 BLANKBOX:0 PAGSWIN:4 PAGSWOUT:3</dd> 
<dt><b>owndskline</b></dt> 
<dd>Redefinition of lines labeled with 'LVM', 'MDD' and 'DSK':</dd> 
<dt> </dt> 
<dd>owndskline   DSKNAME:8 DSKBUSY:7 DSKNREAD:6 DSKNWRITE:6 DSKKBPERRD:4 DSKKBPERWR:4 DSKMBPERSECRD:5 DSKMBPERSECWR:5 DSKAVQUEUE:1 DSKAVIO:5</dd> 
<dt><b>ownnettrline</b></dt> 
<dd>Redefinition of line labeled with 'NET' for transport:</dd> 
<dt> </dt> 
<dd>ownnettrline   NETTRANSPORT:9 NETTCPI:8 NETTCPO:8 NETUDPI:8 NETUDPO:8 NETTCPACTOPEN:6 NETTCPPASVOPEN:5 NETTCPRETRANS:4 NETTCPINERR:3 NETTCPORESET:20 NETUDPNOPORT:1 NETUDPINERR:3</dd> 
<dt><b>ownnetnetline</b></dt> 
<dd>Redefinition of line labeled with 'NET' for network:</dd> 
<dt> </dt> 
<dd>ownnetnetline   NETNETWORK:5 NETIPI:4 NETIPO:4 NETIPFRW:4 NETIPDELIV:4 BLANKBOX:0 BLANKBOX:0 BLANKBOX:0 NETICMPIN:1 NETICMPOUT:1</dd> 
<dt><b>ownnetifline</b></dt> 
<dd>Redefinition of line labeled with 'NET' for interfaces:</dd> 
<dt> </dt> 
<dd>ownnetifline   NETNAME:8 NETPCKI:7 NETPCKO:7 NETSPEEDIN:6 NETSPEEDOUT:6 NETCOLLIS:3 NETMULTICASTIN:2 NETRCVERR:5 NETSNDERR:5 NETRCVDROP:4 NETSNDDROP:4</dd>
</dl>
<p>The lines above are shown in the order as shown by <i>atop</i> in combination with the <b>-f</b> flag (in a very wide window you should be able to see all of the columns).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-atop/">atop</a>(1),</b> <b><a href="/docs/linux/man/1-atopsar/">atopsar</a>(1),</b> <b>atopacctd(8),</b> <b>netatop(4),</b> <b>netatopd(8),</b> <b><a href="/docs/linux/man/8-logrotate/">logrotate</a>(8)</b> <br/> <b>https://www.atoptool.nl</b></p> <h2>AUTHOR</h2>
<p>Gerlof Langeveld (gerlof.langeveld@atoptool.nl) <br/> JC van Winkel</p>

---

title: "mpstat(1)"
name: "mpstat"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpstat/"
description: "mpstat – Report processors related statistics."
---

<p>mpstat – Report processors related statistics.</p>
 <h2>SYNOPSIS</h2>
<pre><code>mpstat [ -A ] [ --dec={ 0 | 1 | 2 } ] [ -H ] [ -n ] [ -u ] [ -T
    ] [ -V ] [ -I { keyword[,...] | ALL } ] [ -N {
    node_list | ALL } ] [ -o JSON ] [ -P { cpu_list
    | ALL } ] [ interval [ count ] ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mpstat</b> command writes to standard output activities for each available processor, processor 0 being the first one. Global average activities among all processors are also reported. The <b>mpstat</b> command can be used on both SMP and UP machines, but in the latter, only global average activities will be printed. If no activity has been selected, then the default report is the CPU utilization report.</p>
<p>The <i>interval</i> parameter specifies the amount of time in seconds between each report. A value of 0 (or no parameters at all) indicates that processors statistics are to be reported for the time since system startup (boot). The <i>count </i>parameter can be specified in conjunction with the <i>interval</i> parameter if this one is not set to zero. The value of <i>count</i> determines the number of reports generated at <i>interval </i>seconds apart. If the <i>interval</i> parameter is specified without the <i>count </i>parameter, the <b>mpstat</b> command generates reports continuously.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b></dt> 
<dd>This option is equivalent to specifying <b>-n -u -I ALL</b>. This option also implies specifying <b>-N ALL -P ALL</b> unless these options are explicitly set on the command line.</dd> 
<dt><b>--dec={ 0 | 1 | 2 }</b></dt> 
<dd>Specify the number of decimal places to use (0 to 2, default value is 2).</dd> 
<dt><b>-H</b></dt> 
<dd>Also detect and display statistics for physically hotplugged vCPUs.</dd> 
<dt><b>-I { </b><i>keyword</i><b>[,...] | ALL }</b></dt> 
<dd>Report interrupts statistics. Possible <i>keywords </i>are <b>CPU</b>, <b>SCPU</b>, and <b>SUM</b>.</dd>
</dl>

<p>With the <b>CPU</b> keyword, the number of each individual interrupt received per second by the CPU or CPUs is displayed. Interrupts are those listed in <i>/proc/interrupts </i>file.</p><p>With the <b>SCPU</b> keyword, the number of each individual software interrupt received per second by the CPU or CPUs is displayed. This option works only with kernels 2.6.31 and later. Software interrupts are those listed in <i>/proc/softirqs </i>file.</p>
<p>With the <b>SUM </b>keyword, the <b>mpstat</b> command reports the total number of interrupts per processor. The following values are displayed:</p>

<dl> 
<dt>CPU</dt> 
<dd>Processor number. The keyword <b>all</b> indicates that statistics are calculated as averages among all processors.  </dd> 
<dt>intr/s</dt> 
<dd>Show the total number of interrupts received per second by the CPU or CPUs.</dd>
<dd>The <b>ALL</b> keyword is equivalent to specifying all the keywords above and therefore all the interrupts statistics are displayed.</dd></dl>
<dl> 
<dt><b>-N { </b><i>node_list </i><b>| ALL }</b></dt> 
<dd>Indicate the NUMA nodes for which statistics are to be reported. <i>node_list</i> is a list of comma-separated values or range of values (e.g., <b>0,2,4-7,12-</b>). Note that node <b>all</b> is the global average among all nodes. The <b>ALL</b> keyword indicates that statistics are to be reported for all nodes.</dd> 
<dt><b>-n</b></dt> 
<dd>Report summary CPU statistics based on NUMA node placement. The following values are displayed:</dd>
</dl> <dl> 
<dt>NODE</dt> 
<dd>Logical NUMA node number. The keyword <b>all</b> indicates that statistics are calculated as averages among all nodes.</dd>
<dd>All the other fields are the same as those displayed with option <b>-u </b>(see below).</dd></dl>
<dl> 
<dt><b>-o JSON</b></dt> 
<dd>Display the statistics in JSON (JavaScript Object Notation) format. JSON output field order is undefined, and new fields may be added in the future.</dd> 
<dt><b>-P { </b><i>cpu_list </i><b>| ALL }</b></dt> 
<dd>Indicate the processors for which statistics are to be reported. <i>cpu_list</i> is a list of comma-separated values or range of values (e.g., <b>0,2,4-7,12-</b>). Note that processor 0 is the first processor, and processor <b>all</b> is the global average among all processors. The <b>ALL</b> keyword indicates that statistics are to be reported for all processors. Offline processors are not displayed.</dd> 
<dt><b>-T</b></dt> 
<dd>Display topology elements in the CPU report (see option <b>-u</b> below). The following elements are displayed:</dd>
</dl> <dl> 
<dt>CORE</dt> 
<dd>Logical core number.</dd> 
<dt>SOCK</dt> 
<dd>Logical socket number.</dd> 
<dt>NODE</dt> 
<dd>Logical NUMA node number.</dd>
</dl> <dl> 
<dt><b>-u</b></dt> 
<dd>Report CPU utilization. The following values are displayed:</dd>
</dl> <dl> 
<dt>CPU</dt> 
<dd>Processor number. The keyword <i>all</i> indicates that statistics are calculated as averages among all processors.</dd> 
<dt>%usr</dt> 
<dd>Show the percentage of CPU utilization that occurred while executing at the user level (application).</dd> 
<dt>%nice</dt> 
<dd>Show the percentage of CPU utilization that occurred while executing at the user level with nice priority.</dd> 
<dt>%sys</dt> 
<dd>Show the percentage of CPU utilization that occurred while executing at the system level (kernel). Note that this does not include time spent servicing hardware and software interrupts.</dd> 
<dt>%iowait</dt> 
<dd>Show the percentage of time that the CPU or CPUs were idle during which the system had an outstanding disk I/O request.</dd> 
<dt>%irq</dt> 
<dd>Show the percentage of time spent by the CPU or CPUs to service hardware interrupts.</dd> 
<dt>%soft</dt> 
<dd>Show the percentage of time spent by the CPU or CPUs to service software interrupts.</dd> 
<dt>%steal</dt> 
<dd>Show the percentage of time spent in involuntary wait by the virtual CPU or CPUs while the hypervisor was servicing another virtual processor.</dd> 
<dt>%guest</dt> 
<dd>Show the percentage of time spent by the CPU or CPUs to run a virtual processor.</dd> 
<dt>%gnice</dt> 
<dd>Show the percentage of time spent by the CPU or CPUs to run a niced guest.</dd> 
<dt>%idle</dt> 
<dd>Show the percentage of time that the CPU or CPUs were idle and the system did not have an outstanding disk I/O request.</dd>
</dl> <dl> 
<dt><b>-V</b></dt> 
<dd>Print version number then exit.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The <b>mpstat</b> command takes into account the following environment variable:</p>
<dl> 
<dt><b>S_COLORS</b></dt> 
<dd>By default statistics are displayed in color when the output is connected to a terminal. Use this variable to change the settings. Possible values for this variable are <i>never</i>, <i>always </i>or <i>auto</i> (the latter is equivalent to the default settings). <br/> Please note that the color (being red, yellow, or some other color) used to display a value is not indicative of any kind of issue simply because of the color. It only indicates different ranges of values.</dd> 
<dt><b>S_COLORS_SGR</b></dt> 
<dd>Specify the colors and other attributes used to display statistics on the terminal. Its value is a colon-separated list of capabilities that defaults to <b>I=32;22:N=34;1:W=35;1:X=31;1:Z=34;22</b>. Supported capabilities are:</dd>
</dl> <dl> 
<dt><b>I=</b></dt> 
<dd>SGR (Select Graphic Rendition) substring for CPU number.</dd> 
<dt><b>N=</b></dt> 
<dd>SGR substring for non-zero statistics values.</dd> 
<dt><b>W=</b> (or <b>M=</b>)</dt> 
<dd>SGR substring for percentage values in the range from 75% to 90% (or in the range 10% to 25% depending on the metric's meaning).</dd> 
<dt><b>X=</b> (or <b>H=</b>)</dt> 
<dd>SGR substring for percentage values greater than or equal to 90% (or lower than or equal to 10% depending on the metric's meaning).</dd> 
<dt><b>Z=</b></dt> 
<dd>SGR substring for zero values.</dd>
</dl> <dl> 
<dt><b>S_TIME_FORMAT</b></dt> 
<dd>If this variable exists and its value is <b>ISO</b> then the current locale will be ignored when printing the date in the report header. The <b>mpstat</b> command will use the ISO 8601 format (YYYY-MM-DD) instead. The timestamp will also be compliant with ISO 8601 format.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>mpstat 2 5</b></dt> 
<dd>Display five reports of global statistics among all processors at two second intervals.</dd> 
<dt><b>mpstat -P ALL 2 5</b></dt> 
<dd>Display five reports of statistics for all processors at two second intervals.  </dd>
</dl> <h2>BUGS</h2>
<p><i>/proc </i>filesystem must be mounted for the <b>mpstat </b>command to work.</p>
 <h2>FILES</h2>
<p><i>/proc </i>contains various files with system statistics.</p>
 <h2>AUTHOR</h2>
<p>Sebastien Godard (sysstat &lt;at&gt; orange.fr)</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sar/">sar</a></b>(1), <b><a href="/docs/linux/man/1-pidstat/">pidstat</a></b>(1), <b><a href="/docs/linux/man/1-iostat/">iostat</a></b>(1), <b><a href="/docs/linux/man/8-vmstat/">vmstat</a></b>(8)</p>
<p><i>https://github.com/sysstat/sysstat</i> <br/> <i>https://sysstat.github.io/</i></p>

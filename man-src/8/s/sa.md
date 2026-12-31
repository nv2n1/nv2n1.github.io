---
title: "sa(8)"
name: "sa"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sa/"
description: "sa – summarizes accounting information"
---

<p>sa – summarizes accounting information</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>sa</b></dt> 
<dd>[ <b>-a</b> | <b>--list-all-names</b> ] <br/> [ <b>-b</b> | <b>--sort-sys-user-div-calls</b> ] <br/> [ <b>-c</b> | <b>--percentages</b> ] [ <b>-d</b> | <b>--sort-avio</b> ] <br/> [ <b>-D</b> | <b>--sort-tio</b> ] [ <b>-f</b> | <b>--not-interactive</b> ] <br/> [ <b>-i</b> | <b>--dont-read-summary-files</b> ] <br/> [ <b>-j</b> | <b>--print-seconds</b> ] [ <b>-k</b> | <b>--sort-cpu-avmem</b> ] <br/> [ <b>-K</b> | <b>--sort-ksec</b> ] [ <b>-l</b> | <b>--separate-times</b> ] <br/> [ <b>-m</b> | <b>--user-summary</b> ] [ <b>-n</b> | <b>--sort-num-calls</b> ] <br/> [ <b>-p</b> | <b>--show-paging</b> ] [ <b>-P</b> | <b>--show-paging-avg</b> ] <br/> [ <b>-r</b> | <b>--reverse-sort</b> ] [ <b>-s</b> | <b>--merge</b> ] <br/> [ <b>-t</b> | <b>--print-ratio</b> ] [ <b>-u</b> | <b>--print-users</b> ] <br/> [ <b>-v</b><i> num</i> | <b>--threshold</b><i> num</i> ] [ <b>--sort-real-time</b> ] <br/> [ <b>--debug</b> ] [ <b>-V</b> | <b>--version</b> ] [ <b>-h</b> | <b>--help</b> ] <br/> [ <b>--other-usracct-file </b><i>filename</i> ] [ <b>--ahz</b><i> hz</i> ] <br/> [ <b>--other-savacct-file </b><i>filename</i> ] <br/> [ [ <b>--other-acct-file </b> ] <i>filename</i> ]</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>sa</b> summarizes information about previously executed commands as recorded in the <i>acct</i> file. In addition, it condenses this data into a summary file named <i>savacct</i> which contains the number of times the command was called and the system resources used. The information can also be summarized on a per-user basis; <b>sa</b> will save this information into a file named <i>usracct.</i></p>
<p>If no arguments are specified, <b>sa</b> will print information about all of the commands in the <i>acct</i> file.</p>
<p>If called with a file name as the last argument, <b>sa</b> will use that file instead of the system's default <i>acct</i> file.</p>
<p>By default, <b>sa</b> will sort the output by sum of user and system time. If command names have unprintable characters, or are only called once, <b>sa</b> will sort them into a group called `***other'. If more than one sorting option is specified, the list will be sorted by the one specified last on the command line.</p>
<p>The output fields are labeled as follows:</p>
<dl> 
<dt><i>cpu</i></dt> 
<dd>sum of system and user time in cpu minutes</dd> 
<dt><i>re</i></dt> 
<dd>&quot;elapsed time&quot; in minutes</dd> 
<dt><i>k</i></dt> 
<dd>cpu-time averaged core usage, in 1k units</dd> 
<dt><i>avio</i></dt> 
<dd>average number of I/O operations per execution</dd> 
<dt><i>tio</i></dt> 
<dd>total number of I/O operations</dd> 
<dt><i>k*sec</i></dt> 
<dd>cpu storage integral (kilo-core seconds)</dd> 
<dt><i>u</i></dt> 
<dd>user cpu time in cpu seconds</dd> 
<dt><i>s</i></dt> 
<dd>system time in cpu seconds</dd>
</dl>
<p>Note that these column titles do not appear in the first row of the table, but after each numeric entry (as units of measurement) in every row. For example, you might see `79.29re', meaning 79.29 cpu seconds of &quot;real time&quot;.</p>
<p>An asterisk will appear after the name of commands that forked but didn't call <b>exec.</b></p>
<p>GNU <b>sa</b> takes care to implement a number of features not found in other versions. For example, most versions of <b>sa</b> don't pay attention to flags like `--print-seconds' and `--sort-num-calls' when printing out commands when combined with the `--user-summary' or `--print-users' flags. GNU <b>sa</b> pays attention to these flags if they are applicable. Also, MIPS' <b>sa</b> stores the average memory use as a short rather than a double, resulting in some round-off errors. GNU <b>sa</b> uses double the whole way through.</p> <h2>OPTIONS</h2>
<p>The availability of these program options depends on your operating system. In specific, the members that appear in the <b>struct acct</b> of your system's process accounting header file (usually <i>acct.h</i> ) determine which flags will be present. For example, if your system's <b>struct acct</b> doesn't have the `ac_mem' field, the installed version of <b>sa</b> will not support the `--sort-cpu-avmem', `--sort-ksec', `-k', or `-K' options.</p>
<p>In short, all of these flags may not be available on your machine.</p>
<dl> 
<dt><b>-a, --list-all-names</b></dt> 
<dd>Force <b>sa</b> not to sort those command names with unprintable characters and those used only once into the <i>***other</i> group.</dd> 
<dt><b>-b, --sort-sys-user-div-calls</b></dt> 
<dd>Sort the output by the sum of user and system time divided by the number of calls.</dd> 
<dt><b>-c, --percentages</b></dt> 
<dd>Print percentages of total time for the command's user, system, and real time values.</dd> 
<dt><b>-d, --sort-avio</b></dt> 
<dd>Sort the output by the average number of disk I/O operations.</dd> 
<dt><b>-D, --sort-tio</b></dt> 
<dd>Print and sort the output by the total number of disk I/O operations.</dd> 
<dt><b>-f, --not-interactive</b></dt> 
<dd>When using the `--threshold' option, assume that all answers to interactive queries will be affirmative.</dd> 
<dt><b>-i, --dont-read-summary-files</b></dt> 
<dd>Don't read the information in the system's default <i>savacct</i> file.</dd> 
<dt><b>-j, --print-seconds</b></dt> 
<dd>Instead of printing total minutes for each category, print seconds per call.</dd> 
<dt><b>-k, --sort-cpu-avmem</b></dt> 
<dd>Sort the output by cpu time average memory usage.</dd> 
<dt><b>-K, --sort-ksec</b></dt> 
<dd>Print and sort the output by the cpu-storage integral.</dd> 
<dt><b>-l, --separate-times</b></dt> 
<dd>Print separate columns for system and user time; usually the two are added together and listed as `cpu'.</dd> 
<dt><b>-m, --user-summary</b></dt> 
<dd>Print the number of processes and number of CPU minutes on a per-user basis.</dd> 
<dt><b>-n, --sort-num-calls</b></dt> 
<dd>Sort the output by the number of calls. This is the default sorting method.</dd> 
<dt><b>-p, --show-paging</b></dt> 
<dd>Print the number of minor and major pagefaults and swaps.</dd> 
<dt><b>-P, --show-paging-avg</b></dt> 
<dd>Print the number of minor and major pagefaults and swaps divided by the number of calls.</dd> 
<dt><b>-r, --reverse-sort</b></dt> 
<dd>Sort output items in reverse order.</dd> 
<dt><b>-s, --merge</b></dt> 
<dd>Merge the summarized accounting data into the summary files <i>savacct</i> and <i>usracct.</i></dd> 
<dt><b>-t, --print-ratio</b></dt> 
<dd>For each entry, print the ratio of real time to the sum of system and user times. If the sum of system and user times is too small to report--the sum is zero--`*ignore*' will appear in this field.</dd> 
<dt><b>-u, --print-users</b></dt> 
<dd>For each command in the accounting file, print the userid and command name. After printing all entries, quit. *Note*: this flag supersedes all others.</dd> 
<dt><b>-v</b><i> num </i><b>--threshold</b><i> num</i></dt> 
<dd>Print commands which were executed <i>num</i> times or fewer and await a reply from the terminal. If the response begins with `y', add the command to the `**junk**' group.</dd> 
<dt><b>--separate-forks</b></dt> 
<dd>It really doesn't make any sense to me that the stock version of <b>sa</b> separates statistics for a particular executable depending on whether or not that command forked. Therefore, GNU <b>sa</b> lumps this information together unless this option is specified.</dd> 
<dt><b>--ahz</b><i> hz</i></dt> 
<dd>Use this flag to tell the program what <b>AHZ</b> should be (in hertz). This option is useful if you are trying to view an <i>acct</i> file created on another machine which has the same byte order and file format as your current machine, but has a different value for <b>AHZ.</b></dd> 
<dt><b>--debug</b></dt> 
<dd>Print verbose internal information.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print the version number of <b>sa.</b></dd> 
<dt><b>-h, --help</b></dt> 
<dd>Prints the usage string and default locations of system files to standard output and exits.</dd> 
<dt><b>--sort-real-time</b></dt> 
<dd>Sort the output by the &quot;real time&quot; field.</dd> 
<dt><b>--other-usracct-file</b><i> filename</i></dt> 
<dd>Write summaries by user ID to <i>filename</i> rather than the system's default <i>usracct</i> file.</dd> 
<dt><b>--other-savacct-file</b><i> filename</i></dt> 
<dd>Write summaries by command name to <i>filename</i> rather than the system's default <i>SAVACCT</i> file.</dd> 
<dt><b>--other-acct-file</b><i> filename</i></dt> 
<dd>Read from the file <i>filename</i> instead of the system's default <i>ACCT</i> file.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>acct</i></dt> 
<dd>The raw system wide process accounting file. See <b><a href="/docs/linux/man/5-acct/">acct</a></b>(5) for further details.</dd> 
<dt><i>savacct</i></dt> 
<dd>A summary of system process accounting sorted by command.</dd> 
<dt><i>usracct</i></dt> 
<dd>A summary of system process accounting sorted by user ID.</dd>
</dl> <h2>BUGS</h2>
<p>There is not yet a wide experience base for comparing the output of GNU <b>sa</b> with versions of <b>sa</b> in many other systems. The problem is that the data files grow big in a short time and therefore require a lot of disk space.</p> <h2>AUTHOR</h2>
<p>The GNU accounting utilities were written by Noel Cragg &lt;noel@gnu.ai.mit.edu&gt;. The man page was adapted from the accounting texinfo page by Susan Kleinmann &lt;sgk@sgk.tiac.net&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-acct/">acct</a></b>(5), <b><a href="/docs/linux/man/1-ac/">ac</a></b>(1)</p>

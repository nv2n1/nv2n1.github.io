---

title: "ps(1)"
name: "ps"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ps/"
description: "ps – report a snapshot of the current processes."
---

<p>ps – report a snapshot of the current processes.</p> <h2>SYNOPSIS</h2>
<pre><code>ps [option ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>ps</b> displays information about a selection of the active processes. If you want a repetitive update of the selection and the displayed information, use <b>top</b> instead.</p>
<p>This version of <b>ps</b> accepts several kinds of options.</p>
<dl> 
<dt>•</dt> 
<dd>Unix options, which may be grouped and must be preceded by a dash.</dd> 
<dt>•</dt> 
<dd>BSD options, which may be grouped and must not be used with a dash.</dd> 
<dt>•</dt> 
<dd>GNU long options, which are preceded by two dashes.</dd>
</dl>
<p>Options of different types may be freely mixed, but conflicts can appear. There are some synonymous options, which are functionally identical, due to the many standards and <b>ps</b> implementations that this <b>ps</b> is compatible with.</p>
<p>By default, <b>ps</b> selects all processes with the same effective user ID (euid=EUID) as the current user and associated with the same terminal as the invoker. It displays the process ID (pid=PID), the terminal associated with the process (tname=TTY), the cumulated CPU time in [DD-]hh:mm:ss format (time=TIME), and the executable name (ucmd=CMD). Output is unsorted by default.</p>
<p>The use of BSD-style options will add process state (stat=STAT) to the default display and show the command args (args=COMMAND) instead of the executable name. You can override this with the <b>PS_FORMAT</b> environment variable. The use of BSD-style options will also change the process selection to include processes on other terminals (TTYs) that are owned by you; alternately, this may be described as setting the selection to be the set of all processes filtered to exclude processes owned by other users or not on a terminal. These effects are not considered when options are described as being &quot;identical&quot; below, so <b>-M</b> will be considered identical to <b>Z</b> and so on.</p>
<p>Except as described below, process selection options are additive. The default selection is discarded, and then the selected processes are added to the set of processes to be displayed. A process will thus be shown if it meets any of the given selection criteria.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>To see every process on the system using standard syntax:</dt> 
<dd><b>ps -e</b> <br/> <b>ps -ef</b> <br/> <b>ps -eF</b> <br/> <b>ps -ely</b></dd> 
<dt>To see every process on the system using BSD syntax:</dt> 
<dd><b>ps ax</b> <br/> <b>ps axu</b></dd> 
<dt>To print a process tree:</dt> 
<dd><b>ps -ejH</b> <br/> <b>ps axjf</b></dd> 
<dt>To get info about threads:</dt> 
<dd><b>ps -eLf</b> <br/> <b>ps axms</b></dd> 
<dt>To get security info:</dt> 
<dd><b>ps -eo euser,ruser,suser,fuser,f,comm,label</b> <br/> <b>ps axZ</b> <br/> <b>ps -eM</b></dd> 
<dt>To see every process running as root (real &amp; effective ID) in user format:</dt> 
<dd><b>ps -U root -u root u</b></dd> 
<dt>To see every process with a user-defined format:</dt> 
<dd><b>ps -eo pid,tid,class,rtprio,ni,pri,psr,pcpu,stat,wchan:14,comm</b> <br/> <b>ps axo stat,euid,ruid,tty,tpgid,sess,pgrp,ppid,pid,pcpu,comm</b> <br/> <b>ps -Ao pid,tt,user,fname,tmout,f,wchan</b></dd> 
<dt>Print only the process IDs of syslogd:</dt> 
<dd><b>ps -C syslogd -o pid=</b></dd> 
<dt>Print only the name of PID 42:</dt> 
<dd><b>ps -q 42 -o comm=</b></dd>
</dl> <h2>SIMPLE PROCESS SELECTION</h2>
<dl> 
<dt><b>a</b></dt> 
<dd>Lift the BSD-style &quot;only yourself&quot; restriction, which is imposed upon the set of all processes when some BSD-style (without &quot;-&quot;) options are used or when the <b>ps</b> personality setting is BSD-like. The set of processes selected in this manner is in addition to the set of processes selected by other means. An alternate description is that this option causes <b>ps</b> to list all processes with a terminal (tty), or to list all processes when used together with the <b>x</b> option.</dd> 
<dt><b>-A</b></dt> 
<dd>Select all processes. Identical to <b>-e</b>.</dd> 
<dt><b>-a</b></dt> 
<dd>Select all processes except both session leaders (see <i><a href="/docs/linux/man/2-getsid/">getsid</a></i>(2)) and processes not associated with a terminal.</dd> 
<dt><b>-d</b></dt> 
<dd>Select all processes except session leaders.</dd> 
<dt><b>--deselect</b></dt> 
<dd>Select all processes except those that fulfill the specified conditions (negates the selection). Identical to <b>-N</b>.</dd> 
<dt><b>-e</b></dt> 
<dd>Select all processes. Identical to <b>-A</b>.</dd> 
<dt><b>g</b></dt> 
<dd>Really all, even session leaders. This flag is obsolete and may be discontinued in a future release. It is normally implied by the <b>a</b> flag, and is only useful when operating in the sunos4 personality.</dd> 
<dt><b>-N</b></dt> 
<dd>Select all processes except those that fulfill the specified conditions (negates the selection). Identical to <b>--deselect</b>.</dd> 
<dt><b>T</b></dt> 
<dd>Select all processes associated with this terminal. Identical to the <b>t</b> option without any argument.</dd> 
<dt><b>r</b></dt> 
<dd>Restrict the selection to only running processes.</dd> 
<dt><b>x</b></dt> 
<dd>Lift the BSD-style &quot;must have a tty&quot; restriction, which is imposed upon the set of all processes when some BSD-style (without &quot;-&quot;) options are used or when the <b>ps</b> personality setting is BSD-like. The set of processes selected in this manner is in addition to the set of processes selected by other means. An alternate description is that this option causes <b>ps</b> to list all processes owned by you (same EUID as <b>ps</b>), or to list all processes when used together with the <b>a</b> option.</dd>
</dl> <h2>PROCESS SELECTION BY LIST</h2>
<p>These options accept a single argument in the form of a blank-separated or comma-separated list. They can be used multiple times. For example: <b>ps -p &quot;1 2&quot; -p 3,4</b></p>
<dl> 
<dt><i>123</i></dt> 
<dd>Identical to <b>--pid <i>123</i>.</b></dd> 
<dt>+<i>123</i></dt> 
<dd>Identical to <b>--sid <i>123</i>.</b></dd> 
<dt>-<i>123</i></dt> 
<dd>Select by process group ID (PGID).</dd> 
<dt><b>-C</b><i> cmdlist</i></dt> 
<dd>Select by command name. This selects the processes whose executable name is given in <i>cmdlist</i>. NOTE: The command name is not the same as the command line. Previous versions of procps and the kernel truncated this command name to 15 characters. This limitation is no longer present in both. If you depended on matching only 15 characters, you may no longer get a match.</dd> 
<dt><b>-G</b><i> grplist</i></dt> 
<dd>Select by real group ID (RGID) or name. This selects the processes whose real group name or ID is in the <i>grplist</i> list. The real group ID identifies the group of the user who created the process, see <i><a href="/docs/linux/man/2-getgid/">getgid</a></i>(2).</dd> 
<dt><b>-g</b><i> grplist</i></dt> 
<dd>Select by session OR by effective group name. Selection by session is specified by many standards, but selection by effective group is the logical behavior that several other operating systems use. This <b>ps</b> will select by session when the list is completely numeric (as sessions are). Group ID numbers will work only when some group names are also specified. See the <b>-s</b> and <b>--group</b> options.</dd> 
<dt><b>--Group</b><i> grplist</i></dt> 
<dd>Select by real group ID (RGID) or name. Identical to <b>-G</b>.</dd> 
<dt><b>--group</b><i> grplist</i></dt> 
<dd>Select by effective group ID (EGID) or name. This selects the processes whose effective group name or ID is in <i>grplist</i>. The effective group ID describes the group whose file access permissions are used by the process (see <i><a href="/docs/linux/man/2-getegid/">getegid</a></i>(2)). The <b>-g</b> option is often an alternative to <b>--group</b>.</dd> 
<dt><b>p</b><i> pidlist</i></dt> 
<dd>Select by process ID. Identical to <b>-p</b> and <b>--pid</b>.</dd> 
<dt><b>-p</b><i> pidlist</i></dt> 
<dd>Select by PID. This selects the processes whose process ID numbers appear in <i>pidlist</i>. Identical to <b>p</b> and <b>--pid</b>.</dd> 
<dt><b>--pid</b><i> pidlist</i></dt> 
<dd>Select by process ID. Identical to <b>-p</b> and <b>p</b>.</dd> 
<dt><b>--ppid</b><i> pidlist</i></dt> 
<dd>Select by parent process ID. This selects the processes with a parent process ID in <i>pidlist</i>. That is, it selects processes that are children of those listed in <i>pidlist</i>.</dd> 
<dt><b>q</b><i> pidlist</i></dt> 
<dd>Select by process ID (quick mode). Identical to <b>-q</b> and <b>--quick-pid</b>.</dd> 
<dt><b>-q</b><i> pidlist</i></dt> 
<dd>Select by PID (quick mode). This selects the processes whose process ID numbers appear in <i>pidlist</i>. With this option <b>ps</b> reads the necessary info only for the pids listed in the <i>pidlist</i> and doesn't apply additional filtering rules. The order of pids is unsorted and preserved. No additional selection options, sorting and forest type listings are allowed in this mode. Identical to <b>q</b> and <b>--quick-pid</b>.</dd> 
<dt><b>--quick-pid</b><i> pidlist</i></dt> 
<dd>Select by process ID (quick mode). Identical to <b>-q</b> and <b>q</b>.</dd> 
<dt><b>-s</b><i> sesslist</i></dt> 
<dd>Select by session ID. This selects the processes with a session ID specified in <i>sesslist</i>.</dd> 
<dt><b>--sid</b><i> sesslist</i></dt> 
<dd>Select by session ID. Identical to <b>-s</b>.</dd> 
<dt><b>t</b><i> ttylist</i></dt> 
<dd>Select by tty. Nearly identical to <b>-t</b> and <b>--tty</b>, but can also be used with an empty <i>ttylist</i> to indicate the terminal associated with <b>ps</b>. Using the <b>T</b> option is considered cleaner than using <b>t</b> with an empty <i>ttylist</i>.</dd> 
<dt><b>-t</b><i> ttylist</i></dt> 
<dd>Select by tty. This selects the processes associated with the terminals given in <i>ttylist</i>. Terminals (ttys, or screens for text output) can be specified in several forms: /dev/ttyS1, ttyS1, S1. A plain &quot;-&quot; may be used to select processes not attached to any terminal.</dd> 
<dt><b>--tty</b><i> ttylist</i></dt> 
<dd>Select by terminal. Identical to <b>-t</b> and <b>t</b>.</dd> 
<dt><b>U</b><i> userlist</i></dt> 
<dd>Select by effective user ID (EUID) or name. This selects the processes whose effective user name or ID is in <i>userlist</i>. The effective user ID describes the user whose file access permissions are used by the process (see <i><a href="/docs/linux/man/2-geteuid/">geteuid</a></i>(2)). Identical to <b>-u</b> and <b>--user</b>.</dd> 
<dt><b>-U</b><i> userlist</i></dt> 
<dd>Select by real user ID (RUID) or name. It selects the processes whose real user name or ID is in the <i>userlist</i> list. The real user ID identifies the user who created the process, see <i><a href="/docs/linux/man/2-getuid/">getuid</a></i>(2).</dd> 
<dt><b>-u</b><i> userlist</i></dt> 
<dd>Select by effective user ID (EUID) or name. This selects the processes whose effective user name or ID is in <i>userlist</i>.</dd>
</dl>
<p>The effective user ID describes the user whose file access permissions are used by the process (see <i><a href="/docs/linux/man/2-geteuid/">geteuid</a></i>(2)). Identical to <b>U</b> and <b>--user</b>.</p>
<dl> 
<dt><b>--User</b><i> userlist</i></dt> 
<dd>Select by real user ID (RUID) or name. Identical to <b>-U</b>.</dd> 
<dt><b>--user</b><i> userlist</i></dt> 
<dd>Select by effective user ID (EUID) or name. Identical to <b>-u</b> and <b>U</b>.</dd>
</dl> <h2>OUTPUT FORMAT CONTROL</h2>
<p>These options are used to choose the information displayed by <b>ps</b>. The output may differ by personality. The options in brackets at the end of the description are the format equivalents.</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>Show different scheduler information for the <b>-l</b> option. (<b>-O cls,pri</b>).</dd> 
<dt><b>--context</b></dt> 
<dd>Display security context format (for SELinux). (<b>-o pid,context,cmd</b>).</dd> 
<dt><b>-f</b></dt> 
<dd>Do full-format listing. This option can be combined with many other Unix-style options to add additional columns. It also causes the command arguments to be printed. When used with <b>-L</b>, the NLWP (number of threads) and LWP (thread ID) columns will be added. See the <b>c</b> option, the format keyword <b>args</b>, and the format keyword <b>comm</b>. (<b>-o uid,pid,ppid,c,stime,tty,time,cmd</b>).</dd> 
<dt><b>-F</b></dt> 
<dd>Extra full format. See the <b>-f</b> option, which <b>-F</b> implies. (<b>-o uid,pid,ppid,c,sz,rss,psr,stime,tty,time,cmd</b>).</dd> 
<dt><b>--format</b><i> format</i></dt> 
<dd>user-defined format. Identical to <b>-o</b> and <b>o</b>.</dd> 
<dt><b>j</b></dt> 
<dd>BSD job control format. (<b>-o ppid,pid,pgid,sid,tty,tpgid,stat,uid,time,cmd a</b>)</dd> 
<dt><b>-j</b></dt> 
<dd>Jobs format. (<b>-o pid,pgid,sid,tty,time,ucmd</b>)</dd> 
<dt><b>l</b></dt> 
<dd>Display BSD long format. (<b>-o f,uid,pid,ppid,pri,ni,vsz,rss,wchan,stat,tty,time,cmd a</b>)</dd> 
<dt><b>-l</b></dt> 
<dd>Long format. The <b>-y</b> option is often useful with this. (<b>-o f,uid,pid,ppid,c,pri,ni,addr,sz,wchan,tty,time,ucmd</b>)</dd> 
<dt><b>-M</b></dt> 
<dd>Add a column of security data. Identical to <b>Z</b> (for SELinux). (<b>-o context,pid,tty,time,ucmd</b>)</dd> 
<dt><b>O</b><i> format</i></dt> 
<dd>is preloaded <b>o</b> (overloaded). The BSD <b>O</b> option can act like <b>-O</b> (user-defined output format with some common fields predefined) or can be used to specify sort order. Heuristics are used to determine the behavior of this option. To ensure that the desired behavior is obtained (sorting or formatting), specify the option in some other way (e.g., with <b>-O</b> or <b>--sort</b>). When used as a formatting option, it is identical to <b>-O</b>, with the BSD personality.</dd> 
<dt><b>-O</b><i> format</i></dt> 
<dd>Like <b>-o</b>, but preloaded with some default columns. Identical to <b>-o pid,</b><i>format</i><b>,state,tname,time,command</b> or <b>-o pid,</b><i>format</i><b>,tname,time,cmd</b><i>,</i> see <b>-o</b> below.</dd> 
<dt><b>o</b><i> format</i></dt> 
<dd>Specify user-defined format. Identical to <b>-o</b> and <b>--format</b>.</dd> 
<dt><b>-o</b><i> format</i></dt> 
<dd>User-defined format. <i>format</i> is a single argument in the form of a blank-separated or comma-separated list, which offers a way to specify individual output columns. The recognized keywords are described in the <b>STANDARD FORMAT SPECIFIERS</b> section below. Headers may be renamed (<b>ps -o pid,ruser=RealUser -o comm=Command</b>) as desired. If all column headers are empty (<b>ps -o pid= -o comm=</b>) then the header line will not be output. Column width will increase as needed for wide headers; this may be used to widen up columns such as WCHAN (<b>ps -o pid,wchan=WIDE-WCHAN-COLUMN -o comm</b>). Explicit width control (<b>ps opid,wchan:42,cmd</b>) is offered too. The behavior of <b>ps -o pid=X,comm=Y</b> varies with personality; output may be one column named &quot;X,comm=Y&quot; or two columns named &quot;X&quot; and &quot;Y&quot;. Use multiple <b>-o</b> options when in doubt. Use the <b>PS_FORMAT</b> environment variable to specify a default as desired; DefSysV and DefBSD are macros that may be used to choose the default Unix or BSD columns.</dd> 
<dt><b>-P</b></dt> 
<dd>Add a column showing <b>psr</b>. (<b>-o pid,psr,s,tty,time,ucmd</b>)</dd> 
<dt><b>s</b></dt> 
<dd>Display signal format. (<b>-o uid,pid,pending,blocked,ignored,caught,stat,tty,bsdtime,cmd a</b>)</dd> 
<dt><b>u</b></dt> 
<dd>Display user-oriented format. (<b>-o user,pid,pcpu,pmem,vsz,rss,tty,stat,start_time,bsdtime,args a</b>)</dd> 
<dt><b>v</b></dt> 
<dd>Display virtual memory format. (<b>-o pid,tty,stat,bsdtime,majflt,trs,drs,rss,pmem,args a</b>)</dd> 
<dt><b>X</b></dt> 
<dd>Register format. (<b> -o pid,stackp,esp,eip,tmout,alarm,stat,tty,bsdtime,args a</b>)</dd> 
<dt><b>-y</b></dt> 
<dd>Do not show flags; show rss in place of addr. This option can only be used with <b>-l</b>.</dd> 
<dt><b>Z</b></dt> 
<dd>Add a column of security data. Identical to <b>-M</b> (for SELinux).</dd>
</dl> <h2>OUTPUT MODIFIERS</h2>
<dl> 
<dt><b>c</b></dt> 
<dd>Show the true command name. This is derived from the name of the executable file, rather than from the argv value. Command arguments and any modifications to them are thus not shown. This option effectively turns the <b>args</b> format keyword into the <b>comm</b> format keyword; it is useful with the <b>-f</b> format option and with the various BSD-style format options, which all normally display the command arguments. See the <b>-f</b> option, the format keyword <b>args</b>, and the format keyword <b>comm</b>.</dd> 
<dt><b>--cols</b><i> n</i></dt> 
<dd>Set screen width.</dd> 
<dt><b>--columns</b><i> n</i></dt> 
<dd>Set screen width.</dd> 
<dt><b>--cumulative</b></dt> 
<dd>Include some dead child process data (as a sum with the parent).</dd> 
<dt><b>-D</b><i> format</i></dt> 
<dd>Set the date format of the <b>lstart</b> field to <i>format</i>. This format is parsed by <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) and should be a maximum of 24 characters to not mis-align columns.</dd> 
<dt><b>--date-format</b><i> format</i></dt> 
<dd>Identical to <b>-D</b>.</dd> 
<dt><b>--delimiter</b><i> delim</i></dt> 
<dd>Set the delimiter between each column to <i>delim</i> instead of variable space. Must be a single character.</dd> 
<dt><b>e</b></dt> 
<dd>Show the environment after the command.</dd> 
<dt><b>f</b></dt> 
<dd>ASCII art process hierarchy (forest).</dd> 
<dt><b>--forest</b></dt> 
<dd>ASCII art process tree.</dd> 
<dt><b>h</b></dt> 
<dd>No header. (or, one header per screen in the BSD personality). The <b>h</b> option is problematic. Standard BSD <b>ps</b> uses this option to print a header on each page of output, but older Linux <b>ps</b> uses this option to totally disable the header. This version of <b>ps</b> follows the Linux usage of not printing the header unless the BSD personality has been selected, in which case it prints a header on each page of output. Regardless of the current personality, you can use the long options <b>--headers</b> and <b>--no-headers</b> to enable printing headers each page or disable headers entirely, respectively.</dd> 
<dt><b>-H</b></dt> 
<dd>Show process hierarchy (forest).</dd> 
<dt><b>--headers</b></dt> 
<dd>Repeat header lines, one per page of output.</dd> 
<dt><b>k</b><i> spec</i></dt> 
<dd>Specify sorting order. Sorting syntax is [<b>+</b>|<b>-</b>]<i>key</i>[,[<b>+</b>|<b>-</b>]<i>key</i>[,...]]. Choose a multi-letter key from the <b>STANDARD FORMAT SPECIFIERS</b> section. The &quot;+&quot; is optional since default direction is increasing numerical or lexicographic order. Identical to <b>--sort</b>.</dd>
</dl> <dl> 
 
<dd>Examples: <br/> <b>ps jaxkuid,-ppid,+pid</b> <br/> <b>ps axk comm o comm,args</b> <br/> <b>ps kstart_time -ef</b></dd>
</dl> <dl> 
<dt><b>--lines</b><i> n</i></dt> 
<dd>Set screen height.</dd> 
<dt><b>n</b></dt> 
<dd>Numeric output for WCHAN and USER (including all types of UID and GID).</dd> 
<dt><b>--no-headers</b></dt> 
<dd>Print no header line at all. <b>--no-heading</b> is an alias for this option.</dd> 
<dt><b>O</b><i> order</i></dt> 
<dd>Sorting order (overloaded). The BSD <b>O</b> option can act like <b>-O</b> (user-defined output format with some common fields predefined) or can be used to specify sort order. Heuristics are used to determine the behavior of this option. To ensure that the desired behavior is obtained (sorting or formatting), specify the option in some other way (e.g., with <b>-O</b> or <b>--sort</b>).</dd>
</dl>
<dl> 
 
<dd>For sorting, obsolete BSD <b>O</b> option syntax is <b>O</b>[<b>+</b>|<b>-</b>]<i>k1</i>[,[<b>+</b>|<b>-</b>]<i>k2</i>[,...]]. It orders the processes listing according to the multilevel sort specified by the sequence of one-letter short keys <i>k1</i>,<i>k2</i>, ... described in the <b>OBSOLETE SORT KEYS</b> section below. The &quot;+&quot; is currently optional, merely re-iterating the default direction on a key, but may help to distinguish an <b>O</b> sort from an <b>O</b> format. The &quot;-&quot; reverses direction only on the key it precedes.</dd>
</dl>
<dl> 
<dt><b>--rows</b><i> n</i></dt> 
<dd>Set screen height.</dd> 
<dt><b>S</b></dt> 
<dd>Sum up some information, such as CPU usage, from dead child processes into their parent. This is useful for examining a system where a parent process repeatedly forks off short-lived children to do work.</dd> 
<dt><b>--sort</b><i> spec</i></dt> 
<dd>Specify sorting order. Sorting syntax is [<i>+</i>|<i>-</i>]<i>key</i>[,[<b>+</b>|<b>-</b>]<i>key</i>[,...]]. Choose a multi-letter key from the <b>STANDARD FORMAT SPECIFIERS</b> section. The &quot;+&quot; is optional since default direction is increasing numerical or lexicographic order. Identical to <b>k</b>. For example: <b>ps jax --sort=uid,-ppid,+pid</b></dd> 
<dt><b>--signames</b></dt> 
<dd>Show signal masks using abbreviated signal names and expands the collumn. If the column width cannot show all signals, the column will end with a plus &quot;<i>+</i>&quot;. Columns with only a hyphen have no signals.</dd> 
<dt><b>w</b></dt> 
<dd>Wide output. Use this option twice for unlimited width.</dd> 
<dt><b>-w</b></dt> 
<dd>Wide output. Use this option twice for unlimited width.</dd> 
<dt><b>--width</b><i> n</i></dt> 
<dd>Set screen width.</dd>
</dl> <h2>THREAD DISPLAY</h2>
<dl> 
<dt><b>H</b></dt> 
<dd>Show threads as if they were processes.</dd> 
<dt><b>-L</b></dt> 
<dd>Show threads, possibly with LWP and NLWP columns.</dd> 
<dt><b>m</b></dt> 
<dd>Show threads after processes.</dd> 
<dt><b>-m</b></dt> 
<dd>Show threads after processes.</dd> 
<dt><b>-T</b></dt> 
<dd>Show threads, possibly with SPID column.</dd>
</dl> <h2>OTHER INFORMATION</h2>
<dl> 
<dt><b>--help</b><i> section</i></dt> 
<dd>Print a help message. The <i>section</i> argument can be one of <i>s</i>imple, <i>l</i>ist, <i>o</i>utput, <i>t</i>hreads, <i>m</i>isc, or <i>a</i>ll. The argument can be shortened to one of the underlined letters as in: s|l|o|t|m|a.</dd> 
<dt><b>--info</b></dt> 
<dd>Print debugging info.</dd> 
<dt><b>L</b></dt> 
<dd>List all format specifiers.</dd> 
<dt><b>V</b></dt> 
<dd>Print the procps-ng version.</dd> 
<dt><b>-V</b></dt> 
<dd>Print the procps-ng version.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the procps-ng version.</dd>
</dl> <h2>NOTES</h2>
<p>This <b>ps</b> works by reading the virtual files in /proc. This <b>ps</b> does not need to be setuid kmem or have any privileges to run. Do not give this <b>ps</b> any special permissions.</p>
<p>CPU usage is currently expressed as the percentage of time spent running during the entire lifetime of a process. This is not ideal, and it does not conform to the standards that <b>ps</b> otherwise conforms to. CPU usage is unlikely to add up to exactly 100%.</p>
<p>The SIZE and RSS fields don't count some parts of a process including the page tables, kernel stack, struct thread_info, and struct task_struct. This is usually at least 20 KiB of memory that is always resident. SIZE is the virtual size of the process (code+data+stack).</p>
<p>Processes marked &lt;defunct&gt; are dead processes (so-called &quot;zombies&quot;) that remain because their parent has not destroyed them properly. These processes will be destroyed by <i><a href="/docs/linux/man/8-init/">init</a></i>(8) if the parent process exits.</p>
<p>If the length of the username is greater than the width of the display column, the username will be truncated. See the <b>-o</b> and <b>-O</b> formatting options to customize length.</p>
<p>Commands options such as <b>ps -aux</b> are not recommended as it is a confusion of two different standards. According to the POSIX and Unix standards, the above command asks to display all processes with a TTY (generally the commands users are running) plus all processes owned by a user named <i>x</i>. If that user doesn't exist, then <b>ps</b> will assume you really meant &quot;<b>ps</b> <i>aux</i>&quot;.</p> <h2>PROCESS FLAGS</h2>
<p>The sum of these values is displayed in the &quot;F&quot; column, which is provided by the <b>flags</b> output specifier:</p>
 <table> <tr> <td style="text-align: right;">1</td> <td>forked but didn't exec</td> </tr> <tr> <td style="text-align: right;">4</td> <td>used super-user privileges</td> </tr>
</table> <h2>PROCESS STATE CODES</h2>
<p>Here are the different values that the <b>s</b>, <b>stat</b> and <b>state</b> output specifiers (header &quot;STAT&quot; or &quot;S&quot;) will display to describe the state of a process:</p>
 <table> <tr> <td style="text-align: right;">D</td> <td>uninterruptible sleep (usually I/O)</td> </tr> <tr> <td style="text-align: right;">I</td> <td>idle kernel thread</td> </tr> <tr> <td style="text-align: right;">R</td> <td>running or runnable (on run queue)</td> </tr> <tr> <td style="text-align: right;">S</td> <td>interruptible sleep (waiting for an event to complete)</td> </tr> <tr> <td style="text-align: right;">T</td> <td>stopped by job control signal</td> </tr> <tr> <td style="text-align: right;">t</td> <td>stopped by debugger during the tracing</td> </tr> <tr> <td style="text-align: right;">W</td> <td>paging (not valid since Linux 2.6)</td> </tr> <tr> <td style="text-align: right;">X</td> <td>dead (should never be seen)</td> </tr> <tr> <td style="text-align: right;">Z</td> <td>defunct (“zombie”) process, terminated but not reaped by its parent</td> </tr>
</table> <p>For BSD formats and when the <b>stat</b> keyword is used, additional characters may be displayed:</p>
 <table> <tr> <td style="text-align: right;">&lt;</td> <td>high-priority (not nice to other users)</td> </tr> <tr> <td style="text-align: right;">N</td> <td>low-priority (nice to other users)</td> </tr> <tr> <td style="text-align: right;">L</td> <td>has pages locked into memory (for real-time and custom I/O)</td> </tr> <tr> <td style="text-align: right;">s</td> <td>is a session leader</td> </tr> <tr> <td style="text-align: right;">l</td> <td>is multi-threaded (using CLONE_THREAD, like NPTL pthreads do)</td> </tr> <tr> <td style="text-align: right;">+</td> <td>is in the foreground process group</td> </tr>
</table> <h2>OBSOLETE SORT KEYS</h2>
<p>These keys are used by the BSD <b>O</b> option (when it is used for sorting). The GNU <b>--sort</b> option doesn't use these keys, but the specifiers described below in the <b>STANDARD FORMAT SPECIFIERS</b> section. Note that the values used in sorting are the internal values <b>ps</b> uses and not the &quot;cooked&quot; values used in some of the output format fields (e.g., sorting on tty will sort into device number, not according to the terminal name displayed). Pipe <b>ps</b> output into the <b><a href="/docs/linux/man/1-sort/">sort</a></b>(1) command if you want to sort the cooked values.</p>
<table> <tr> <td><b>KEY</b></td> <td>LONG</td> <td>DESCRIPTION</td> </tr> <tr> <td>c</td> <td>cmd</td> <td>simple name of executable</td> </tr> <tr> <td>C</td> <td>pcpu</td> <td>cpu utilization</td> </tr> <tr> <td>f</td> <td>flags</td> <td>flags as in long format F field</td> </tr> <tr> <td>g</td> <td>pgrp</td> <td>process group ID</td> </tr> <tr> <td>G</td> <td>tpgid</td> <td>controlling tty process group ID</td> </tr> <tr> <td>j</td> <td>cutime</td> <td>cumulative user time</td> </tr> <tr> <td>J</td> <td>cstime</td> <td>cumulative system time</td> </tr> <tr> <td>k</td> <td>utime</td> <td>user time</td> </tr> <tr> <td>m</td> <td>min_flt</td> <td>number of minor page faults</td> </tr> <tr> <td>M</td> <td>maj_flt</td> <td>number of major page faults</td> </tr> <tr> <td>n</td> <td>cmin_flt</td> <td>cumulative minor page faults</td> </tr> <tr> <td>N</td> <td>cmaj_flt</td> <td>cumulative major page faults</td> </tr> <tr> <td>o</td> <td>session</td> <td>session ID</td> </tr> <tr> <td>p</td> <td>pid</td> <td>process ID</td> </tr> <tr> <td>P</td> <td>ppid</td> <td>parent process ID</td> </tr> <tr> <td>r</td> <td>rss</td> <td>resident set size</td> </tr> <tr> <td>R</td> <td>resident</td> <td>resident pages</td> </tr> <tr> <td>s</td> <td>size</td> <td>memory size in kibibytes</td> </tr> <tr> <td>S</td> <td>share</td> <td>amount of shared pages</td> </tr> <tr> <td>t</td> <td>tty</td> <td>the device number of the controlling tty</td> </tr> <tr> <td>T</td> <td>start_time</td> <td>time process was started</td> </tr> <tr> <td>U</td> <td>uid</td> <td>user ID number</td> </tr> <tr> <td>u</td> <td>user</td> <td>user name</td> </tr> <tr> <td>v</td> <td>vsize</td> <td>total VM size in KiB</td> </tr> <tr> <td>y</td> <td>priority</td> <td>kernel scheduling priority</td> </tr>
</table> <h2>AIX FORMAT DESCRIPTORS</h2>
<p>This <b>ps</b> supports AIX format descriptors, which work somewhat like the formatting codes of <i><a href="/docs/linux/man/1-printf/">printf</a></i>(1) and <i><a href="/docs/linux/man/3-printf/">printf</a></i>(3). The <b>NORMAL</b> codes are described in the next section.</p>
<table> <tr> <td><b>CODE</b></td> <td>NORMAL</td> <td>HEADER</td> </tr> <tr> <td>%C</td> <td>pcpu</td> <td>%CPU</td> </tr> <tr> <td>%G</td> <td>group</td> <td>GROUP</td> </tr> <tr> <td>%P</td> <td>ppid</td> <td>PPID</td> </tr> <tr> <td>%U</td> <td>user</td> <td>USER</td> </tr> <tr> <td>%a</td> <td>args</td> <td>COMMAND</td> </tr> <tr> <td>%c</td> <td>comm</td> <td>COMMAND</td> </tr> <tr> <td>%g</td> <td>rgroup</td> <td>RGROUP</td> </tr> <tr> <td>%n</td> <td>nice</td> <td>NI</td> </tr> <tr> <td>%p</td> <td>pid</td> <td>PID</td> </tr> <tr> <td>%r</td> <td>pgid</td> <td>PGID</td> </tr> <tr> <td>%t</td> <td>etime</td> <td>ELAPSED</td> </tr> <tr> <td>%u</td> <td>ruser</td> <td>RUSER</td> </tr> <tr> <td>%x</td> <td>time</td> <td>TIME</td> </tr> <tr> <td>%y</td> <td>tty</td> <td>TTY</td> </tr> <tr> <td>%z</td> <td>vsz</td> <td>VSZ</td> </tr>
</table> <h2>STANDARD FORMAT SPECIFIERS</h2>
<p>Here are the different keywords that may be used to control the output format (e.g., with option <b>-o</b>) or to sort the selected processes with the GNU-style <b>--sort</b> option.</p>
<p>For example: <b>ps -eo pid,user,args --sort user</b></p>
<p>This version of <b>ps</b> tries to recognize most of the keywords used in other implementations of <b>ps</b>.</p>
<p>The following user-defined format specifiers may contain spaces: <b>args</b>, <b>cmd</b>, <b>comm</b>, <b>command</b>, <b>fname</b>, <b>ucmd</b>, <b>ucomm</b>, <b>lstart</b>, <b>bsdstart</b>, <b>start</b>.</p>
<p>Some keywords may not be available for sorting.</p>

<table> <tr style="border-bottom-style: solid;"> <td><b>Code</b></td> <td><b>Header</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>%cpu</b></td> <td><b>%CPU</b></td> <td>cpu utilization of the process in &quot;##.#&quot; format. Currently, it is the CPU time used divided by the time the process has been running (cputime/realtime ratio), expressed as a percentage. It will not add up to 100% unless you are lucky. (alias pcpu ).</td> </tr> <tr> </tr> <tr> <td><b>%mem</b></td> <td><b>%MEM</b></td> <td>ratio of the process's resident set size to the physical memory on the machine, expressed as a percentage. (alias pmem ).</td> </tr> <tr> </tr> <tr> <td><b>ag_id</b></td> <td><b>AGID</b></td> <td>The autogroup identifier associated with a process which operates in conjunction with the CFS scheduler to improve interactive desktop performance.</td> </tr> <tr> </tr> <tr> <td><b>ag_nice</b></td> <td><b>AGNI</b></td> <td>The autogroup nice value which affects scheduling of all processes in that group.</td> </tr> <tr> </tr> <tr> <td><b>args</b></td> <td><b>COMMAND</b></td> <td>A command with all its arguments as a string. Modifications to the arguments may be shown. The output in this column may contain spaces. A process marked “&lt;defunct&gt;” is partly dead, waiting to be fully destroyed by its parent. Sometimes the process arguments will be unavailable; when this happens, ps instead reports the executable name in brackets. (alias cmd &quot;, &quot; command ). See also the comm format keyword, the -f option, and the c option. When specified last, this column will extend to the edge of the display. If ps can not determine the display width, as when output is redirected (piped) into a file or another command, the output width is undefined (it may be 80, unlimited, determined by the TERM variable, and so on). The COLUMNS environment variable, which can be overridden with the --cols &quot;, &quot; --columns &quot; or &quot; --width option may be used to exactly determine the width in this case. The w or -w option may be also be used to adjust width.</td> </tr> <tr> </tr> <tr> <td><b>blocked</b></td> <td><b>BLOCKED</b></td> <td>mask of the blocked signals, see signal (7). According to the width of the field, a 32 or 64-bit mask in hexadecimal format is displayed, unless the <b>--signames</b> option is used. (alias sig_block &quot;, &quot; sigmask ).</td> </tr> <tr> </tr> <tr> <td><b>bsdstart</b></td> <td><b>START</b></td> <td>time the command started. If the process was started less than 24 hours ago, the output format is &quot; HH:MM&quot;, else it is &quot; Mmm:SS&quot; (where Mmm is the three letters of the month). See also lstart ,  start ,  start_time &quot;, and&quot;  stime .</td> </tr> <tr> </tr> <tr> <td><b>bsdtime</b></td> <td><b>TIME</b></td> <td>accumulated cpu time, user + system. The display format is usually &quot;MMM:SS&quot;, but can be shifted to the right if the process used more than 999 minutes of cpu time.</td> </tr> <tr> </tr> <tr> <td><b>c</b></td> <td><b>C</b></td> <td>processor utilization. Currently, this is the integer value of the percent usage over the lifetime of the process. (see %cpu ).</td> </tr> <tr> </tr> <tr> <td><b>caught</b></td> <td><b>CAUGHT</b></td> <td>mask of the caught signals, see signal (7). According to the width of the field, a 32 or 64 bits mask in hexadecimal format is displayed, unless the <b>--signames</b> option is used. (alias sig_catch &quot;, &quot; sigcatch ).</td> </tr> <tr> </tr> <tr> <td><b>cgname</b></td> <td><b>CGNAME</b></td> <td>display name of control groups to which the process belongs.</td> </tr> <tr> </tr> <tr> <td><b>cgroup</b></td> <td><b>CGROUP</b></td> <td>display control groups to which the process belongs.</td> </tr> <tr> </tr> <tr> <td><b>cgroupns</b></td> <td><b>CGROUPNS</b></td> <td>Unique inode number describing the namespace the process belongs to. See namespaces (7).</td> </tr> <tr> </tr> <tr> <td><b>class</b></td> <td><b>CLS</b></td> <td>scheduling class of the process. (alias policy &quot;, &quot; cls ). Field's possible values are: +9n -	not reported TS	SCHED_OTHER FF	SCHED_FIFO RR	SCHED_RR B	SCHED_BATCH ISO	SCHED_ISO IDL	SCHED_IDLE DLN	SCHED_DEADLINE ?	unknown value </td> </tr> <tr> </tr> <tr> <td><b>cls</b></td> <td><b>CLS</b></td> <td>scheduling class of the process. (alias policy &quot;, &quot; cls ). Field's possible values are: +9n -	not reported TS	SCHED_OTHER FF	SCHED_FIFO RR	SCHED_RR B	SCHED_BATCH ISO	SCHED_ISO IDL	SCHED_IDLE DLN	SCHED_DEADLINE ?	unknown value </td> </tr> <tr> </tr> <tr> <td><b>cmd</b></td> <td><b>CMD</b></td> <td>see args . (alias args &quot;, &quot; command ).</td> </tr> <tr> </tr> <tr> <td><b>comm</b></td> <td><b>COMMAND</b></td> <td>command name (only the executable name). The output in this column may contain spaces. (alias ucmd &quot;, &quot; ucomm ). See also the args format keyword, the -f option, and the c option. When specified last, this column will extend to the edge of the display. If ps can not determine display width, as when output is redirected (piped) into a file or another command, the output width is undefined (it may be 80, unlimited, determined by the TERM variable, and so on). The COLUMNS environment variable or --cols option may be used to exactly determine the width in this case. The w  or  -w option may be also be used to adjust width.</td> </tr> <tr> </tr> <tr> <td><b>command</b></td> <td><b>COMMAND</b></td> <td>See args . (alias args &quot;, &quot; command ).</td> </tr> <tr> </tr> <tr> <td><b>cp</b></td> <td><b>CP</b></td> <td>per-mill (tenths of a percent) CPU usage. (see %cpu ).</td> </tr> <tr> </tr> <tr> <td><b>cpu</b></td> <td><b>CPU</b></td> <td>See psr . (alias cpuid &quot;, &quot; lastcpu &quot;, &quot; psr ).</td> </tr> <tr> </tr> <tr> <td><b>cpuid</b></td> <td><b>CPUID</b></td> <td>See psr . (alias cpu &quot;, &quot; lastcpu &quot;, &quot; psr ).</td> </tr> <tr> </tr> <tr> <td><b>cputime</b></td> <td><b>TIME</b></td> <td>cumulative CPU time, &quot;[DD-]hh:mm:ss&quot; format. (alias time ).</td> </tr> <tr> </tr> <tr> <td><b>cputimes</b></td> <td><b>TIME</b></td> <td>cumulative CPU time in seconds (alias times ).</td> </tr> <tr> </tr> <tr> <td><b>cuc</b></td> <td><b>%CUC</b></td> <td>The CPU utilization of a process, including dead children, in an extended &quot;##.###&quot; format. (see also %cpu , c , cp , cuu , pcpu ).</td> </tr> <tr> </tr> <tr> <td><b>cuu</b></td> <td><b>%CUU</b></td> <td>The CPU utilization of a process in an extended &quot;##.###&quot; format. (see also %cpu , c , cp , cuc , pcpu ).</td> </tr> <tr> </tr> <tr> <td><b>docker</b></td> <td><b>DOCKER</b></td> <td>The abbreviated id of the docker container within which a task is running. If a process is not running inside a container, a dash ('-') will be shown.</td> </tr> <tr> </tr> <tr> <td><b>drs</b></td> <td><b>DRS</b></td> <td>data resident set size, the amount of private memory <i>reserved</i> by a process. It is also known as DATA. Such memory may not yet be mapped to rss but will always be included in the vsz amount.</td> </tr> <tr> </tr> <tr> <td><b>egid</b></td> <td><b>EGID</b></td> <td>effective group ID number of the process as a decimal integer. (alias gid ).</td> </tr> <tr> </tr> <tr> <td><b>egroup</b></td> <td><b>EGROUP</b></td> <td>effective group ID of the process. This will be the textual group ID, if it can be obtained and the field width permits, or a decimal representation otherwise. (alias group ).</td> </tr> <tr> </tr> <tr> <td><b>eip</b></td> <td><b>EIP</b></td> <td>instruction pointer. As of kernel 4.9.xx will be zeroed out unless task is exiting or being core dumped.</td> </tr> <tr> </tr> <tr> <td><b>esp</b></td> <td><b>ESP</b></td> <td>stack pointer. As of kernel 4.9.xx will be zeroed out unless task is exiting or being core dumped.</td> </tr> <tr> </tr> <tr> <td><b>etime</b></td> <td><b>ELAPSED</b></td> <td>elapsed time since the process was started, in the form [[DD-]hh:]mm:ss.</td> </tr> <tr> </tr> <tr> <td><b>etimes</b></td> <td><b>ELAPSED</b></td> <td>elapsed time since the process was started, in seconds.</td> </tr> <tr> </tr> <tr> <td><b>environ</b></td> <td><b>ENVIRON</b></td> <td>environment variables for the process.</td> </tr> <tr> <td><b>euid</b></td> <td><b>EUID</b></td> <td>effective user ID (alias uid ).</td> </tr> <tr> </tr> <tr> <td><b>euser</b></td> <td><b>EUSER</b></td> <td>effective user name. This will be the textual user ID, if it can be obtained and the field width permits, or a decimal representation otherwise. The n option can be used to force the decimal representation. (alias uname &quot;, &quot; user ).</td> </tr> <tr> </tr> <tr> <td><b>exe</b></td> <td><b>EXE</b></td> <td>path to the executable. Useful if path cannot be printed via cmd &quot;, &quot; comm or args format options.</td> </tr> <tr> </tr> <tr> <td><b>f</b></td> <td><b>F</b></td> <td>flags associated with the process, see the PROCESS FLAGS section. (alias flag &quot;, &quot; flags ).</td> </tr> <tr> </tr> <tr> <td><b>fds</b></td> <td><b>FDS</b></td> <td>total open file descriptors.</td> </tr> <tr> </tr> <tr> <td><b>fgid</b></td> <td><b>FGID</b></td> <td>filesystem access group ID. (alias fsgid ).</td> </tr> <tr> </tr> <tr> <td><b>fgroup</b></td> <td><b>FGROUP</b></td> <td>filesystem access group ID. This will be the textual group ID, if it can be obtained and the field width permits, or a decimal representation otherwise. (alias fsgroup ).</td> </tr> <tr> </tr> <tr> <td><b>flag</b></td> <td><b>F</b></td> <td>see f . (alias f &quot;, &quot; flags ).</td> </tr> <tr> </tr> <tr> <td><b>flags</b></td> <td><b>F</b></td> <td>see f . (alias f &quot;, &quot; flag ).</td> </tr> <tr> </tr> <tr> <td><b>fname</b></td> <td><b>COMMAND</b></td> <td>first 8 bytes of the base name of the process's executable file. The output in this column may contain spaces.</td> </tr> <tr> </tr> <tr> <td><b>fuid</b></td> <td><b>FUID</b></td> <td>filesystem access user ID. (alias fsuid ).</td> </tr> <tr> </tr> <tr> <td><b>fuser</b></td> <td><b>FUSER</b></td> <td>filesystem access user ID. This will be the textual user ID, if it can be obtained and the field width permits, or a decimal representation otherwise.</td> </tr> <tr> </tr> <tr> <td><b>gid</b></td> <td><b>GID</b></td> <td>see egid . (alias egid ).</td> </tr> <tr> </tr> <tr> <td><b>group</b></td> <td><b>GROUP</b></td> <td>see egroup . (alias egroup ).</td> </tr> <tr> </tr> <tr> <td><b>htprv</b></td> <td><b>HTPRV</b></td> <td>The amount of private memory backed by hugetlbfs page which is not counted in the <b>rss</b> or <b>pss</b> format options.</td> </tr> <tr> </tr> <tr> <td><b>htshr</b></td> <td><b>HTSHR</b></td> <td>The amount of shared memory backed by hugetlbfs page which is not counted in the <b>rss</b> or <b>pss</b> format options.</td> </tr> <tr> </tr> <tr> <td><b>ignored</b></td> <td><b>IGNORED</b></td> <td>mask of the ignored signals, see signal (7). According to the width of the field, a 32 or 64 bits mask in hexadecimal format is displayed, unless the <b>--signames</b> option is used. (alias sig_ignore &quot;, &quot; sigignore ).</td> </tr> <tr> </tr> <tr> <td><b>ipcns</b></td> <td><b>IPCNS</b></td> <td>Unique inode number describing the namespace the process belongs to. See namespaces (7).</td> </tr> <tr> </tr> <tr> <td><b>label</b></td> <td><b>LABEL</b></td> <td>security label, most commonly used for SELinux context data. This is for the Mandatory Access Control (&quot;MAC&quot;) found on high-security systems.</td> </tr> <tr> </tr> <tr> <td><b>lastcpu</b></td> <td><b>C</b></td> <td>See psr . (alias cpu &quot;, &quot; cpuid &quot;, &quot; psr ).</td> </tr> <tr> </tr> <tr> <td><b>lstart</b></td> <td><b>STARTED</b></td> <td>time the command started. This will be in the form &quot;DDD mmm HH:MM:SS YYY&quot; unless changed by the <b>-D</b> option.</td> </tr> <tr> </tr> <tr> <td><b>lsession</b></td> <td><b>SESSION</b></td> <td>displays the login session identifier of a process, if systemd support has been included.</td> </tr> <tr> </tr> <tr> <td><b>luid</b></td> <td><b>LUID</b></td> <td>displays Login ID associated with a process.</td> </tr> <tr> </tr> <tr> <td><b>lwp</b></td> <td><b>LWP</b></td> <td>light weight process (thread) ID of the dispatchable entity (alias spid ,  tid ). See tid for additional information.</td> </tr> <tr> </tr> <tr> <td><b>lxc</b></td> <td><b>LXC</b></td> <td>The name of the lxc container within which a task is running. If a process is not running inside a container, a dash ('-') will be shown.</td> </tr> <tr> </tr> <tr> <td><b>machine</b></td> <td><b>MACHINE</b></td> <td>displays the machine name for processes assigned to VM or container, if systemd support has been included.</td> </tr> <tr> </tr> <tr> <td><b>maj_flt</b></td> <td><b>MAJFLT</b></td> <td>The number of major page faults that have occurred with this process.</td> </tr> <tr> </tr> <tr> <td><b>min_flt</b></td> <td><b>MINFLT</b></td> <td>The number of minor page faults that have occurred with this process.</td> </tr> <tr> </tr> <tr> <td><b>mntns</b></td> <td><b>MNTNS</b></td> <td>Unique inode number describing the namespace the process belongs to. See namespaces (7).</td> </tr> <tr> </tr> <tr> <td><b>netns</b></td> <td><b>NETNS</b></td> <td>Unique inode number describing the namespace the process belongs to. See namespaces (7).</td> </tr> <tr> </tr> <tr> <td><b>ni</b></td> <td><b>NI</b></td> <td>nice value. This ranges from 19 (nicest) to -20 (not nice to others), see nice (1). (alias nice ).</td> </tr> <tr> </tr> <tr> <td><b>nice</b></td> <td><b>NI</b></td> <td>see ni . (alias ni ).</td> </tr> <tr> </tr> <tr> <td><b>nlwp</b></td> <td><b>NLWP</b></td> <td>number of lwps (threads) in the process. (alias thcount ).</td> </tr> <tr> </tr> <tr> <td><b>numa</b></td> <td><b>NUMA</b></td> <td>The node associated with the most recently used processor. A <i>-1</i> means that NUMA information is unavailable.</td> </tr> <tr> </tr> <tr> <td><b>nwchan</b></td> <td><b>WCHAN</b></td> <td>address of the kernel function where the process is sleeping (use wchan if you want the kernel function name).</td> </tr> <tr> </tr> <tr> <td><b>oom</b></td> <td><b>OOM</b></td> <td>Out of Memory Score. The value, ranging from 0 to +1000, used to select task(s) to kill when memory is exhausted.</td> </tr> <tr> </tr> <tr> <td><b>oomadj</b></td> <td><b>OOMADJ</b></td> <td>Out of Memory Adjustment Factor. The value is added to the current out of memory score which is then used to determine which task to kill when memory is exhausted.</td> </tr> <tr> </tr> <tr> <td><b>ouid</b></td> <td><b>OWNER</b></td> <td>displays the Unix user identifier of the owner of the session of a process, if systemd support has been included.</td> </tr> <tr> </tr> <tr> <td><b>pcap</b></td> <td><b>PCAP</b></td> <td>Permitted Capabilites of the process, displayed as a hexadecimal bitmask. See capabilities (7).</td> </tr> <tr> </tr> <tr> <td><b>pcaps</b></td> <td><b>PCAPS</b></td> <td>Permitted Capabilites of the process, displayed as a string of capability names. See capabilities (7).</td> </tr> <tr> </tr> <tr> <td><b>pcpu</b></td> <td><b>%CPU</b></td> <td>see %cpu . (alias %cpu ).</td> </tr> <tr> </tr> <tr> <td><b>pending</b></td> <td><b>PENDING</b></td> <td>mask of the pending signals. See signal (7). Signals pending on the process are distinct from signals pending on individual threads. Use the m option or the -m option to see both. According to the width of the field, a 32 or 64 bits mask in hexadecimal format is displayed, unless the <b>--signames</b> option is used. (alias sig ).</td> </tr> <tr> </tr> <tr> <td><b>pgid</b></td> <td><b>PGID</b></td> <td>process group ID or, equivalently, the process ID of the process group leader. (alias pgrp ).</td> </tr> <tr> </tr> <tr> <td><b>pgrp</b></td> <td><b>PGRP</b></td> <td>see pgid . (alias pgid ).</td> </tr> <tr> </tr> <tr> <td><b>pid</b></td> <td><b>PID</b></td> <td>a number representing the process ID (alias tgid ).</td> </tr> <tr> </tr> <tr> <td><b>pidns</b></td> <td><b>PIDNS</b></td> <td>Unique inode number describing the namespace the process belongs to. See namespaces (7).</td> </tr> <tr> </tr> <tr> <td><b>pmem</b></td> <td><b>%MEM</b></td> <td>see %mem . (alias %mem ).</td> </tr> <tr> </tr> <tr> <td><b>policy</b></td> <td><b>POL</b></td> <td>scheduling class of the process. (alias class &quot;, &quot; cls ). Possible values are: +9n -	not reported TS	SCHED_OTHER FF	SCHED_FIFO RR	SCHED_RR B	SCHED_BATCH ISO	SCHED_ISO IDL	SCHED_IDLE DLN	SCHED_DEADLINE ?	unknown value </td> </tr> <tr> </tr> <tr> <td><b>ppid</b></td> <td><b>PPID</b></td> <td>parent process ID.</td> </tr> <tr> </tr> <tr> <td><b>pri</b></td> <td><b>PRI</b></td> <td>priority of the process. Higher number means higher priority.</td> </tr> <tr> </tr> <tr> <td><b>psr</b></td> <td><b>PSR</b></td> <td>processor that process last executed on. (alias cpu &quot;, &quot; cpuid &quot;, &quot; lastcpu ).</td> </tr> <tr> </tr> <tr> <td><b>pss</b></td> <td><b>PSS</b></td> <td>Proportional share size, the non-swapped physical memory, with shared memory proportionally accounted to all tasks mapping it.</td> </tr> <tr> </tr> <tr> <td><b>rbytes</b></td> <td><b>RBYTES</b></td> <td>Number of bytes which this process really did cause to be fetched from the storage layer.</td> </tr> <tr> </tr> <tr> <td><b>rchars</b></td> <td><b>RCHARS</b></td> <td>Number of bytes which this task has caused to be read from storage.</td> </tr> <tr> </tr> <tr> <td><b>rgid</b></td> <td><b>RGID</b></td> <td>real group ID.</td> </tr> <tr> </tr> <tr> <td><b>rgroup</b></td> <td><b>RGROUP</b></td> <td>real group name. This will be the textual group ID, if it can be obtained and the field width permits, or a decimal representation otherwise.</td> </tr> <tr> </tr> <tr> <td><b>rops</b></td> <td><b>ROPS</b></td> <td>Number of read I/O operations—that is, system calls such as read &quot;(2) and &quot; pread (2).</td> </tr> <tr> </tr> <tr> <td><b>rss</b></td> <td><b>RSS</b></td> <td>resident set size, the non-swapped physical memory that a task has used (in kibibytes). (alias rssize &quot;, &quot; rsz ).</td> </tr> <tr> </tr> <tr> <td><b>rssize</b></td> <td><b>RSS</b></td> <td>see rss . (alias rss &quot;, &quot; rsz ).</td> </tr> <tr> </tr> <tr> <td><b>rsz</b></td> <td><b>RSZ</b></td> <td>see rss . (alias rss &quot;, &quot; rssize ).</td> </tr> <tr> </tr> <tr> <td><b>rtprio</b></td> <td><b>RTPRIO</b></td> <td>realtime priority.</td> </tr> <tr> </tr> <tr> <td><b>ruid</b></td> <td><b>RUID</b></td> <td>real user ID.</td> </tr> <tr> </tr> <tr> <td><b>ruser</b></td> <td><b>RUSER</b></td> <td>real user ID. This will be the textual user ID, if it can be obtained and the field width permits, or a decimal representation otherwise.</td> </tr> <tr> </tr> <tr> <td><b>s</b></td> <td><b>S</b></td> <td>minimal state display (one character). See section PROCESS STATE CODES for the different values. See also stat if you want additional information displayed. (alias state ).</td> </tr> <tr> </tr> <tr> <td><b>sched</b></td> <td><b>SCH</b></td> <td>scheduling policy of the process. The policies SCHED_OTHER (SCHED_NORMAL), SCHED_FIFO, SCHED_RR, SCHED_BATCH, SCHED_ISO, SCHED_IDLE and SCHED_DEADLINE are respectively displayed as 0, 1, 2, 3, 4, 5 and 6.</td> </tr> <tr> </tr> <tr> <td><b>seat</b></td> <td><b>SEAT</b></td> <td>displays the identifier associated with all hardware devices assigned to a specific workplace, if systemd support has been included.</td> </tr> <tr> </tr> <tr> <td><b>sess</b></td> <td><b>SESS</b></td> <td>session ID or, equivalently, the process ID of the session leader. (alias session &quot;, &quot; sid ).</td> </tr> <tr> </tr> <tr> <td><b>sgi_p</b></td> <td><b>P</b></td> <td>processor that the process is currently executing on. Displays &quot;*&quot; if the process is not currently running or runnable.</td> </tr> <tr> </tr> <tr> <td><b>sgid</b></td> <td><b>SGID</b></td> <td>saved group ID. (alias svgid ).</td> </tr> <tr> </tr> <tr> <td><b>sgroup</b></td> <td><b>SGROUP</b></td> <td>saved group name. This will be the textual group ID, if it can be obtained and the field width permits, or a decimal representation otherwise.</td> </tr> <tr> </tr> <tr> <td><b>sid</b></td> <td><b>SID</b></td> <td>see sess . (alias sess &quot;, &quot; session ).</td> </tr> <tr> </tr> <tr> <td><b>sig</b></td> <td><b>PENDING</b></td> <td>see pending . (alias pending &quot;, &quot; sig_pend ).</td> </tr> <tr> </tr> <tr> <td><b>sigcatch</b></td> <td><b>CAUGHT</b></td> <td>see caught . (alias caught &quot;, &quot; sig_catch ).</td> </tr> <tr> </tr> <tr> <td><b>sigignore</b></td> <td><b>IGNORED</b></td> <td>see ignored . (alias ignored &quot;, &quot; sig_ignore ).</td> </tr> <tr> </tr> <tr> <td><b>sigmask</b></td> <td><b>BLOCKED</b></td> <td>see blocked . (alias blocked &quot;, &quot; sig_block ).</td> </tr> <tr> </tr> <tr> <td><b>size</b></td> <td><b>SIZE</b></td> <td>approximate amount of swap space that would be required if the process were to dirty all writable pages and then be swapped out. This number is very rough!</td> </tr> <tr> </tr> <tr> <td><b>slice</b></td> <td><b>SLICE</b></td> <td>displays the slice unit which a process belongs to, if systemd support has been included.</td> </tr> <tr> </tr> <tr> <td><b>spid</b></td> <td><b>SPID</b></td> <td>see lwp . (alias lwp &quot;, &quot; tid ).</td> </tr> <tr> </tr> <tr> <td><b>stackp</b></td> <td><b>STACKP</b></td> <td>address of the bottom (start) of stack for the process.</td> </tr> <tr> </tr> <tr> <td><b>start</b></td> <td><b>STARTED</b></td> <td>time the command started. If the process was started less than 24 hours ago, the output format is &quot;HH:MM:SS&quot;, else it is &quot;  Mmm dd&quot; (where Mmm is a three-letter month name). See also bsdstart &quot;, &quot; start &quot;, &quot; start_time &quot;, and &quot; stime .</td> </tr> <tr> </tr> <tr> <td><b>start_time</b></td> <td><b>START</b></td> <td>starting time or date of the process. Only the year will be displayed if the process was not started the same year ps was invoked, or &quot;MmmDD&quot; if it was not started the same day, or &quot;HH:MM&quot; otherwise. See also bsdstart &quot;, &quot; start &quot;, &quot; lstart &quot;, and &quot; stime .</td> </tr> <tr> </tr> <tr> <td><b>stat</b></td> <td><b>STAT</b></td> <td>multi-character process state. See section PROCESS STATE CODES for the different values meaning. See also s  and  state if you just want the first character displayed.</td> </tr> <tr> </tr> <tr> <td><b>state</b></td> <td><b>S</b></td> <td>see s &quot;. (alias&quot;  s ).</td> </tr> <tr> </tr> <tr> <td><b>stime</b></td> <td><b>STIME</b></td> <td>see <b>start_time</b>. (alias <b>start_time</b>).</td> </tr> <tr> </tr> <tr> <td><b>suid</b></td> <td><b>SUID</b></td> <td>saved user ID. (alias svuid ).</td> </tr> <tr> </tr> <tr> <td><b>supgid</b></td> <td><b>SUPGID</b></td> <td>group ids of supplementary groups, if any. See getgroups (2).</td> </tr> <tr> </tr> <tr> <td><b>supgrp</b></td> <td><b>SUPGRP</b></td> <td>group names of supplementary groups, if any. See getgroups (2).</td> </tr> <tr> </tr> <tr> <td><b>suser</b></td> <td><b>SUSER</b></td> <td>saved user name. This will be the textual user ID, if it can be obtained and the field width permits, or a decimal representation otherwise. (alias svuser ).</td> </tr> <tr> </tr> <tr> <td><b>svgid</b></td> <td><b>SVGID</b></td> <td>see sgid . (alias sgid ).</td> </tr> <tr> </tr> <tr> <td><b>svuid</b></td> <td><b>SVUID</b></td> <td>see suid . (alias suid ).</td> </tr> <tr> </tr> <tr> <td><b>sz</b></td> <td><b>SZ</b></td> <td>size in physical pages of the core image of the process. This includes text, data, and stack space. Device mappings are currently excluded; this is subject to change. See vsz  and  rss .</td> </tr> <tr> </tr> <tr> <td><b>tgid</b></td> <td><b>TGID</b></td> <td>a number representing the thread group to which a task belongs (alias pid ). It is the process ID of the thread group leader.</td> </tr> <tr> </tr> <tr> <td><b>thcount</b></td> <td><b>THCNT</b></td> <td>see nlwp . (alias nlwp ). number of kernel threads owned by the process.</td> </tr> <tr> </tr> <tr> <td><b>tid</b></td> <td><b>TID</b></td> <td>the unique number representing a dispatchable entity (alias spid &quot;, &quot; tid ). This value may also appear as: a process ID (pid); a process group ID (pgrp); a session ID for the session leader (sid); a thread group ID for the thread group leader (tgid); and a tty process group ID for the process group leader (tpgid).</td> </tr> <tr> </tr> <tr> <td><b>time</b></td> <td><b>TIME</b></td> <td>cumulative CPU time, &quot;[DD-]HH:MM:SS&quot; format. (alias cputime ).</td> </tr> <tr> </tr> <tr> <td><b>timens</b></td> <td><b>TIMENS</b></td> <td>Unique inode number describing the namespace the process belongs to. See namespaces (7).</td> </tr> <tr> </tr> <tr> <td><b>times</b></td> <td><b>TIME</b></td> <td>cumulative CPU time in seconds (alias cputimes ).</td> </tr> <tr> </tr> <tr> <td><b>tname</b></td> <td><b>TTY</b></td> <td>controlling tty (terminal). (alias tt &quot;, &quot; tty ).</td> </tr> <tr> </tr> <tr> <td><b>tpgid</b></td> <td><b>TPGID</b></td> <td>ID of the foreground process group on the tty (terminal) that the process is connected to, or -1 if the process is not connected to a tty.</td> </tr> <tr> </tr> <tr> <td><b>trs</b></td> <td><b>TRS</b></td> <td>text resident set size, the amount of physical memory devoted to executable code.</td> </tr> <tr> </tr> <tr> <td><b>tt</b></td> <td><b>TT</b></td> <td>controlling tty (terminal). (alias tname &quot;, &quot; tty ).</td> </tr> <tr> </tr> <tr> <td><b>tty</b></td> <td><b>TT</b></td> <td>controlling tty (terminal). (alias tname &quot;, &quot; tt ).</td> </tr> <tr> </tr> <tr> <td><b>ucmd</b></td> <td><b>CMD</b></td> <td>see comm . (alias comm &quot;, &quot; ucomm ).</td> </tr> <tr> </tr> <tr> <td><b>ucomm</b></td> <td><b>COMMAND</b></td> <td>see comm . (alias comm &quot;, &quot; ucmd ).</td> </tr> <tr> </tr> <tr> <td><b>uid</b></td> <td><b>UID</b></td> <td>see euid . (alias euid ).</td> </tr> <tr> </tr> <tr> <td><b>uname</b></td> <td><b>USER</b></td> <td>see euser . (alias euser &quot;, &quot; user ).</td> </tr> <tr> </tr> <tr> <td><b>unit</b></td> <td><b>UNIT</b></td> <td>displays unit which a process belongs to, if systemd support has been included.</td> </tr> <tr> </tr> <tr> <td><b>user</b></td> <td><b>USER</b></td> <td>see euser . (alias euser &quot;, &quot; uname ).</td> </tr> <tr> </tr> <tr> <td><b>userns</b></td> <td><b>USERNS</b></td> <td>Unique inode number describing the namespace the process belongs to. See namespaces (7).</td> </tr> <tr> </tr> <tr> <td><b>uss</b></td> <td><b>USS</b></td> <td>Unique set size, the non-swapped physical memory, which is not shared with an another task.</td> </tr> <tr> </tr> <tr> <td><b>utsns</b></td> <td><b>UTSNS</b></td> <td>Unique inode number describing the namespace the process belongs to. See namespaces (7).</td> </tr> <tr> </tr> <tr> <td><b>uunit</b></td> <td><b>UUNIT</b></td> <td>displays user unit which a process belongs to, if systemd support has been included.</td> </tr> <tr> </tr> <tr> <td><b>vsize</b></td> <td><b>VSZ</b></td> <td>see vsz . (alias vsz ).</td> </tr> <tr> </tr> <tr> <td><b>vsz</b></td> <td><b>VSZ</b></td> <td>virtual memory size of the process in KiB (1024-byte units). Device mappings are currently excluded; this is subject to change. (alias vsize ).</td> </tr> <tr> </tr> <tr> <td><b>wbytes</b></td> <td><b>WBYTES</b></td> <td>Number of bytes which this process caused to be sent to the storage layer.</td> </tr> <tr> </tr> <tr> <td><b>wcbytes</b></td> <td><b>WCBYTES</b></td> <td>Number of cancelled write bytes.</td> </tr> <tr> </tr> <tr> <td><b>wchan</b></td> <td><b>WCHAN</b></td> <td>name of the kernel function in which the process is sleeping.</td> </tr> <tr> </tr> <tr> <td><b>wchars</b></td> <td><b>WCHARS</b></td> <td>Number of bytes which this task has caused, or shall cause to be written to disk.</td> </tr> <tr> </tr> <tr> <td><b>wops</b></td> <td><b>WOPS</b></td> <td>Number of write I/O operations—that is, system calls such as write &quot;(2) and &quot; pwrite (2).</td> </tr> <tr> </tr>
</table> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables could affect <b>ps</b>:</p>
<dl> 
<dt><b>COLUMNS</b></dt> 
<dd>Override default display width.</dd> 
<dt><b>LINES</b></dt> 
<dd>Override default display height.</dd> 
<dt><b>PS_PERSONALITY</b></dt> 
<dd>Set to one of posix, old, linux, bsd, sun, digital... (see section <b>PERSONALITY</b> below).</dd> 
<dt><b>CMD_ENV</b></dt> 
<dd>Set to one of posix, old, linux, bsd, sun, digital... (see section <b>PERSONALITY</b> below).</dd> 
<dt><b>I_WANT_A_BROKEN_PS</b></dt> 
<dd>Force obsolete command line interpretation.</dd> 
<dt><b>LC_TIME</b></dt> 
<dd>Date format.</dd> 
<dt><b>LIBPROC_HIDE_KERNEL</b></dt> 
<dd>Set this to any value to hide kernel threads normally displayed with the <b>-e</b> option. This is equivalent to selecting <b>--ppid 2 -p 2 --deselect</b> instead. Also works in BSD mode.</dd> 
<dt><b>PS_COLORS</b></dt> 
<dd>Not currently supported.</dd> 
<dt><b>PS_FORMAT</b></dt> 
<dd>Default output format override. You may set this to a format string of the type used for the <b>-o</b> option. The <b>DefSysV</b> and <b>DefBSD</b> values are particularly useful.</dd> 
<dt><b>POSIXLY_CORRECT</b></dt> 
<dd>Don't find excuses to ignore bad &quot;features&quot;.</dd> 
<dt><b>POSIX2</b></dt> 
<dd>When set to &quot;on&quot;, acts as <b>POSIXLY_CORRECT</b>.</dd> 
<dt><b>UNIX95</b></dt> 
<dd>Don't find excuses to ignore bad &quot;features&quot;.</dd> 
<dt><b>_XPG</b></dt> 
<dd>Cancel <b>CMD_ENV</b>=<i>irix</i> non-standard behavior.</dd>
</dl>
<p>In general, it is a bad idea to set these variables. The one exception is <b>CMD_ENV</b> or <b>PS_PERSONALITY</b>, which could be set to Linux for normal systems. Without that setting, <b>ps</b> follows the useless and bad parts of the Unix98 standard.</p> <h2>PERSONALITY</h2>
<table> <tr> <td>390</td> <td>like the OS/390 OpenEdition <b>ps</b></td> </tr> <tr> <td>aix</td> <td>like AIX <b>ps</b></td> </tr> <tr> <td>bsd</td> <td>like FreeBSD <b>ps</b> (totally non-standard)</td> </tr> <tr> <td>compaq</td> <td>like Digital Unix <b>ps</b></td> </tr> <tr> <td>debian</td> <td>like the old Debian <b>ps</b></td> </tr> <tr> <td>digital</td> <td>like Tru64 (was Digital Unix, was OSF/1) <b>ps</b></td> </tr> <tr> <td>gnu</td> <td>like the old Debian <b>ps</b></td> </tr> <tr> <td>hp</td> <td>like HP-UX <b>ps</b></td> </tr> <tr> <td>hpux</td> <td>like HP-UX <b>ps</b></td> </tr> <tr> <td>irix</td> <td>like Irix <b>ps</b></td> </tr> <tr> <td>linux</td> <td>***** <b>recommended</b> *****</td> </tr> <tr> <td>old</td> <td>like the original Linux <b>ps</b> (totally non-standard)</td> </tr> <tr> <td>os390</td> <td>like OS/390 Open Edition <b>ps</b></td> </tr> <tr> <td>posix</td> <td>standard</td> </tr> <tr> <td>s390</td> <td>like OS/390 Open Edition <b>ps</b></td> </tr> <tr> <td>sco</td> <td>like SCO <b>ps</b></td> </tr> <tr> <td>sgi</td> <td>like Irix <b>ps</b></td> </tr> <tr> <td>solaris2</td> <td>like Solaris 2+ (SunOS 5) <b>ps</b></td> </tr> <tr> <td>sunos4</td> <td>like SunOS 4 (Solaris 1) <b>ps</b> (totally non-standard)</td> </tr> <tr> <td>svr4</td> <td>standard</td> </tr> <tr> <td>sysv</td> <td>standard</td> </tr> <tr> <td>tru64</td> <td>like Tru64 (was Digital Unix, was OSF/1) <b>ps</b></td> </tr> <tr> <td>unix</td> <td>standard</td> </tr> <tr> <td>unix95</td> <td>standard</td> </tr> <tr> <td>unix98</td> <td>standard</td> </tr>
</table> <h2>BUGS</h2>
<p>The fields <b>bsdstart</b> and <b>start</b> will only show the abbreviated month name in English. The fields <b>lstart</b> and <b>stime</b> will show the abbreviated month name in the configured locale but may exceed the column width due to the different lengths for abbreviated month and day names across languages.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pgrep/">pgrep</a></b>(1), <b><a href="/docs/linux/man/1-pstree/">pstree</a></b>(1), <b><a href="/docs/linux/man/1-top/">top</a></b>(1), <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3), <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7).</p>
 <h2>STANDARDS</h2>
<p>This <b>ps</b> conforms to the following standards.</p>
<dl> 
<dt>•</dt> 
<dd>Version 2 of the Single Unix Specification</dd> 
<dt>•</dt> 
<dd>The Open Group Technical Standard Base Specifications, Issue 6</dd> 
<dt>•</dt> 
<dd>IEEE Std 1003.1, 2004 Edition</dd> 
<dt>•</dt> 
<dd>X/Open System Interfaces Extension [UP XSI]</dd> 
<dt>•</dt> 
<dd>ISO/IEC 9945:2003</dd>
</dl> <h2>AUTHOR</h2>
<p><b>ps</b> was originally written by <a href="mailto:lankeste@fwi.uva.nl">Branko Lankester</a>. <a href="mailto:johnsonm@redhat.com">Michael K. Johnson</a> re-wrote it significantly to use the proc filesystem, changing a few things in the process. <a href="mailto:mjshield@nyx.cs.du.edu">Michael Shields</a> added the pid-list feature. <a href="mailto:cblake@bbn.com">Charles Blake</a> added multi-level sorting, the dirent-style library, the device name-to-number mmaped database, the approximate binary search directly on System.map, and many code and documentation cleanups. David Mossberger-Tang wrote the generic BFD support for psupdate. <a href="mailto:albert@users.sf.net">Albert Cahalan</a> rewrote ps for full Unix98 and BSD support, along with some ugly hacks for obsolete and foreign syntax.</p>
<p>Please send bug reports to <a href="mailto:procps@freelists.org">procps@freelists.org</a>. No subscription is required or suggested.</p>

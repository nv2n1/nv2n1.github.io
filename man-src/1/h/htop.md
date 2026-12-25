---

title: "htop(1)"
name: "htop"
section: "1"
letter: "h"
url: "/docs/linux/man/1-htop/"
description: "htop, pcp-htop – interactive process viewer"
---

<p>htop, pcp-htop – interactive process viewer</p> <h2>SYNOPSIS</h2>
<pre><code>htop [-dCFhpustvH]
  
  pcp-htop [-dCFhpustvH] [--host/-h host]</code></pre><h2>DESCRIPTION</h2>
<p><b>htop</b> is a cross-platform ncurses-based process viewer.</p>
<p>It is similar to <b>top</b>, but allows you to scroll vertically and horizontally, and interact using a pointing device (mouse). You can observe all processes running on the system, along with their command line arguments, as well as view them in a tree format, select multiple processes and act on them all at once.</p>
<p>Tasks related to processes (killing, renicing) can be done without entering their PIDs.</p>
<p><b>pcp-htop</b> is a version of <b>htop</b> built using the Performance Co-Pilot (PCP) Metrics API (see <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3)), allowing to extend <b>htop</b> to display values from arbitrary metrics. See the section below titled <b>CONFIG FILES</b> for further details. <br/>
</p> <h2>COMMAND-LINE OPTIONS</h2>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-d --delay=DELAY</b></dt> 
<dd>Delay between updates, in tenths of a second. If the delay value is less than 1, it is increased to 1, i.e. 1/10 second. If the delay value is greater than 100, it is decreased to 100, i.e. 10 seconds.</dd> 
<dt><b>-C --no-color --no-colour</b></dt> 
<dd>Start <b>htop</b> in monochrome mode</dd> 
<dt><b>-F --filter=FILTER</b></dt> 
<dd>Filter processes by terms matching the commands. The terms are matched case-insensitive and as fixed strings (not regexs). You can separate multiple terms with &quot;|&quot;.</dd> 
<dt><b>--no-function-bar</b></dt> 
<dd>Hide the function bar</dd> 
<dt><b>-h --help</b></dt> 
<dd>Display a help message and exit</dd> 
<dt><b>-p --pid=PID,PID...</b></dt> 
<dd>Show only the given PIDs</dd> 
<dt><b>-s --sort-key COLUMN</b></dt> 
<dd>Sort by this column (use --sort-key help for a column list). This will force a list view unless you specify -t at the same time. Sorting in tree mode applies to the direct children of each process.</dd> 
<dt><b>-u --user[=USERNAME|UID]</b></dt> 
<dd>Show only the processes of a given user, or self if omitted</dd> 
<dt><b>-U --no-unicode</b></dt> 
<dd>Do not use unicode but ASCII characters for graph meters</dd> 
<dt><b>-M --no-mouse</b></dt> 
<dd>Disable support of mouse control</dd> 
<dt><b>--no-meters</b></dt> 
<dd>Hide graph meters</dd> 
<dt><b>--readonly</b></dt> 
<dd>Disable all system and process changing features</dd> 
<dt><b>-V --version</b></dt> 
<dd>Output version information and exit</dd> 
<dt><b>-t --tree[=MODE]</b></dt> 
<dd>Show processes in tree view. This can be used to force a tree view when requesting a sort order with -s. The optional MODE can used to set the stable tree mode (0/classic ; 1/soft/stable ; 2/hard/STABLE). Soft mode will try to stabilize the current PID line visually on the screen. Hard mode will additionally allow to move the whole tree down, creating empty space above the root when necessary.</dd> 
<dt><b>-H --highlight-changes=DELAY</b></dt> 
<dd>Highlight new and old processes</dd> 
<dt><b>--drop-capabilities[=off|basic|strict]</b></dt> 
<dd>Linux only; this option needs to have been enabled at compile-time and requires libcap support at runtime. <br/> Drop unneeded Linux capabilities. In strict mode features like killing, changing process priorities and reading process delay accounting information will not work due to fewer capabilities being held.</dd>
</dl> <h2>INTERACTIVE COMMANDS</h2>
<p>The following commands are supported while in <b>htop</b>:</p>
<dl> 
<dt><b>Tab, Shift-Tab</b></dt> 
<dd>Select the next / the previous screen tab to display. You can enable showing the screen tab names in the Setup screen (F2).</dd> 
<dt><b>Up, Alt-k</b></dt> 
<dd>Select (highlight) the previous process in the process list. Scroll the list if necessary.</dd> 
<dt><b>Down, Alt-j</b></dt> 
<dd>Select (highlight) the next process in the process list. Scroll the list if necessary.</dd> 
<dt><b>Left, Alt-h</b></dt> 
<dd>Scroll the process list left.</dd> 
<dt><b>Right, Alt-l</b></dt> 
<dd>Scroll the process list right.</dd> 
<dt><b>PgUp, PgDn</b></dt> 
<dd>Scroll the process list up or down one window.</dd> 
<dt><b>Home</b></dt> 
<dd>Scroll to the top of the process list and select the first process.</dd> 
<dt><b>End</b></dt> 
<dd>Scroll to the bottom of the process list and select the last process.</dd> 
<dt><b>Ctrl-A, ^</b></dt> 
<dd>Scroll left to the beginning of the process entry (i.e. beginning of line).</dd> 
<dt><b>Ctrl-E, $</b></dt> 
<dd>Scroll right to the end of the process entry (i.e. end of line).</dd> 
<dt><b>Shift-Up, Alt-Up</b></dt> 
<dd>Pan the process list view up. The Shift-Up key combination is often grabbed by the terminal emulator for scrollback handling. You may need to change its keybindings if you want to free the key combination for htop.</dd> 
<dt><b>Shift-Down, Alt-Down</b></dt> 
<dd>Pan the process list view down. The Shift-Down key combination is often grabbed by the terminal emulator for scrollback handling. You may need to change its keybindings if you want to free the key combination for htop.</dd> 
<dt><b>Space</b></dt> 
<dd>Tag or untag a process. Commands that can operate on multiple processes, like &quot;kill&quot;, will then apply over the list of tagged processes, instead of the currently highlighted one.</dd> 
<dt><b>c</b></dt> 
<dd>Tag the current process and its children. Commands that can operate on multiple processes, like &quot;kill&quot;, will then apply over the list of tagged processes, instead of the currently highlighted one.</dd> 
<dt><b>U</b></dt> 
<dd>Untag all processes (remove all tags added with the Space or c keys).</dd> 
<dt><b>s</b></dt> 
<dd>Trace process system calls: if <a href="/docs/linux/man/1-strace/">strace</a>(1) is installed, pressing this key will attach it to the currently selected process, presenting a live update of system calls issued by the process.</dd> 
<dt><b>l</b></dt> 
<dd>Display open files for a process: if lsof(1) is installed, pressing this key will display the list of file descriptors opened by the process.</dd> 
<dt><b>w</b></dt> 
<dd>Display the command line of the selected process in a separate screen, wrapped onto multiple lines as needed.</dd> 
<dt><b>x</b></dt> 
<dd>Display the active file locks of the selected process in a separate screen.</dd> 
<dt><b>F1, h, ?</b></dt> 
<dd>Go to the help screen</dd> 
<dt><b>F2, S</b></dt> 
<dd>Go to the setup screen, where you can configure the meters displayed at the top of the screen, set various display options, choose among color schemes, and select which columns are displayed, in which order.</dd> 
<dt><b>F3, /</b></dt> 
<dd>Incrementally search the command lines of all the displayed processes. The currently selected (highlighted) command will update as you type. While in search mode, pressing F3 will cycle through matching occurrences. Pressing Shift-F3 will cycle backwards. <p>Alternatively the search can be started by simply typing the command you are looking for, although for the first character normal key bindings take precedence.</p> </dd> 
<dt><b>F4, </b></dt> 
<dd>Incremental process filtering: type in part of a process command line and only processes whose names match will be shown. To cancel filtering, enter the Filter option again and press Esc. The matching is done case-insensitive. Terms are fixed strings (no regex). You can separate multiple terms with &quot;|&quot;.</dd> 
<dt><b>F5, t</b></dt> 
<dd>Tree view: organize processes by parenthood, and layout the relations between them as a tree. Toggling the key will switch between tree and your previously selected sort view. Selecting a sort view will exit tree view.</dd> 
<dt><b>F6, &lt;, &gt;</b></dt> 
<dd>Selects a field for sorting, also accessible through &lt; and &gt;. The current sort field is indicated by a highlight in the header.</dd> 
<dt><b>F7, ]</b></dt> 
<dd>Increase the selected process's priority (subtract from 'nice' value). This can only be done by the superuser.</dd> 
<dt><b>F8, [</b></dt> 
<dd>Decrease the selected process's priority (add to 'nice' value)</dd> 
<dt><b>Shift-F7, }</b></dt> 
<dd>Increase the selected process's autogroup priority (subtract from autogroup 'nice' value). This can only be done by the superuser.</dd> 
<dt><b>Shift-F8, {</b></dt> 
<dd>Decrease the selected process's autogroup priority (add to autogroup 'nice' value)</dd> 
<dt><b>F9, k</b></dt> 
<dd>&quot;Kill&quot; process: sends a signal which is selected in a menu, to one or a group of processes. If processes were tagged, sends the signal to all tagged processes. If none is tagged, sends to the currently selected process.</dd> 
<dt><b>F10, q</b></dt> 
<dd>Quit</dd> 
<dt><b>I</b></dt> 
<dd>Invert the sort order: if sort order is increasing, switch to decreasing, and vice-versa.</dd> 
<dt><b>+, -, *</b></dt> 
<dd>When in tree view mode, expand or collapse subtree. When a subtree is collapsed a &quot;+&quot; sign shows to the left of the process name. Pressing &quot;*&quot; will expand or collapse all children of PIDs without parents, so typically PID 1 (init) and PID 2 (kthreadd on Linux, if kernel threads are shown).</dd> 
<dt><b>a (on multiprocessor machines)</b></dt> 
<dd>Set CPU affinity: mark which CPUs a process is allowed to use.</dd> 
<dt><b>u</b></dt> 
<dd>Show only processes owned by a specified user.</dd> 
<dt><b>N</b></dt> 
<dd>Sort by PID.</dd> 
<dt><b>M</b></dt> 
<dd>Sort by memory usage (top compatibility key).</dd> 
<dt><b>P</b></dt> 
<dd>Sort by processor usage (top compatibility key).</dd> 
<dt><b>T</b></dt> 
<dd>Sort by time (top compatibility key).</dd> 
<dt><b>F</b></dt> 
<dd>&quot;Follow&quot; process: if the sort order causes the currently selected process to move in the list, make the selection bar follow it. This is useful for monitoring a process: this way, you can keep a process always visible on screen. The behavior of the movement keys depends on the sticky follow setting. You can press Shift or Alt plus the Up and Down cursor keys to pan the view when following a process. When the sticky follow setting is enabled (the default), follow mode remains active until Shift+F is pressed again. If sticky follow is disabled, pressing movement keys like Up, Down, PgUp, and PgDn will end follow mode immediately, while Shift+Up and Shift+Down still pan without disabling follow.</dd> 
<dt><b>K</b></dt> 
<dd>Hide kernel threads: prevent the threads belonging the kernel to be displayed in the process list. (This is a toggle key.)</dd> 
<dt><b>H</b></dt> 
<dd>Hide user threads: on systems that represent them differently than ordinary processes (such as recent NPTL-based systems), this can hide threads from userspace processes in the process list. (This is a toggle key.)</dd> 
<dt><b>O</b></dt> 
<dd>Hide containerized processes: prevent processes running in a container from being displayed in the process list. (This is a toggle key.)</dd> 
<dt><b>p</b></dt> 
<dd>Show full paths to running programs, where applicable. (This is a toggle key.)</dd> 
<dt><b>Z</b></dt> 
<dd>Pause/resume process updates.</dd> 
<dt><b>m</b></dt> 
<dd>Merge exe, comm and cmdline, where applicable. (This is a toggle key.)</dd> 
<dt><b>b</b></dt> 
<dd>Show the backtrace of a process. (This feature requires enabling at compile time.)</dd> 
<dt><b>Ctrl-L</b></dt> 
<dd>Refresh: redraw screen and recalculate values.</dd> 
<dt><b>Numbers</b></dt> 
<dd>PID search: type in process ID and the selection highlight will be moved to it.</dd>
</dl> <h2>COLUMNS</h2>
<p>The following columns can display data about each process. A value of '-' in all the rows indicates that a column is unsupported on your system, or currently unimplemented in <b>htop</b>. The names below are the ones used in the &quot;Available Columns&quot; section of the setup screen. If a different name is shown in <b>htop</b>'s main screen, it is shown below in parenthesis.</p>
<dl> 
<dt><b>Command</b></dt> 
<dd>The full command line of the process (i.e. program name and arguments). <p>If the option 'Merge exe, comm and cmdline in Command' (toggled by the 'm' key) is active, the executable path (/proc/[pid]/exe) and the command name (/proc/[pid]/comm) are also shown merged with the command line, if available.</p> <p>The program basename is highlighted if set in the configuration. Additional highlighting can be configured for stale executables (cf. EXE column below).</p> <p>The Command column should be the last column in each screen as can get very long and profits from being able to extend its length dynamically.</p> <p>Additional color highlighting:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Magenta: regular process command names</dd> 
<dt>•</dt> 
<dd>Bold blue: userland thread names</dd> 
<dt>•</dt> 
<dd>Bold gray: kernel threads or processes with no command name</dd>
</dl> <dl> 
<dt><b>COMM</b></dt> 
<dd>The command name of the process obtained from /proc/[pid]/comm, if readable. <p>Requires Linux kernel 2.6.33 or newer.</p> </dd> 
<dt><b>EXE</b></dt> 
<dd>The abbreviated basename of the executable of the process, obtained from /proc/[pid]/exe, if readable. htop is able to read this file on linux for ALL the processes only if it has the capability CAP_SYS_PTRACE or root privileges. <p>The basename is marked in red if the executable used to run the process has been replaced or deleted on disk since the process started. The information is obtained by processing the contents of /proc/[pid]/exe.</p> <p>Furthermore the basename is marked in yellow if any library is reported as having been replaced or deleted on disk since it was last loaded. The information is obtained by processing the contents of /proc/[pid]/maps.</p> <p>When deciding the color the replacement of the main executable always takes precedence over replacement of any other library. If only the memory map indicates a replacement of the main executable, this will show as if any other library had been replaced or deleted.</p> <p>This additional color markup can be configured in the &quot;Display Options&quot; section of the setup screen.</p> <p>Displaying EXE requires CAP_SYS_PTRACE and PTRACE_MODE_READ_FSCRED.</p> </dd> 
<dt><b>PID</b></dt> 
<dd>The process ID.</dd> 
<dt><b>STATE (S)</b></dt> 
<dd>The state of the process: <br/> <b>S</b> for sleeping <br/> <b>I</b> for idle (longer inactivity than sleeping on platforms that distinguish) <br/> <b>R</b> for running <br/> <b>D</b> for disk sleep (uninterruptible) <br/> <b>Z</b> for zombie (waiting for parent to read its exit status) <br/> <b>T</b> for traced or suspended (e.g by SIGTSTP) <br/> <b>W</b> for paging</dd> 
<dt><b>PPID</b></dt> 
<dd>The parent process ID.</dd> 
<dt><b>PGRP</b></dt> 
<dd>The process's group ID.</dd> 
<dt><b>SESSION (SID)</b></dt> 
<dd>The process's session ID.</dd> 
<dt><b>TTY</b></dt> 
<dd>The controlling terminal of the process.</dd> 
<dt><b>TPGID</b></dt> 
<dd>The process ID of the foreground process group of the controlling terminal.</dd> 
<dt><b>MINFLT</b></dt> 
<dd>The number of page faults happening in the main memory.</dd> 
<dt><b>CMINFLT</b></dt> 
<dd>The number of minor faults for the process's waited-for children (see MINFLT above).</dd> 
<dt><b>MAJFLT</b></dt> 
<dd>The number of page faults happening out of the main memory.</dd> 
<dt><b>CMAJFLT</b></dt> 
<dd>The number of major faults for the process's waited-for children (see MAJFLT above).</dd> 
<dt><b>UTIME (UTIME+)</b></dt> 
<dd>The user CPU time, which is the amount of time the process has spent executing on the CPU in user mode (i.e. everything but system calls), measured in clock ticks.</dd> 
<dt><b>STIME (STIME+)</b></dt> 
<dd>The system CPU time, which is the amount of time the kernel has spent executing system calls on behalf of the process, measured in clock ticks.</dd> 
<dt><b>CUTIME (CUTIME+)</b></dt> 
<dd>The children's user CPU time, which is the amount of time the process's waited-for children have spent executing in user mode (see UTIME above).</dd> 
<dt><b>CSTIME (CSTIME+)</b></dt> 
<dd>The children's system CPU time, which is the amount of time the kernel has spent executing system calls on behalf of all the process's waited-for children (see STIME above).</dd> 
<dt><b>PRIORITY (PRI)</b></dt> 
<dd>The kernel's internal priority for the process, usually just its nice value plus twenty. Different for real-time processes.</dd> 
<dt><b>NICE (NI)</b></dt> 
<dd>The nice value of a process, from 19 (low priority) to -20 (high priority). A high value means the process is being nice, letting others have a higher relative priority. The usual OS permission restrictions for adjusting priority apply.</dd> 
<dt><b>STARTTIME (START)</b></dt> 
<dd>The time the process was started.</dd> 
<dt><b>PROCESSOR (CPU)</b></dt> 
<dd>The ID of the CPU the process last executed on.</dd> 
<dt><b>M_VIRT (VIRT)</b></dt> 
<dd>The size of the virtual memory of the process.</dd> 
<dt><b>M_RESIDENT (RES)</b></dt> 
<dd>The resident set size (text + data + stack) of the process (i.e. the size of the process's used physical memory).</dd> 
<dt><b>M_SHARE (SHR)</b></dt> 
<dd>The size of the process's shared pages.</dd> 
<dt><b>M_PRIV (PRIV)</b></dt> 
<dd>The private memory size of the process (i.e. the resident set size minus the shared memory size).</dd> 
<dt><b>M_TRS (CODE)</b></dt> 
<dd>The text resident set size of the process (i.e. the size of the process's executable instructions).</dd> 
<dt><b>M_DRS (DATA)</b></dt> 
<dd>The data resident set size (data + stack) of the process (i.e. the size of anything except the process's executable instructions).</dd> 
<dt><b>M_LRS (LIB)</b></dt> 
<dd>The library size of the process.</dd> 
<dt><b>M_SWAP (SWAP)</b></dt> 
<dd>The size of the process's swapped pages.</dd> 
<dt><b>M_PSS (PSS)</b></dt> 
<dd>The proportional set size, same as M_RESIDENT but each page is divided by the number of processes sharing it.</dd> 
<dt><b>M_M_PSSWP (PSSWP)</b></dt> 
<dd>The proportional swap share of this mapping, unlike M_SWAP this does not take into account swapped out page of underlying shmem objects.</dd> 
<dt><b>M_EPSS (EPSS)</b></dt> 
<dd>The effective proportional set size of the process - the proportional set size plus the proportional swap share. Like M_PSSWP, the swap part does not take into account swapped out pages of underlying shmem objects.</dd> 
<dt><b>ST_UID (UID)</b></dt> 
<dd>The user ID of the process owner.</dd> 
<dt><b>PERCENT_CPU (CPU%)</b></dt> 
<dd>The percentage of the CPU time that the process is currently using. This is the default way to represent CPU usage in Linux. Each process can consume up to 100% which means the full capacity of the core it is running on. This is sometimes called &quot;Irix mode&quot; e.g. in <b><a href="/docs/linux/man/1-top/">top</a></b>(1).</dd> 
<dt><b>PERCENT_NORM_CPU (NCPU%)</b></dt> 
<dd>The percentage of the CPU time that the process is currently using normalized by CPU count. This is sometimes called &quot;Solaris mode&quot; e.g. in <b><a href="/docs/linux/man/1-top/">top</a></b>(1).</dd> 
<dt><b>PERCENT_MEM (MEM%)</b></dt> 
<dd>The percentage of memory the process is currently using (based on the process's resident memory size, see M_RESIDENT above).</dd> 
<dt><b>USER</b></dt> 
<dd>The username of the process owner, or the user ID if the name can't be determined. <p>On Linux the username is highlighted if the process has elevated privileges, i.e. if it has been started from binaries with file capabilities set or retained Linux capabilities, via the ambient set, after switching from the root user.</p> <p>Additional color highlighting:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Magenta: elevated privilege processes</dd> 
<dt>•</dt> 
<dd>Bold gray: processes owned by other users</dd> 
<dt>•</dt> 
<dd>White (default): processes owned by the current user</dd>
</dl> <dl> 
<dt><b>TIME (TIME+)</b></dt> 
<dd>The time, measured in clock ticks that the process has spent in user and system time (see UTIME, STIME above).</dd> 
<dt><b>NLWP</b></dt> 
<dd>The number of Light-Weight Processes (=threads) in the process.</dd> 
<dt><b>TGID</b></dt> 
<dd>The thread group ID.</dd> 
<dt><b>RCHAR (RD_CHAR)</b></dt> 
<dd>The number of bytes the process has read.</dd> 
<dt><b>WCHAR (WR_CHAR)</b></dt> 
<dd>The number of bytes the process has written.</dd> 
<dt><b>SYSCR (RD_SYSC)</b></dt> 
<dd>The number of <a href="/docs/linux/man/2-read/">read</a>(2) syscalls for the process.</dd> 
<dt><b>SYSCW (WR_SYSC)</b></dt> 
<dd>The number of <a href="/docs/linux/man/2-write/">write</a>(2) syscalls for the process.</dd> 
<dt><b>RBYTES (IO_RBYTES)</b></dt> 
<dd>Bytes of <a href="/docs/linux/man/2-read/">read</a>(2) I/O for the process.</dd> 
<dt><b>WBYTES (IO_WBYTES)</b></dt> 
<dd>Bytes of <a href="/docs/linux/man/2-write/">write</a>(2) I/O for the process.</dd> 
<dt><b>CNCLWB (IO_CANCEL)</b></dt> 
<dd>Bytes of cancelled <a href="/docs/linux/man/2-write/">write</a>(2) I/O.</dd> 
<dt><b>IO_READ_RATE (DISK READ)</b></dt> 
<dd>The I/O rate of <a href="/docs/linux/man/2-read/">read</a>(2) in bytes per second, for the process.</dd> 
<dt><b>IO_WRITE_RATE (DISK WRITE)</b></dt> 
<dd>The I/O rate of <a href="/docs/linux/man/2-write/">write</a>(2) in bytes per second, for the process.</dd> 
<dt><b>IO_RATE (DISK R/W)</b></dt> 
<dd>The I/O rate, IO_READ_RATE + IO_WRITE_RATE (see above).</dd> 
<dt><b>CGROUP</b></dt> 
<dd>Which cgroup the process is in. For a shortened view see the CCGROUP column below.</dd> 
<dt><b>CCGROUP</b></dt> 
<dd>Shortened view of the cgroup name that the process is in. This performs some pattern-based replacements to shorten the displayed string and thus condense the information. <br/> <b>/*.slice</b> is shortened to <b>/[*]</b> (exceptions below) <br/> <b>/system.slice</b> is shortened to <b>/[S]</b> <br/> <b>/user.slice</b> is shortened to <b>/[U]</b> <br/> <b>/user-*.slice</b> is shortened to <b>/[U:*]</b> (directly preceding <b>/[U]</b> before dropped) <br/> <b>/machine.slice</b> is shortened to <b>/[M]</b> <br/> <b>/machine-*.scope</b> is shortened to <b>/[SNC:*]</b> (SNC: systemd nspawn container), uppercase for the monitor <br/> <b>/lxc.monitor.*</b> is shortened to <b>/[LXC:*]</b> <br/> <b>/lxc.payload.*</b> is shortened to <b>/[lxc:*]</b> <br/> <b>/*.scope</b> is shortened to <b>/!*</b> <br/> <b>/*.service</b> is shortened to <b>/*</b> (suffix removed) <p>Encountered escape sequences (e.g. from systemd) inside the cgroup name are not decoded.</p> </dd> 
<dt><b>OOM</b></dt> 
<dd>OOM killer score.</dd> 
<dt><b>CTXT</b></dt> 
<dd>Incremental sum of voluntary and nonvoluntary context switches.</dd> 
<dt><b>IO_PRIORITY (IO)</b></dt> 
<dd>The I/O scheduling class followed by the priority if the class supports it: <br/> <b>R</b> for Realtime <br/> <b>B</b> for Best-effort <br/> <b>id</b> for Idle</dd> 
<dt><b>PERCENT_CPU_DELAY (CPUD%)</b></dt> 
<dd>The percentage of time spent waiting for a CPU (while runnable). Requires CAP_NET_ADMIN.</dd> 
<dt><b>PERCENT_IO_DELAY (IOD%)</b></dt> 
<dd>The percentage of time spent waiting for the completion of synchronous block I/O. Requires CAP_NET_ADMIN.</dd> 
<dt><b>PERCENT_SWAP_DELAY (SWAPD%)</b></dt> 
<dd>The percentage of time spent swapping in pages. Requires CAP_NET_ADMIN.</dd> 
<dt><b>AGRP</b></dt> 
<dd>The autogroup identifier for the process. Requires Linux CFS to be enabled.</dd> 
<dt><b>ANI</b></dt> 
<dd>The autogroup nice value for the process autogroup. Requires Linux CFS to be enabled.</dd> 
<dt><b>All other flags</b></dt> 
<dd>Currently unsupported (always displays '-').</dd>
</dl> <h2>METERS</h2>
<p>Header meters (configured in Setup, F2) show live host statistics. The <b>CPU</b> meter is a bar (or text, depending on display mode) that stacks several kinds of CPU time. Left-to-right segments match the on-screen legend (<b>F1</b>/<b>h</b> help also shows this in color).</p>
<p>Default <b>CPU</b> bar segments ( use text attributes instead of hues:</p>
<dl> 
<dt><b>low (nice)</b></dt> 
<dd>Blue; monochrome: normal intensity. Time running at nice &gt; 0.</dd> 
<dt><b>normal (user)</b></dt> 
<dd>Green; monochrome: bold. Ordinary user-mode time.</dd> 
<dt><b>kernel (system)</b></dt> 
<dd>Red; monochrome: bold. Kernel / system time.</dd> 
<dt><b>irq</b></dt> 
<dd>Yellow; monochrome: bold. Hardware interrupt time (detailed CPU time).</dd> 
<dt><b>soft-irq</b></dt> 
<dd>Magenta; monochrome: bold. Software interrupt time (detailed CPU time).</dd> 
<dt><b>steal</b></dt> 
<dd>Cyan; monochrome: dim. Time stolen by the hypervisor (detailed CPU time).</dd> 
<dt><b>guest / virt</b></dt> 
<dd>Cyan; monochrome: dim. Guest VM time when detailed CPU time is on. Labeled <b>virt</b> when it is off (Linux and PCP: steal plus guest combined).</dd> 
<dt><b>io-wait</b></dt> 
<dd>Gray; monochrome: normal. Waiting on block I/O (detailed CPU time).</dd>
</dl>
<p>With <b>Detailed CPU time</b> enabled in Setup, the bar expands to show irq, soft-irq, steal, guest and io-wait separately. Otherwise Linux and PCP fold steal and guest into <b>virt</b> and some of the finer classes are folded into the main segments.</p>
<p>Exact hues depend on the selected color scheme; monochrome maps the same segments to bold / normal / dim as noted above. The interactive help always shows the live legend for your current scheme.</p> <h2>EXTERNAL LIBRARIES</h2>
<p>While <b>htop</b> depends on most of the libraries it uses at build time there are three noteworthy exceptions to this rule. These exceptions both relate to data displayed in meters displayed in the header of <b>htop</b> and were intentionally created as optional runtime dependencies instead. These exceptions are described below:</p>
<dl> 
<dt><b>libsystemd</b></dt> 
<dd>The bindings for libsystemd are used in the SystemD meter to determine the number of active services and the overall system state. Looking for the functions to determine these information at runtime allows for builds to support these meters without forcing the package manager to install these libraries on systems that otherwise don't use systemd. <p>Summary: no build time dependency, optional runtime dependency on <b>libsystemd</b> via dynamic loading, with <b><a href="/docs/linux/man/1-systemctl/">systemctl</a>(1)</b> fallback.</p> </dd> 
<dt><b>libsensors</b></dt> 
<dd>The bindings for libsensors are used for the CPU temperature readings in the CPU usage meters if displaying the temperature is enabled through the setup screen. In order for <b>htop</b> to show these temperatures correctly though, a proper configuration of libsensors through its usual configuration files is assumed and that all CPU cores correspond to temperature sensors from the <b>coretemp</b> driver with core 0 corresponding to a sensor labelled &quot;Core 0&quot;. The package temperature may be given as &quot;Package id 0&quot;. If missing it is inferred as the maximum value from the available per-core readings. <p>Summary: build time dependency on <b><a href="/docs/linux/man/3-libsensors/">libsensors</a>(3)</b> C header files, optional runtime dependency on <b><a href="/docs/linux/man/3-libsensors/">libsensors</a>(3)</b> via dynamic loading.</p> </dd> 
<dt><b>libnl-3 / libnl-genl-3</b></dt> 
<dd>The bindings for libnl-3 and libnl-genl-3 (Netlink socket libraries) are used to collect delay accounting data when the delay accounting columns (e.g. PERCENT_CPU_DELAY, PERCENT_IO_DELAY, PERCENT_SWAP_DELAY) are enabled. Support for these columns must be compiled in with the <b>--enable-delayacct</b> configure flag. <p>Summary: build time dependency on <b>libnl-3</b> and <b>libnl-genl-3</b> C header files (when built with <b>--enable-delayacct</b>), optional runtime dependency on <b>libnl-3-200</b> and <b>libnl-genl-3-200</b> via dynamic loading.</p> </dd>
</dl> <h2>CONFIG FILES</h2>
<p>By default <b>htop</b> reads its configuration from the XDG-compliant path <i>~/.config/htop/htoprc</i>. The configuration file is overwritten upon clean exit by <b>htop</b>'s in-program Setup configuration, so it should not be hand-edited. If no user configuration exists <b>htop</b> tries to read the system-wide configuration from <i>/etc/htoprc</i> and as a last resort, falls back to its hard coded defaults.</p>
<p>You may override the location of the configuration file using the $HTOPRC environment variable (so you can have multiple configurations for different machines that share the same home directory, for example).</p>
<p>The <b>pcp-htop</b> utility makes use of <i>htoprc</i> in a similar way. However, <b>pcp-htop</b> reads its configuration from a path more conventionally used by Performance Co-Pilot tools, <i>~/.pcp/htop/htoprc</i>, in order to provide separate configuration when both <b>htop</b> and <b>pcp-htop</b> are installed and in use. <b>pcp-htop</b> supports additional configuration files below the same directory allowing new meters, columns and screen tabs to be added via the Setup screen (F2). This displays additional Available Meters, Available Column and Screen Tabs for each meter, column or screen configuration file.</p>
<p>These <b>pcp-htop</b> configuration files are read once at startup. The format of these files is described in detail in the <b>pcp-htop</b>(5) manual page.</p>
<p>This functionality makes available many thousands of Performance Co-Pilot metrics for display by <b>pcp-htop</b>, as well as the ability to display custom metrics added at individual sites. Applications and services instrumented using the OpenMetrics format <b>https://openmetrics.io</b> can also be displayed by <b>pcp-htop</b> if the <b>pmdaopenmetrics</b>(1) component is configured.</p>
<p>The configuration for both <b>htop</b> and <b>pcp-htop</b> is only saved when a clean exit is performed. Sending any signal will cause <i>all configuration changes to be lost.</i></p> <h2>MEMORY SIZES</h2>
<p>Memory sizes in <b>htop</b> are displayed in a human-readable form. Sizes are printed in powers of 1024 using binary IEC units. If no suffix is shown the units are implicitly K as in KiB (kibibyte, 1 KiB = 1024 bytes).</p>
<p>The decision to use this convention was made in order to conserve screen space and make memory size representations consistent throughout <b>htop</b> as allocations are granular to full memory pages (4 KiB for most platforms).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5), <b><a href="/docs/linux/man/1-top/">top</a></b>(1), <b><a href="/docs/linux/man/1-free/">free</a></b>(1), <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1), <b><a href="/docs/linux/man/1-uptime/">uptime</a></b>(1) and <b>limits.conf</b>(5).</p> <h2>SEE ALSO FOR PCP</h2>
<p><b>pmdaopenmetrics</b>(1), <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), and <b>pcp-htop</b>(5).</p> <h2>AUTHORS</h2>
<p><b>htop</b> was originally developed by Hisham Muhammad. Nowadays it is maintained by the community at &lt;htop@groups.io&gt;.</p>
<p><b>pcp-htop</b> is maintained as a collaboration between the &lt;htop@groups.io&gt; and &lt;pcp@groups.io&gt; communities, and forms part of the Performance Co-Pilot suite of tools.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2004-2019 Hisham Muhammad. <br/> Copyright © 2020-2026 htop dev team.</p>
<p>License GPLv2+: GNU General Public License version 2 or, at your option, any later version.</p>
<p>This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>

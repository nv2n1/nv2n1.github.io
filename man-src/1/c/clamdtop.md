---

title: "clamdtop(1)"
name: "clamdtop"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clamdtop/"
description: "clamdtop – monitor the Clam AntiVirus Daemon"
---

<p>clamdtop – monitor the Clam AntiVirus Daemon</p> <h2>SYNOPSIS</h2>
<pre><code>clamdtop [options] [clamdspec ...]</code></pre><h2>DESCRIPTION</h2>
<p>clamdtop is a tool to monitor one or multiple clamd(s). It has a (color) ncurses interface, that shows the jobs in clamd's queue, memory usage, and information about the loaded signature database. You can specify on the command-line to which clamd(s) it should connect to. By default it will attempt to connect to the local clamd as defined in clamd.conf.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display help information and exit.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print version number and exit.</dd> 
<dt><b>--config-file=FILE</b></dt> 
<dd>Read clamd settings from FILE, to determine how to connect to it.</dd> 
<dt><b>clamdspec</b></dt> 
<dd>Specifies the clamd to connect to: either a path to the local (unix domain) socket of clamd, or an IP address and an port number (that defaults to 3310) to connect to a local or remote clamd using TCP/IP.  </dd>
</dl> <h2>OVERVIEW</h2> <h3>KEYS:</h3>
<dl> 
<dt><b>H</b></dt> 
<dd> <p>Displays a short helpscreen, describing the meaning of various elements on the display.</p> </dd> 
<dt><b>Q</b></dt> 
<dd> <p>Quits clamdtop</p> </dd> 
<dt><b>R</b></dt> 
<dd> <p>Resets the maximum values.</p> </dd> 
<dt><b>up arrow, down arrow</b></dt> 
<dd> <p>If you are monitoring multiple clamds then clamdtop will show an overview screen by default. You can use the <b>up arrow</b> and <b> down arrow</b> keys to cycle through each clamd individually, and the overview screen. A blue bar will highlight the clamd that is currently shown in detail. On the overview screen none of the clamds is selected (hence no blue bar), and you can see the items from the queue of all clamds.</p>  </dd>
</dl> <h3>The top bar</h3>
<p>Shows the version of clamdtop and the current time. Clamdtop updates the display once every 2 seconds.</p>
 <h3>The list of clamds</h3>
<p>Shows the clamds that clamdtop is connected to, and statistics about them.</p>

<dl> 
<dt><b>NO</b></dt> 
<dd>Unique clamd number</dd> 
<dt><b>CONNTIME</b></dt> 
<dd>How long clamdtop has been connected (reset upon a reconnect)</dd> 
<dt><b>LIV</b></dt> 
<dd>Total number of live threads</dd> 
<dt><b>IDL</b></dt> 
<dd>Total number of idle threads</dd> 
<dt><b>QUEUE</b></dt> 
<dd>Number of items in queue</dd> 
<dt><b>MAXQ</b></dt> 
<dd>Maximum number of items observed in the queue</dd> 
<dt><b>MEM</b></dt> 
<dd>Total memory usage (if available)</dd> 
<dt><b>HOST</b></dt> 
<dd>Which clamd, local means unix socket</dd> 
<dt><b>ENGINE</b></dt> 
<dd>Engine version</dd> 
<dt><b>DBVER</b></dt> 
<dd>Database version</dd> 
<dt><b>DBTIME</b></dt> 
<dd>Database publish time</dd>
</dl> <h3>Clamd detailed view</h3>
<dl> 
<dt>Primary threads <b>live</b></dt> 
<dd>The number of threads that are executing commands or scanning.</dd> 
<dt>Primary threads <b>idle</b></dt> 
<dd>The number of threads that are idle, waiting for commands. They will exit after IdleTimeout (30 seconds).</dd> 
<dt>Primary threads <b>max</b></dt> 
<dd>The maximum number of threads configured.</dd> 
<dt>Queue items</dt> 
<dd>The number of items (scanjobs) in clamd's queue that are waiting for a free thread to be processed.</dd> 
<dt>Queue max</dt> 
<dd>The maximum number of items observed in clamd's queue.</dd>
</dl> <h3>The memory usage view</h3>
<p>If available, it will show details on clamd's memory usage:</p>
<dl> 
<dt><b>Mem heap</b></dt> 
<dd>The amount of memory used by libc from the heap in MegaBytes.</dd> 
<dt><b>Mem mmap</b></dt> 
<dd>The amount of memory used by libc from mmap-allocated memory in MegaBytes.</dd> 
<dt><b>Mem unused</b></dt> 
<dd>The amount of memory that can be reclaimed by libc.</dd> 
<dt><b>Libc used</b></dt> 
<dd>The amount of useful memory allocated by libc.</dd> 
<dt><b>Libc free</b></dt> 
<dd>The amount of memory allocated by libc, that can't be freed due to fragmentation.</dd> 
<dt><b>Libc total</b></dt> 
<dd>The amount of memory allocated by libc from the system in total.</dd> 
<dt><b>Pool count</b></dt> 
<dd>The number of mmap regions allocated by clamd' memory pool allocator (for the signature database).</dd> 
<dt><b>Pool used</b></dt> 
<dd>The amount of memory used by clamd's memory pool allocator (for the signature database).</dd> 
<dt><b>Total</b></dt> 
<dd>The total amount of memory allocated by clamd's memory pool allocator.</dd>
</dl> <h3>The clamd job queue</h3>
<dl> 
<dt><b>COMMAND</b></dt> 
<dd>Kind of command being executed, STATS is clamdtop, SCAN/CONTSCAN/FILDES/MULTISCAN is scan of a file/directory, MULTISCANFILE is scan of one item by a MULTISCAN job.</dd> 
<dt><b>QUEUEDSINCE</b></dt> 
<dd>The time since the command got queued, until now.</dd> 
<dt><b>FILE</b></dt> 
<dd>The name of the file being processed (if applicable).</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>(1) To connect to the clamd configured in the default clamd.conf:</dt> 
<dd> <p><b>clamdtop</b></p> </dd> 
<dt>(2) To connect to the clamd configured in another clamd.conf:</dt> 
<dd> <p><b>clamdtop --config-file=/path/to/clamd.conf</b></p>  </dd> 
<dt>(3) To connect to a clamd running on another machine (192.168.0.3) on the LAN:</dt> 
<dd> <p><b>clamdtop 192.168.0.3</b></p>  </dd> 
<dt>(4) To connect to a clamd running on another machine (192.168.0.3) on a non-default port (3410):</dt> 
<dd> <p><b>clamdtop 192.168.0.3:3410</b></p> </dd> 
<dt>(5) To monitor the local clamd and 2 other remote clamds over TCP/IP:</dt> 
<dd> <p><b>clamdtop localhost 192.168.0.3 192.168.0.4</b></p> </dd>
</dl> <h2>NOTES</h2>
<p>clamdtop uses colors if the terminal is capable of colors. If you know your terminal is capable of colors, yet you aren't seeing any, then check that your <b>TERM</b> environment variable is set correctly. For example try setting it to TERM=xterm-color if you are in an xterm-like environment. IPv6 support has been added. If specifying an IPv6 address, please use the normal IPv6 addressing rules. If specifying both an IPv6 address and a port combination, encapsulate the IPv6 address in square brackets (e.g. [::1]:3410).</p> <h2>RETURN CODES</h2>
<p>0 : Normal termination</p>
<dl> 
<dt>&gt;0: Error occurred.</dt> 

</dl> <h2>CREDITS</h2>
<p>Please check the full documentation for credits.</p> <h2>AUTHOR</h2>
<p>Török Edvin &lt;edwin@clamav.net&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-clamd/">clamd</a>(8), <a href="/docs/linux/man/5-clamd-conf/">clamd.conf</a>(5)</p>

---

title: "ddrescue(1)"
name: "ddrescue"
section: "1"
letter: "d"
url: "/docs/linux/man/1-ddrescue/"
description: "ddrescue – data recovery tool"
---

<p> ddrescue &#8211; data recovery tool</p>
<h2>SYNOPSIS</h2>
<p> <code>ddrescue</code> [<i>options</i>] <i>infile outfile </i>[<i>mapfile</i>]</p>
<h2>DESCRIPTION</h2>
<p> GNU ddrescue &#8211; Data recovery tool. Copies data from one file or block device to another, trying to rescue the good parts first in case of read errors. </p>
<p> Always use a mapfile unless you know you won&#8217;t need it. Without a mapfile, ddrescue can&#8217;t resume a rescue, only reinitiate it. NOTE: In versions of ddrescue prior to 1.20 the mapfile was called &#8216;logfile&#8217;. The format is the same; only the name has changed. </p>
<p> If you reboot, check the device names before restarting ddrescue. Don&#8217;t use options &#8216;-F&#8217; or &#8216;-G&#8217; without reading the manual first.</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-h</code>, <code>--help</code></dt>
<dd> display this help and exit</dd>
<dt><code>-V</code>, <code>--version</code></dt>
<dd> output version information and exit</dd>
<dt><code>-a</code>, <code>--min-read-rate=</code>&lt;bytes&gt;</dt>
<dd> minimum read rate of good areas in bytes/s</dd>
<dt><code>-A</code>, <code>--try-again</code></dt>
<dd> mark non-trimmed, non-scraped as non-tried</dd>
<dt><code>-b</code>, <code>--sector-size=</code>&lt;bytes&gt;</dt>
<dd> sector size of input device [default 512]</dd>
<dt><code>-B</code>, <code>--binary-prefixes</code></dt>
<dd> show binary multipliers in numbers [SI]</dd>
<dt><code>-c</code>, <code>--cluster-size=</code>&lt;sectors&gt;</dt>
<dd> sectors to copy at a time [128]</dd>
<dt><code>-C</code>, <code>--complete-only</code></dt>
<dd> don&#8217;t read new data beyond mapfile limits</dd>
<dt><code>-d</code>, <code>--idirect</code></dt>
<dd> use direct disc access for input file</dd>
<dt><code>-D</code>, <code>--odirect</code></dt>
<dd> use direct disc access for output file</dd>
<dt><code>-e</code>, <code>--max-bad-areas</code>=<i>[</i>+]&lt;n&gt;</dt>
<dd> maximum number of [new] bad areas allowed</dd>
<dt><code>-E</code>, <code>--max-error-rate=</code>&lt;bytes&gt;</dt>
<dd> maximum allowed rate of read errors per second</dd>
<dt><code>-f</code>, <code>--force</code></dt>
<dd> overwrite output device or partition</dd>
<dt><code>-F</code>, <code>--fill-mode=</code>&lt;types&gt;</dt>
<dd> fill blocks of given types with data (?*/-+l)</dd>
<dt><code>-G</code>, <code>--generate-mode</code></dt>
<dd> generate approximate mapfile from partial copy</dd>
<dt><code>-H</code>, <code>--test-mode=</code>&lt;file&gt;</dt>
<dd> set map of good/bad blocks from given mapfile</dd>
<dt><code>-i</code>, <code>--input-position=</code>&lt;bytes&gt;</dt>
<dd> starting position of domain in input file [0]</dd>
<dt><code>-I</code>, <code>--verify-input-size</code></dt>
<dd> verify input file size with size in mapfile</dd>
<dt><code>-J</code>, <code>--verify-on-error</code></dt>
<dd> reread latest good sector after every error</dd>
<dt><code>-K</code>, <code>--skip-size</code>=<i>[</i>&lt;i&gt;][,&lt;max&gt;]</dt>
<dd> initial,maximum size to skip on read error</dd>
<dt><code>-L</code>, <code>--loose-domain</code></dt>
<dd> accept an incomplete domain mapfile</dd>
<dt><code>-m</code>, <code>--domain-mapfile=</code>&lt;file&gt;</dt>
<dd> restrict domain to finished blocks in &lt;file&gt;</dd>
<dt><code>-M</code>, <code>--retrim</code></dt>
<dd> mark all failed blocks as non-trimmed</dd>
<dt><code>-n</code>, <code>--no-scrape</code></dt>
<dd> skip the scraping phase</dd>
<dt><code>-N</code>, <code>--no-trim</code></dt>
<dd> skip the trimming phase</dd>
<dt><code>-o</code>, <code>--output-position=</code>&lt;bytes&gt;</dt>
<dd> starting position in output file [ipos]</dd>
<dt><code>-O</code>, <code>--reopen-on-error</code></dt>
<dd> reopen input file after every read error</dd>
<dt><code>-p</code>, <code>--preallocate</code></dt>
<dd> preallocate space on disc for output file</dd>
<dt><code>-P</code>, <code>--data-preview[=</code>&lt;lines&gt;]</dt>
<dd> show some lines of the latest data read [3]</dd>
<dt><code>-q</code>, <code>--quiet</code></dt>
<dd> suppress all messages</dd>
<dt><code>-r</code>, <code>--retry-passes=</code>&lt;n&gt;</dt>
<dd> exit after &lt;n&gt; retry passes (<code>-1</code>=<i>infinity</i>) [0]</dd>
<dt><code>-R</code>, <code>--reverse</code></dt>
<dd> reverse the direction of all passes</dd>
<dt><code>-s</code>, <code>--size=</code>&lt;bytes&gt;</dt>
<dd> maximum size of input data to be copied</dd>
<dt><code>-S</code>, <code>--sparse</code></dt>
<dd> use sparse writes for output file</dd>
<dt><code>-t</code>, <code>--truncate</code></dt>
<dd> truncate output file to zero size</dd>
<dt><code>-T</code>, <code>--timeout=</code>&lt;interval&gt;</dt>
<dd> maximum time since last successful read</dd>
<dt><code>-u</code>, <code>--unidirectional</code></dt>
<dd> run all passes in the same direction</dd>
<dt><code>-v</code>, <code>--verbose</code></dt>
<dd> be verbose (a 2nd <code>-v</code> gives more)</dd>
<dt><code>-w</code>, <code>--ignore-write-errors</code></dt>
<dd> make fill mode ignore write errors</dd>
<dt><code>-x</code>, <code>--extend-outfile=</code>&lt;bytes&gt;</dt>
<dd> extend outfile size to be at least this long</dd>
<dt><code>-X</code>, <code>--max-read-errors=</code>&lt;n&gt;</dt>
<dd> maximum number of read errors allowed</dd>
<dt><code>-y</code>, <code>--synchronous</code></dt>
<dd> use synchronous writes for output file</dd>
<dt><code>-Z</code>, <code>--max-read-rate=</code>&lt;bytes&gt;</dt>
<dd> maximum read rate in bytes/s</dd>
<dt><code>--ask</code></dt>
<dd> ask for confirmation before starting the copy</dd>
<dt><code>--cpass=</code>&lt;n&gt;[,&lt;n&gt;]</dt>
<dd> select what copying pass(es) to run</dd>
<dt><code>--delay-slow=</code>&lt;interval&gt;</dt>
<dd> initial delay before checking slow reads [30]</dd>
<dt><code>--log-events=</code>&lt;file&gt;</dt>
<dd> log significant events in &lt;file&gt;</dd>
<dt><code>--log-rates=</code>&lt;file&gt;</dt>
<dd> log rates and error sizes in &lt;file&gt;</dd>
<dt><code>--log-reads=</code>&lt;file&gt;</dt>
<dd> log all read operations in &lt;file&gt;</dd>
<dt><code>--mapfile-interval</code>=<i>[i][</i>,i]</dt>
<dd> save/sync mapfile at given interval [auto]</dd>
<dt><code>--max-slow-reads=</code>&lt;n&gt;</dt>
<dd> maximum number of slow reads allowed</dd>
<dt><code>--pause-on-error=</code>&lt;interval&gt;</dt>
<dd> time to wait after each read error [0]</dd>
<dt><code>--pause-on-pass=</code>&lt;interval&gt;</dt>
<dd> time to wait between passes [0]</dd>
<dt><code>--reset-slow</code></dt>
<dd> reset slow reads if rate rises above min</dd></dl>
<p> Numbers may be in decimal, hexadecimal or octal, and may be followed by a multiplier: s = sectors, k = 1000, Ki = 1024, M = 10^6, Mi = 2^20, etc&#8230; Time intervals have the format 1[.5][smhd] or 1/2[smhd]. </p>
<p> Exit status: 0 for a normal exit, 1 for environmental problems (file not found, invalid flags, I/O errors, etc), 2 to indicate a corrupt or invalid input file, 3 for an internal consistency error (eg, bug) which caused ddrescue to panic.</p>
<h2>REPORTING BUGS</h2>
<p> Report bugs to bug-ddrescue [at] gnu.org<br/>
 Ddrescue home page: <a rel="nofollow" href="http://www.gnu.org/software/ddrescue/ddrescue.html">http://www.gnu.org/software/ddrescue/ddrescue.html</a><br/>
 General help using GNU software: <a rel="nofollow" href="http://www.gnu.org/gethelp">http://www.gnu.org/gethelp</a></p>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 2017 Antonio Diaz Diaz. License GPLv2+: GNU GPL version 2 or later &lt;<a rel="nofollow" href="http://gnu.org/licenses/gpl.html">http://gnu.org/licenses/gpl.html</a>&gt;<br/>
 This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
<h2>SEE ALSO</h2>
<p> The full documentation for <code>ddrescue</code> is maintained as a Texinfo manual. If the <code>info</code> and <code>ddrescue</code> programs are properly installed at your site, the command</p>
<dl>
<dd> <code>info ddrescue</code></dd></dl>
<p> should give you access to the complete manual. </p>

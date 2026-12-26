---

title: "ddrescue(1)"
name: "ddrescue"
section: "1"
letter: "d"
url: "/docs/linux/man/1-ddrescue/"
description: "ddrescue – data recovery tool"
---

<p>ddrescue – data recovery tool</p> <h2>SYNOPSIS</h2>
<pre><code>ddrescue [options] infile outfile
    [mapfile]</code></pre><h2>DESCRIPTION</h2>
<p>GNU ddrescue is a data recovery tool. It copies data from one file or block device (hard disc, cdrom, etc) to another, trying to rescue the good parts first in case of read errors.</p>
<p>Always use a mapfile unless you know you won't need it. Without a mapfile, ddrescue can't resume a rescue, only reinitiate it. Be careful to not specify by mistake an old mapfile from an unrelated rescue.</p>
<p>NOTE: In versions of ddrescue prior to 1.20 the mapfile was called 'logfile'. The format is the same; only the name has changed.</p>
<p>If you reboot, check the device names before restarting ddrescue. Don't use options '-F' or '-G' without reading the manual first.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>-a</b>, <b>--min-read-rate=</b>&lt;bytes&gt;</dt> 
<dd>minimum read rate of good areas in bytes/s</dd> 
<dt><b>-A</b>, <b>--try-again</b></dt> 
<dd>mark non-trimmed, non-scraped as non-tried</dd> 
<dt><b>-b</b>, <b>--sector-size=</b>&lt;bytes&gt;</dt> 
<dd>sector size of input device [default 512]</dd> 
<dt><b>-B</b>, <b>--binary-prefixes</b></dt> 
<dd>show binary multipliers in numbers [SI]</dd> 
<dt><b>-c</b>, <b>--cluster-size=</b>&lt;sectors&gt;</dt> 
<dd>sectors to copy at a time [128]</dd> 
<dt><b>-C</b>, <b>--complete-only</b></dt> 
<dd>don't read new data beyond mapfile limits</dd> 
<dt><b>-d</b>, <b>--idirect</b></dt> 
<dd>use direct disc access for input file</dd> 
<dt><b>-D</b>, <b>--odirect</b></dt> 
<dd>use direct disc access for output file</dd> 
<dt><b>-e</b>, <b>--max-bad-areas</b>=<i>[</i>+]&lt;n&gt;</dt> 
<dd>maximum number of [new] bad areas allowed</dd> 
<dt><b>-E</b>, <b>--max-error-rate=</b>&lt;bytes&gt;</dt> 
<dd>maximum allowed rate of read errors per second</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>overwrite output device or partition</dd> 
<dt><b>-F</b>, <b>--fill-mode=</b>&lt;types&gt;</dt> 
<dd>fill blocks of given types with data (?*/-+l)</dd> 
<dt><b>-G</b>, <b>--generate-mode</b></dt> 
<dd>generate approximate mapfile from partial copy</dd> 
<dt><b>-H</b>, <b>--test-mode=</b>&lt;file&gt;</dt> 
<dd>set map of good/bad blocks from given mapfile</dd> 
<dt><b>-i</b>, <b>--input-position=</b>&lt;bytes&gt;</dt> 
<dd>starting position of domain in input file [0]</dd> 
<dt><b>-I</b>, <b>--check-input-size</b></dt> 
<dd>compare input file size with size in mapfile</dd> 
<dt><b>-J</b>, <b>--check-on-error</b></dt> 
<dd>reread latest good sector after every error</dd> 
<dt><b>-K</b>, <b>--skip-size</b>=<i>[</i>&lt;i&gt;][,&lt;max&gt;]</dt> 
<dd>initial,maximum size to skip on read error</dd> 
<dt><b>-L</b>, <b>--loose-domain</b></dt> 
<dd>accept unordered domain mapfile with gaps</dd> 
<dt><b>-m</b>, <b>--domain-mapfile=</b>&lt;file&gt;</dt> 
<dd>restrict domain to finished blocks in &lt;file&gt;</dd> 
<dt><b>-M</b>, <b>--retrim</b></dt> 
<dd>mark some failed blocks as non-trimmed</dd> 
<dt><b>-n</b>, <b>--no-scrape</b></dt> 
<dd>skip the scraping phase</dd> 
<dt><b>-N</b>, <b>--no-sweep</b></dt> 
<dd>skip the sweeping phase</dd> 
<dt><b>--no-trim</b></dt> 
<dd>skip the trimming phase</dd> 
<dt><b>-o</b>, <b>--output-position=</b>&lt;bytes&gt;</dt> 
<dd>starting position in output file [ipos]</dd> 
<dt><b>-O</b>, <b>--reopen-on-error</b></dt> 
<dd>reopen input file after every read error</dd> 
<dt><b>-p</b>, <b>--preallocate</b></dt> 
<dd>preallocate space on disc for output file</dd> 
<dt><b>-P</b>, <b>--data-preview[=</b>&lt;lines&gt;]</dt> 
<dd>show some lines of the latest data read [3]</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>suppress all messages</dd> 
<dt><b>-r</b>, <b>--retry-passes=</b>&lt;n&gt;</dt> 
<dd>exit after &lt;n&gt; retry passes (<b>-1</b>=<i>infinity</i>) [0]</dd> 
<dt><b>-R</b>, <b>--reverse</b></dt> 
<dd>reverse the direction of all passes</dd> 
<dt><b>-s</b>, <b>--size=</b>&lt;bytes&gt;</dt> 
<dd>maximum size of input data to be copied</dd> 
<dt><b>-S</b>, <b>--sparse</b></dt> 
<dd>use sparse writes for output file</dd> 
<dt><b>-t</b>, <b>--truncate</b></dt> 
<dd>truncate output file to zero size</dd> 
<dt><b>-T</b>, <b>--timeout=</b>&lt;interval&gt;</dt> 
<dd>maximum time since last successful read</dd> 
<dt><b>-u</b>, <b>--unidirectional</b></dt> 
<dd>run all passes in the same direction</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>be verbose (a 2nd <b>-v</b> gives more)</dd> 
<dt><b>-w</b>, <b>--ignore-write-errors</b></dt> 
<dd>make fill mode ignore write errors</dd> 
<dt><b>-W</b>, <b>--compare-before-write</b></dt> 
<dd>omit superfluous writes in rescue mode</dd> 
<dt><b>-x</b>, <b>--extend-outfile=</b>&lt;bytes&gt;</dt> 
<dd>extend outfile size to be at least this long</dd> 
<dt><b>-X</b>, <b>--max-read-errors=</b>&lt;n&gt;</dt> 
<dd>maximum number of read errors allowed</dd> 
<dt><b>-y</b>, <b>--synchronous</b></dt> 
<dd>use synchronous writes for output file</dd> 
<dt><b>-Z</b>, <b>--max-read-rate=</b>&lt;bytes&gt;</dt> 
<dd>maximum read rate in bytes/s</dd> 
<dt><b>--ask</b></dt> 
<dd>ask for confirmation before starting the copy</dd> 
<dt><b>--bad-sector-data=</b>&lt;file&gt;</dt> 
<dd>treat sectors with &lt;file&gt; data as read errors</dd> 
<dt><b>--command-mode</b></dt> 
<dd>execute commands from standard input</dd> 
<dt><b>--continue-on-errno=</b>&lt;n&gt;[,&lt;n&gt;]</dt> 
<dd>treat errno code &lt;n&gt; as non-fatal</dd> 
<dt><b>--cpass=</b>&lt;range&gt;</dt> 
<dd>select what copying pass(es) to run</dd> 
<dt><b>--delay-slow=</b>&lt;interval&gt;</dt> 
<dd>initial delay before checking slow reads [30]</dd> 
<dt><b>--log-events=</b>&lt;file&gt;</dt> 
<dd>log significant events in &lt;file&gt;</dd> 
<dt><b>--log-rates=</b>&lt;file&gt;</dt> 
<dd>log rates and error sizes in &lt;file&gt;</dd> 
<dt><b>--log-reads=</b>&lt;file&gt;</dt> 
<dd>log all read operations in &lt;file&gt;</dd> 
<dt><b>--mapfile-interval</b>=<i>[i][</i>,i]</dt> 
<dd>save/sync mapfile at given interval [auto]</dd> 
<dt><b>--max-slow-reads=</b>&lt;n&gt;</dt> 
<dd>maximum number of slow reads allowed</dd> 
<dt><b>--pause-on-error=</b>&lt;interval&gt;</dt> 
<dd>time to wait after each read error [0]</dd> 
<dt><b>--pause-on-pass=</b>&lt;interval&gt;</dt> 
<dd>time to wait between passes [0]</dd> 
<dt><b>--reset-slow</b></dt> 
<dd>reset slow reads if rate rises above min</dd> 
<dt><b>--same-file</b></dt> 
<dd>allow infile and outfile to be the same file</dd>
</dl>
<p>Numbers may be in decimal, hexadecimal, or octal, may contain underscore separators between groups of digits, and may be followed by a SI or binary multiplier and 's' for 'sectors': 1_234_567kB, 4Kis, 0x1234_5678, 07_777. In rescue mode, '--size=output' uses the size of the output file or device. Time intervals have the format 1[.5][smhd] or 1/2[smhd].</p> <h2>EXIT STATUS</h2>
<p>0 for a normal exit, 1 for environmental problems (file not found, invalid command-line options, I/O errors, etc), 2 to indicate a corrupt or invalid input file, 3 for an internal consistency error (e.g., bug) which caused ddrescue to panic.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to bug-ddrescue@gnu.org <br/> Ddrescue home page: http://www.gnu.org/software/ddrescue/ddrescue.html <br/> General help using GNU software: http://www.gnu.org/gethelp</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2026 Antonio Diaz Diaz. License GPLv2+: GNU GPL version 2 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>ddrescue</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>ddrescue</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info ddrescue</b></dd>
</dl>
<p>should give you access to the complete manual.</p>

---

title: "btt(1)"
name: "btt"
section: "1"
letter: "b"
url: "/docs/linux/man/1-btt/"
description: "btt – analyse block i/o traces produces by blktrace"
---

<p>btt – analyse block i/o traces produces by blktrace</p>

 <h2>SYNOPSIS</h2>
<pre><code>btt
[ -a | --seek-absolute ]
[ -A | --all-data ]
[ -B &lt;output name&gt; | --dump-blocknos=&lt;output name&gt; ]
[ -d &lt;seconds&gt; | --range-delta=&lt;seconds&gt; ]
[ -D &lt;dev;...&gt; | --devices=&lt;dev;...&gt; ]
[ -e &lt;exe,...&gt; | --exes=&lt;exe,...&gt; ]
[ -h | --help ]
[ -i &lt;input name&gt; | --input-file=&lt;input name&gt; ]
[ -I &lt;output name&gt; | --iostat=&lt;output name&gt; ]
[ -l &lt;output name&gt; | --d2c-latencies=&lt;output name&gt; ]
[ -L &lt;freq&gt; | --periodic-latencies=&lt;freq&gt; ]
[ -m &lt;output name&gt; | --seeks-per-second=&lt;output name&gt; ]
[ -M &lt;dev map&gt; | --dev-maps=&lt;dev map&gt;
[ -o &lt;output name&gt; | --output-file=&lt;output name&gt; ]
[ -p &lt;output name&gt; | --per-io-dump=&lt;output name&gt; ]
[ -P &lt;output name&gt; | --per-io-trees=&lt;output name&gt; ]
[ -q &lt;output name&gt; | --q2c-latencies=&lt;output name&gt; ]
[ -Q &lt;output name&gt; | --active-queue-depth=&lt;output name&gt; ]
[ -r | --no-remaps ]
[ -s &lt;output name&gt; | --seeks=&lt;output name&gt; ]
[ -S &lt;interval&gt; | --iostat-interval=&lt;interval&gt; ]
[ -t &lt;sec&gt; | --time-start=&lt;sec&gt; ]
[ -T &lt;sec&gt; | --time-end=&lt;sec&gt; ]
[ -u &lt;output name&gt; | --unplug-hist=&lt;output name&gt; ]
[ -v | --verbose ]
[ -V | --version ]
[ -X | --easy-parse-avgs ]
[ -z &lt;output name&gt; | --q2d-latencies=&lt;output name&gt; ]
[ -Z | --do-active ]</code></pre><h2>DESCRIPTION</h2>
<p>btt is a post-processing tool for the block layer IO tracing tool called <a href="/docs/linux/man/8-blktrace/">blktrace</a>(8). As noted in its documentation, blktrace is a block layer IO tracing mechanism which provides detailed information about request queue operations up to user space.</p>
<p>btt will take in binary dump data from blkparse, and analyse the events, producing a series of output from the analysis. It will also build .dat files containing &quot;range data&quot; -- showing things like Q activity (periods of time while Q events are being produced), C activity (likewise for command completions), and etc.</p>
<p>Included with the distribution is a simple 3D plotting utility, <i>bno_plot</i>, which can plot the block numbers btt outputs if the <i>-B</i> option is specified. The display will display each IO generated, with the time (seconds) along the X-axis, the block number (start) along the Y-axis and the number of blocks transferred in the IO represented along the Z-axis.</p>

 <h2>OPTIONS</h2>
<p><b>-a</b> <br/> <b>--seek-absolute</b></p>
<p>When specified on the command line, this directs btt to calculate seek distances based solely upon the ending block address of one IO, and the start of the next. By default <b>btt</b> uses the concept of the closeness to either the beginning or end of the previous IO. See the Users Manual for more details about seek distances.</p>
<p><b>-A</b> <br/> <b>--all-data</b></p>
<p>Normally <b>btt</b> will not print out verbose information concerning per-process and per-device data. If you desire that level of detail you can specify this option.</p>
<p><b>-B &lt;<i>output name</i>&gt;</b> <br/> <b>--dump-blocknos=&lt;<i>output name</i>&gt;</b></p>
<p>This option will output absolute block numbers to three files prefixed by the specified output name:</p><p><i>prefix_device_r.dat</i> <br/> All read block numbers are output, first column is time (seconds), second is the block number, and the third column is the ending block number.</p>
<p><i>prefix_device_w.dat</i> <br/> All write block numbers are output, first column is time (seconds), second is the block number, and the third column is the ending block number.</p>
<p><i>prefix_device_c.dat</i> <br/> All block numbers (read and write) are output, first column is time (seconds), second is the block number, and the third column is the ending block number.</p> <p><b>-d &lt;<i>seconds</i>&gt;</b> <br/> <b>--range-delta=&lt;<i>seconds</i>&gt;</b></p>
<p><b>btt</b> outputs a file containing Q and C activity, the notion of active traces simply means that there are Q or C traces occurring within a certain period of each other. The default values is 0.1 seconds; with this option allowing one to change that granularity. The smaller the value, the more data points provided.</p>
<p><b>-D &lt;<i>dev;...</i>&gt;</b> <br/> <b>--devices=&lt;<i>dev;...</i>&gt;</b></p>
<p>Normally, <b>btt</b> will produce data for all devices detected in the traces parsed. With this option, one can reduce the analysis to one or more devices provided in the string passed to this option. The device identifiers are the major and minor number of each device, and each device identifier is separated by a colon (:). A valid specifier for devices 8,0 and 8,8 would then be: <i>8,0:8,8</i>.</p>
<p><b>-e &lt;<i>exe,...</i>&gt;</b> <br/> <b>--exes=&lt;<i>exe,...</i>&gt;</b></p>
<p>The -e option supplies the list of executables that will have I/Os analysed.</p>
<p><b>-h</b> <br/> <b>--help</b></p>
<p>Shows a short summary of possible command line option</p>
<p><b>-i &lt;<i>input name</i>&gt;</b> <br/> <b>--input-file &lt;<i>input file</i>&gt;</b></p>
<p>Specifies the input file to analyse. This should be a trace file produced by <i>blktrace</i> (8).</p>
<p><b>-I &lt;<i>output name</i>&gt;</b> <br/> <b>--iostat=&lt;<i>output name</i>&gt;</b></p>
<p>The -I option directs btt to output iostat-like data to the specified file. Refer to the iostat (sysstat) documentation for details on the data columns.</p>
<p><b>-l &lt;<i>output name</i>&gt;</b> <br/> <b>--d2c-latencies=&lt;<i>output name</i>&gt;</b></p>
<p>The -l option allows one to output per-IO D2C latencies respectively. The supplied argument provides the basis for the output name for each device.</p>
<p><b>-L &lt;<i>freq</i>&gt;</b> <br/> <b>--periodic-latencies=&lt;<i>freq</i>&gt;</b></p>
<p>The -L option allows one to output periodic latency information for both Q2C and D2C latencies. The frequency specified will regulate how often an average latency is output -- a floating point value expressing seconds.</p>
<p><b>-m &lt;<i>output name</i>&gt;</b> <br/> <b>--seeks-per-second=&lt;<i>output name</i>&gt;</b></p>
<p>Trigger btt to output seeks-per-second information. The first column will contain a time value (seconds), and the second column will indicate the number of seeks per second at that point.</p>
<p><b>-M &lt;<i>dev map</i>&gt;</b> <br/> <b>--dev-maps=&lt;<i>dev map</i>&gt;</b></p>
<p>The -M option takes in a file generated by the provided script (gen_disk_info.py), and allows for better output of device names.</p>
<p><b>-o &lt;<i>output name</i>&gt;</b> <br/> <b>--output-file=&lt;<i>output name</i>&gt;</b></p>
<p>Specifies the output file name.</p>
<p><b>-p &lt;<i>output name</i>&gt;</b> <br/> <b>--per-io-dump=&lt;<i>output name</i>&gt;</b></p>
<p>The -p option will generate a file that contains a list of all IO &quot;sequences&quot; - showing the parts of each IO (Q, A, I/M, D, &amp; C).</p>
<p><b>-P &lt;<i>output name</i>&gt;</b> <br/> <b>--per-io-trees=&lt;<i>output name</i>&gt;</b></p>
<p>The -P option will generate a file that contains a list of all IO &quot;sequences&quot; - showing only the Q, D &amp; C operation times. The D &amp; C time values are separated from the Q time values with a vertical bar.</p>
<p><b>-q &lt;<i>output name</i>&gt;</b> <br/> <b>--q2c-latencies=&lt;<i>output name</i>&gt;</b></p>
<p>The -q option allows one to output per-IO Q2C latencies respectively. The supplied argument provides the basis for the output name for each device.</p>
<p><b>-Q &lt;<i>output name</i>&gt;</b> <br/> <b>--active-queue-depth=&lt;<i>output name</i>&gt;</b></p>
<p>The -Q option allows one to output data files showing the time stamp and the depth of active commands (those issued but not completed).</p>
<p><b>-r</b> <br/> <b>--no-remaps</b></p>
<p>Ignore remap traces; older kernels did not implement the full remap PDU.</p>
<p><b>-s &lt;<i>output name</i>&gt;</b> <br/> <b>--seeks=&lt;<i>output name</i>&gt;</b></p>
<p>The -s option instructs btt to output seek data, the argument provided is the basis for file names output. There are two files per device, read seeks and write seeks.</p>
<p><b>-S &lt;<i>interval</i>&gt;</b> <br/> <b>--iostat-interval=&lt;<i>interval</i>&gt;</b></p>
<p>The -S option specifies the interval to use between data output, it defaults to once per second.</p>
<p><b>-t &lt;<i>sec</i>&gt;</b> <br/> <b>--time-start=&lt;<i>sec</i>&gt;</b> <br/> <b>-T &lt;<i>sec</i>&gt;</b> <br/> <b>--time-end=&lt;<i>sec</i>&gt;</b></p>
<p>The -t/-T options allow one to set a start and/or end time for analysing - analysing will only be done for traces after -t's argument and before -T's argument. (-t and -T are optional, so if you specify just -t, analysis will occur for all traces after the time specified. Similarly, if only -T is specified, analysis stops after -T's seconds.)</p>
<p><b>-u &lt;<i>output name</i>&gt;</b> <br/> <b>--unplug-hist=&lt;<i>output name</i>&gt;</b></p>
<p>This option instructs <b>btt</b> to generate a data file containing histogram information for unplug traces on a per device basis. It shows how many times an unplug was hit with a specified number of IOs released. There are 21 output values into the file, as follows:</p>
<p>a value of 0 represents 0..4 counts
<br/>
a value of 1 represents 5..9 counts
<br/>
a value of 2 represents 10..14 counts
<br/>
etc, until
<br/>
a value of 20 represents 100+ counts
</p>
<p>The file name(s) generated use the text string passed as an argument for the prefix, followed by the device identifier in <i>major,minor</i> form, with a <i>.dat</i> extension. For example, with <i>-u</i> <i>up_hist</i> specified on the command line: <i>up_hist_008,032.dat</i>.</p> <p><b>-V</b> <br/> <b>--version</b></p>
<p>Shows the version of btt.</p>
<p><b>-v</b> <br/> <b>--verbose</b></p>
<p>Requests a more verbose output.</p>
<p><b>-X</b> <br/> <b>--easy-parse-avgs</b></p>
<p>Provide data in an easy-to-parse form and write it to a file with .avg exentsion</p>
<p><b>-z &lt;<i>output name</i>&gt;</b> <br/> <b>--q2d-latencies=&lt;<i>output name</i>&gt;</b></p>
<p>The -z option allows one to output per-IO Q2D latencies respectively. The supplied argument provides the basis for the output name for each device.</p>
<p><b>-Z</b> <br/> <b>--do-active</b></p>
<p>The -Z will output files containing data which can be plotted showing per-device (and total system) I/O activity.</p>

 <h2>AUTHORS</h2>
<p><i>btt</i> was written by Alan D. Brunelle. This man page was created from the <i>blktrace</i> documentation by Bas Zoetekouw.</p>

 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;linux-btrace@vger.kernel.org&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2006 Jens Axboe, Alan D. Brunelle and Nathan Scott. <br/> This is free software. You may redistribute copies of it under the terms of the GNU General Public License &lt;http://www.gnu.org/licenses/gpl.html&gt;. There is NO WARRANTY, to the extent permitted by law. <br/> This manual page was created for Debian by Bas Zoetekouw. It was derived from the documentation provided by the authors and it may be used, distributed and modified under the terms of the GNU General Public License, version 2. <br/> On Debian systems, the text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-2.</p>
 <h2>SEE ALSO</h2>
<p>The btt Users Guide, which can be found in /usr/share/doc/blktrace/btt.pdf <br/> bno_plot (1), blktrace (8), blkparse (1), verify_blkparse (1), blkrawverify (1), btt (1)</p>

---

title: "ioping(1)"
name: "ioping"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ioping/"
description: "ioping – simple disk I/O latency monitoring tool"
---

<p>ioping – simple disk I/O latency monitoring tool</p> <h2>SYNOPSYS</h2>
<table> <tr> <td><code>ioping</code></td> <td>[<b>-ABCDJLNRWGYykq</b>] [<b>-a</b> <i>count</i>] [<b>-b</b> <i>count</i>] [<b>-c</b> <i>count</i>] [<b>-e</b> <i>seed</i>] [<b>-i</b> <i>interval</i>] [<b>-l</b> <i>speed</i>] [<b>-r</b> <i>rate</i>] [<b>-t</b> <i>time</i>] [<b>-T</b> <i>time</i>] [<b>-s</b> <i>size</i>] [<b>-S</b> <i>wsize</i>] [<b>-o</b> <i>offset</i>] [<b>-w</b> <i>deadline</i>] [<b>-p</b> <i>period</i>] [<b>-P</b> <i>period</i>] [<b>-I</b> <i>[format]</i>] <i>directory</i>|<i>file</i>|<i>device</i> <br/> </td> </tr>
</table>
<table> <tr> <td><code>ioping</code></td> <td><b>-h</b> | <b>-v</b> <br/> </td> </tr>
</table> <h2>DESCRIPTION</h2>
<p>This tool generates various I/O patterns and lets you monitor I/O speed and latency in real time.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>-warmup</b> <i>count</i></dt> 
<dd>Ignore in statistics first <i>count</i> requests, default 1. First request usually is much slower due to power-saving features.</dd> 
<dt><b>-b</b>, <b>-burst</b> <i>count</i></dt> 
<dd>Make series of <i>count</i> requests without delay, default <b>0</b>. Aggressive power-saving features slow down requests even after short delay.</dd> 
<dt><b>-c</b>, <b>-count</b> <i>count</i></dt> 
<dd>Stop after <i>count</i> requests, default <b>0</b> (infinite).</dd> 
<dt><b>-e</b>, <b>-entropy</b> <i>seed</i></dt> 
<dd>Set seed for random number generator, default <b>0</b> (random).</dd> 
<dt><b>-i</b>, <b>-interval</b> <i>time</i></dt> 
<dd>Set <i>time</i> between requests, default <b>1s</b>.</dd> 
<dt><b>-l</b>, <b>-speed-limit</b> <i>size</i></dt> 
<dd>Set speed limit in <i>size</i> per second. Increases interval to request-size / speed.</dd> 
<dt><b>-r</b>, <b>-rate-limit</b> <i>count</i></dt> 
<dd>Set rate limit in <i>count</i> per second. Increases interval to 1 / rate.</dd> 
<dt><b>-t</b>, <b>-min-time</b> <i>time</i></dt> 
<dd>Minimal valid request time (<b>0us</b>). Too fast requests are ignored in statistics.</dd> 
<dt><b>-T</b>, <b>-max-time</b> <i>time</i></dt> 
<dd>Maximum valid request time. Too slow requests are ignored in statistics.</dd> 
<dt><b>-s</b>, <b>-size</b> <i>size</i></dt> 
<dd>Request size, default <b>4k</b>.</dd> 
<dt><b>-S</b>, <b>-work-size</b> <i>size</i></dt> 
<dd>Working set size (<b>1m</b> for directory, whole size for file or device).</dd> 
<dt><b>-o</b>, <b>-work-offset</b> <i>size</i></dt> 
<dd>Starting offset in the file/device (0).</dd> 
<dt><b>-w</b>, <b>-work-time</b> <i>time</i></dt> 
<dd>Stop after <i>time</i> passed, default <b>0</b> (infinite).</dd> 
<dt><b>-p</b>, <b>-print-count</b> <i>count</i></dt> 
<dd>Print raw statistics for every <i>count</i> requests (see format below).</dd> 
<dt><b>-P</b>, <b>-print-interval</b> <i>time</i></dt> 
<dd>Print raw statistics for every <i>time</i>.</dd> 
<dt><b>-A</b>, <b>-async</b></dt> 
<dd>Use asynchronous I/O (<b><a href="/docs/linux/man/2-io_setup/">io_setup</a></b>(2), <b><a href="/docs/linux/man/2-io_submit/">io_submit</a></b>(2) etc syscalls).</dd> 
<dt><b>-B</b>, <b>-batch</b></dt> 
<dd>Batch mode. Be quiet and print final statistics in raw format.</dd> 
<dt><b>-C</b>, <b>-cached</b></dt> 
<dd>Use cached I/O. Suppress cache invalidation via <b><a href="/docs/linux/man/2-posix_fadvise/">posix_fadvise</a></b>(2)) before read and <b><a href="/docs/linux/man/2-fdatasync/">fdatasync</a></b>(2) after each write.</dd> 
<dt><b>-D</b>, <b>-direct</b></dt> 
<dd>Use direct I/O (see <b>O_DIRECT</b> in <b><a href="/docs/linux/man/2-open/">open</a></b>(2)).</dd> 
<dt><b>-I</b>, <b>-time</b> <i>[format]</i></dt> 
<dd>Print current time for each request. Optional argument defines time format in <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) notation, default is &quot;%b %d %T&quot; (Jan 01 00:00:00).</dd> 
<dt><b>-J</b>, <b>-json</b></dt> 
<dd>Print output in JSON format.</dd> 
<dt><b>-L</b>, <b>-linear</b></dt> 
<dd>Use sequential operations rather than random. This also sets default request size to <b>256k</b> (as in <b>-size 256k</b>).</dd> 
<dt><b>-N</b>, <b>-nowait</b></dt> 
<dd>Set RWF_NOWAIT on I/O, indicating to the kernel to do not wait if request cannot be executed immediately. (see <b>RWF_NOWAIT</b> in <b><a href="/docs/linux/man/2-preadv2/">preadv2</a></b>(2))</dd> 
<dt><b>-R</b>, <b>-rapid</b></dt> 
<dd>Disk seek rate test, or bandwidth test if used together with <b>-linear</b>. <p>This option suppress human-readable output for each request (as <b>-quiet</b>), sets default interval to zero (<b>-interval 0</b>), stops measurement after 3 seconds (<b>-work-time 3</b>) and increases default working set size to 64m (<b>-work-size 64m</b>). Working set (<b>-work-size</b>) should be increased accordingly if disk has huge hardware cache.</p> </dd> 
<dt><b>-W</b>, <b>-write</b></dt> 
<dd>Use writes rather than reads. Safe for temporary file in directory target. Write I/O gives more reliable results for systems where non-cached reads are not supported or cached at some level.</dd>
<dd>Might be <b>*DANGEROUS*</b> for file/device: it will shred your data. In this case should be repeated three times (<b>-WWW</b>).</dd></dl>
<dl> 
<dt><b>-G</b>, <b>-read-write</b></dt> 
<dd>Alternate read and write requests.</dd> 
<dt><b>-Y</b>, <b>-sync</b></dt> 
<dd>Use sync I/O (see <b>O_SYNC</b> in <b><a href="/docs/linux/man/2-open/">open</a></b>(2)).</dd> 
<dt><b>-y</b>, <b>-dsync</b></dt> 
<dd>Use data sync I/O (see <b>O_DSYNC</b> in <b><a href="/docs/linux/man/2-open/">open</a></b>(2)).</dd> 
<dt><b>-k</b>, <b>-keep</b></dt> 
<dd>Keep and reuse temporary working file &quot;ioping.tmp&quot; (only for directory target).</dd> 
<dt><b>-q</b>, <b>-quiet</b></dt> 
<dd>Suppress periodical human-readable output.</dd> 
<dt><b>-h</b>, <b>-help</b></dt> 
<dd>Display help message and exit.</dd> 
<dt><b>-v</b>, <b>-version</b></dt> 
<dd>Display version and exit.</dd>
</dl> <h3>Argument suffixes</h3>
<p>For options that expect time argument (<b>-interval</b>, <b>-print-interval</b> and <b>-work-time</b>), default is seconds, unless you specify one of the following suffixes (case-insensitive):</p>
<dl> 
<dt><b>ns</b>, <b>nsec</b></dt> 
<dd>nanoseconds (a billionth of a second, 1 / 1 000 000 000)</dd> 
<dt><b>us</b>, <b>usec</b></dt> 
<dd>microseconds (a millionth of a second, 1 / 1 000 000)</dd> 
<dt><b>ms</b>, <b>msec</b></dt> 
<dd>milliseconds (a thousandth of a second, 1 / 1 000)</dd> 
<dt><b>s</b>, <b>sec</b></dt> 
<dd>seconds</dd> 
<dt><b>m</b>, <b>min</b></dt> 
<dd>minutes</dd> 
<dt><b>h</b>, <b>hour</b></dt> 
<dd>hours</dd>
</dl>
<p>For options that expect &quot;size&quot; argument (<b>-size</b>, <b>-speed-limit</b>, <b>-work-size</b> and <b>-work-offset</b>), default is bytes, unless you specify one of the following suffixes (case-insensitive):</p>
<dl> 
<dt><b>sector</b></dt> 
<dd>disk sectors (a sector is always 512).</dd> 
<dt><b>KiB</b>, <b>k</b>, <b>kb</b></dt> 
<dd>kilobytes (1 024 bytes)</dd> 
<dt><b>page</b></dt> 
<dd>memory pages (a page is always 4KiB).</dd> 
<dt><b>MiB</b>, <b>m</b>, <b>mb</b></dt> 
<dd>megabytes (1 048 576 bytes)</dd> 
<dt><b>GiB</b>, <b>g</b>, <b>gb</b></dt> 
<dd>gigabytes (1 073 741 824 bytes)</dd> 
<dt><b>TiB</b>, <b>t</b>, <b>tb</b></dt> 
<dd>terabytes (1 099 511 627 776 bytes)</dd>
</dl>
<p>For options that expect &quot;number&quot; argument (<b>-count</b> and <b>-print-count</b>) you can optionally specify one of the following suffixes (case-insensitive):</p>
<dl> 
<dt><b>k</b></dt> 
<dd>kilo (thousands, 1 000)</dd> 
<dt><b>m</b></dt> 
<dd>mega (millions, 1 000 000)</dd> 
<dt><b>g</b></dt> 
<dd>giga (billions, 1 000 000 000)</dd> 
<dt><b>t</b></dt> 
<dd>tera (trillions, 1 000 000 000 000)</dd>
</dl> <h2>EXIT STATUS</h2>
<p>Returns <b>0</b> upon success. The following error codes are defined:</p>
<dl> 
<dt><b>1</b></dt> 
<dd>Invalid usage (error in arguments).</dd> 
<dt><b>2</b></dt> 
<dd>Error during preparation stage.</dd> 
<dt><b>3</b></dt> 
<dd>Error during runtime.</dd>
</dl> <h2>RAW STATISTICS</h2>
<p><b>ioping -print-count 100 -count 200 -interval 0 -quiet .</b> <br/> 99 10970974 9024 36961531 90437 110818 358872 30756 100 12516420 <br/> 100 9573265 10446 42785821 86849 95733 154609 10548 100 10649035 <br/> (1) (2) (3) (4) (5) (6) (7) (8) (9) (10)</p>
<p>(1) count of requests in statistics <br/> (2) running time (nanoseconds) <br/> (3) requests per second (iops) <br/> (4) transfer speed (bytes per second) <br/> (5) minimal request time (nanoseconds) <br/> (6) average request time (nanoseconds) <br/> (7) maximum request time (nanoseconds) <br/> (8) request time standard deviation (nanoseconds) <br/> (9) total requests (including warmup, too slow or too fast) <br/> (10) total running time (nanoseconds)</p>
 <h2>JSON OUTPUT</h2>
<p>With option -J|--json ioping prints json array of objects: <br/> <b>[</b> <br/> <b>...</b> <br/> { <br/> // timestamps <br/> &quot;timestamp&quot;: (unix time in seconds as float), <br/> &quot;localtime&quot;: (local time ISO 8601),</p>
<p> <br/> // io target <br/> &quot;target&quot;: { <br/> &quot;path&quot;: (target path), <br/> &quot;fstype&quot;: (filesystem name), <br/> &quot;device&quot;: (device name), <br/> &quot;device_size&quot;: (device size in bytes) <br/> },</p>
<p> <br/> // io request <br/> &quot;io&quot;: { <br/> &quot;request&quot;: (request index), <br/> &quot;operation&quot;: (request type: &quot;read&quot; | &quot;write&quot;), <br/> &quot;size&quot;: (request size in bytes), <br/> &quot;time&quot;: (io time in ns), <br/> &quot;ignored&quot;: (ignored in statistics: true | false) <br/> },</p>
<p> <br/> // statistics <br/> &quot;stat&quot;: { <br/> &quot;count&quot;: (nr reqeusts), <br/> &quot;size&quot;: (total io size in bytes), <br/> &quot;time&quot;: (total io time in ns), <br/> &quot;iops&quot;: (avg iops), <br/> &quot;bps&quot;: (avg rate), <br/> &quot;min&quot;: (min io time in ns), <br/> &quot;avg&quot;: (avg io time in ns), <br/> &quot;max&quot;: (max io time in ns), <br/> &quot;mdev&quot;: (standard deviation in ns) <br/> },</p>
<p> <br/> // load statistics <br/> &quot;load&quot;: { <br/> &quot;count&quot;: (nr requests), <br/> &quot;size&quot;: (total io size in bytes), <br/> &quot;time&quot;: (total real time in ns), <br/> &quot;iops&quot;: (avg iops), <br/> &quot;bps&quot;: (avg rate) <br/> }, <br/> }, <br/> <b>...</b> <br/> <b>]</b></p>
 <h2>EXAMPLES</h2>
<dl> 
<dt><b>ioping .</b></dt> 
<dd>Show disk I/O latency using the default values and the current directory, until interrupted. This command prepares temporary (unlinked/hidden) working file and reads random chunks from it using non-cached read requests.</dd> 
<dt><b>ioping -c 10 -s 1M /tmp</b></dt> 
<dd>Measure latency on <b>/tmp</b> using 10 requests of 1 megabyte each.</dd> 
<dt><b>ioping -R /dev/sda</b></dt> 
<dd>Measure disk seek rate.</dd> 
<dt><b>ioping -RL /dev/sda</b></dt> 
<dd>Measure disk sequential speed.</dd> 
<dt><b>ioping -RLB . | awk '{print $4}'</b></dt> 
<dd>Get disk sequential speed in bytes per second.</dd> 
<dt><b>ioping -J . | jq -r --stream 'fromstream(1|truncate_stream(inputs)) | [.localtime, .io.time/1000000] | @tsv'</b></dt> 
<dd>Select localtime and io time in milliseconds from json outout.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-iostat/">iostat</a></b>(1), <b><a href="/docs/linux/man/1-dd/">dd</a></b>(1), <b><a href="/docs/linux/man/1-fio/">fio</a></b>(1), <b>stress</b>(1), <b><a href="/docs/linux/man/1-stress-ng/">stress-ng</a></b>(1), <b><a href="/docs/linux/man/1-dbench/">dbench</a></b>(1), <b><a href="/docs/linux/man/1-sysbench/">sysbench</a></b>(1), <b>fsstress,</b> <b>xfstests,</b> <b><a href="/docs/linux/man/8-hdparm/">hdparm</a></b>(8), <b><a href="/docs/linux/man/8-badblocks/">badblocks</a></b>(8),</p> <h2>HOMEPAGE</h2>
<p><a href="https://github.com/koct9i/ioping/">https://github.com/koct9i/ioping/</a>.</p> <h2>AUTHORS</h2>
<p>This program was written by Konstantin Khlebnikov <a href="mailto:koct9i@gmail.com">koct9i@gmail.com</a>. <br/> Man-page was written by Kir Kolyshkin <a href="mailto:kir@openvz.org">kir@openvz.org</a>.</p>

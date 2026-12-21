---

title: "fincore(1)"
name: "fincore"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fincore/"
description: "fincore – count pages of file contents in core"
---

<p>fincore – count pages of file contents in core</p> <h2>SYNOPSIS</h2>
<pre><code>fincore [options] file...</code></pre><h2>DESCRIPTION</h2>
<p><b>fincore</b> counts pages of file contents being resident in memory (in core), and reports the numbers. If an error occurs during counting, then an error message is printed to the stderr and <b>fincore</b> continues processing the rest of files listed in a command line. <b>fincore</b> uses the <b>cachestat</b>(2) syscall to count resident pages. If the <b>cachestat</b>(2) syscall is not available and <b>cachestat</b> usage is not forced with the <b>--cachestat</b> option, then <b>fincore</b> uses the <b><a href="/docs/linux/man/2-mincore/">mincore</a></b>(2) syscall as a fallback. The <b>cachestat</b>(2) syscall is more efficient than <b>mincore</b> because it does not require a page table lock to walks page tables, and also reports more information than <b>mincore</b>, like the number of cached pages, dirty pages, pages marked for writeback, evicted pages, and recently evicted pages. Another difference between the two syscalls is that if write permissions are not granted to the file, then <b>cachestat</b>(2) returns an error, while <b><a href="/docs/linux/man/2-mincore/">mincore</a></b>(2) for security reasons, returns fake data as if all pages were resident in memory (c.f.r. <i>kernel commit &quot;make mincore() more conservative&quot;</i> &lt;https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=134fca9063ad4851de767d1768180e5dede9a881&gt;).</p>
<p>The default output is subject to change. So whenever possible, you should avoid using default outputs in your scripts. Always explicitly define expected columns by using <b>--output</b> <i>columns-list</i> in environments where a stable output is required.</p> <h2>OPTIONS</h2>
<p><b>-n</b>, <b>--noheadings</b></p>
<p>Do not print a header line in status output.</p>
<p><b>-b</b>, <b>--bytes</b></p>
<p>Print sizes in bytes rather than in human-readable form.</p><p>By default, sizes are shown in units that are powers of 1024 bytes. The formal abbreviations for these units (KiB, MiB, GiB, ...) are further shortened to just their first letter: K, M, G, ....</p> <p><b>-c</b>, <b>--total</b></p>
<p>produce a grand total.</p>
<p><b>-C</b>, <b>--cachestat</b></p>
<p>force usage of the <b>cachestat</b>(2) syscall instead of <b><a href="/docs/linux/man/2-mincore/">mincore</a></b>(2), and fail if it’s not available.</p>
<p><b>-o</b>, <b>--output</b> <i>list</i></p>
<p>Define output columns. See the <b>--help</b> output to get a list of the currently supported columns. The default list of columns may be extended if <i>list</i> is specified in the format <i>+list</i>.</p>
<p><b>--output-all</b></p>
<p>Output all available columns.</p>
<p><b>-r</b>, <b>--raw</b></p>
<p>Produce output in raw format. All potentially unsafe characters are hex-escaped (\x&lt;code&gt;).</p>
<p><b>-J</b>, <b>--json</b></p>
<p>Use JSON output format.</p>
<p><b>-R</b>, <b>--recursive</b></p>
<p>Recursively check all files in directories.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>ENVIRONMENT</h2>
<p><b>LIBSMARTCOLS_DEBUG</b>=all</p>
<p>enables libsmartcols debug output.</p>
<p><b>LIBSMARTCOLS_DEBUG_PADDING</b>=on</p>
<p>use visible padding characters.</p>
<p><b>LIBSMARTCOLS_JSON</b>=compact|lines</p>
<p>Controls JSON output format when using <b>--json</b>. Supported values are <b>compact</b> for JSON output with minimal whitespace, and <b>lines</b> for JSON Lines format (one JSON object per line). If unset or set to any other value, pretty-printed JSON is used.</p> <h2>AUTHORS</h2>
<p><i>Masatake YAMATO</i> &lt;yamato@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-mincore/">mincore</a></b>(2), <b><a href="/docs/linux/man/2-getpagesize/">getpagesize</a></b>(2), <b><a href="/docs/linux/man/1-getconf/">getconf</a></b>(1p) <b>cachestat</b>(2)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>fincore</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>

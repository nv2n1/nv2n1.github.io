---
title: "lsclocks(1)"
name: "lsclocks"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lsclocks/"
description: "lsclocks – display system clocks"
---

<p>lsclocks – display system clocks</p> <h2>SYNOPSIS</h2>
<pre><code>lsclocks [option]</code></pre><h2>DESCRIPTION</h2>
<p><b>lsclocks</b> is a simple command to display system clocks.</p>
<p>It allows to display information like current time and resolution of clocks. Different kinds of clocks are supported.</p>

<p>•POSIX clocks: <b>CLOCK_MONOTONIC</b>, <b>CLOCK_REALTIME</b>, <b>CLOCK_BOOTTIME</b>, etc.</p>

<p>•CPU clocks: <b><a href="/docs/linux/man/3-clock_getcpuclockid/">clock_getcpuclockid</a></b>(3).</p>

<p>•PTP clocks: <b>/dev/ptp0</b>.</p>

<p>•RTC clocks: <b>/dev/rtc0</b>.</p>

<p>•Auxiliary clocks: <b>CLOCK_AUX0</b>, <b>CLOCK_AUX1</b>, etc.</p> <h2>OPTIONS</h2>
<p><b>-J</b>, <b>--json</b></p>
<p>Use JSON output format.</p>
<p><b>-n</b>, <b>--noheadings</b></p>
<p>Don’t print headings.</p>
<p><b>-o</b>, <b>--output</b> <i>list</i></p>
<p>Specify which output columns to print. See the <b>OUTPUT COLUMNS</b> section for details of available columns.</p>
<p><b>--output-all</b></p>
<p>Output all columns.</p>
<p><b>-r</b>, <b>--raw</b></p>
<p>Use raw output format.</p>
<p><b>-t</b>, <b>--time</b> <i>clock</i></p>
<p>Show current time of one specific clock.</p>
<p><b>--no-discover-dynamic</b></p>
<p>Do not try to discover dynamic clocks.</p>
<p><b>-d</b>, <b>--dynamic-clock</b> <i>path</i></p>
<p>Also display specified dynamic clock. Can be specified multiple times.</p>
<p><b>--no-discover-rtc</b></p>
<p>Do not try to discover RTCs.</p>
<p><b>-x</b>, <b>--rtc</b> <i>path</i></p>
<p>Also display specified RTC. Can be specified multiple times.</p>
<p><b>-c</b>, <b>--cpu-clock</b> <i>pid</i></p>
<p>Also display CPU clock of specified process. Can be specified multiple times.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>ENVIRONMENT</h2>
<p>LSCLOCKS_COLUMNS=</p>
<p>Specifies a comma-separated list of output columns to print. All columns listed in <b>OUTPUT COLUMNS</b> can be used.</p>
<p><b>LIBSMARTCOLS_DEBUG</b>=all</p>
<p>enables libsmartcols debug output.</p>
<p><b>LIBSMARTCOLS_DEBUG_PADDING</b>=on</p>
<p>use visible padding characters.</p>
<p><b>LIBSMARTCOLS_JSON</b>=compact|lines</p>
<p>Controls JSON output format when using <b>--json</b>. Supported values are <b>compact</b> for JSON output with minimal whitespace, and <b>lines</b> for JSON Lines format (one JSON object per line). If unset or set to any other value, pretty-printed JSON is used.</p> <h2>OUTPUT COLUMNS</h2>
<p>Each column has a type. Types are surround by &lt; and &gt;.</p>
<p>TYPE &lt;string&gt;</p>
<p>Clock type.</p>
<p>ID &lt;number&gt;</p>
<p>Numeric clock ID.</p>
<p>CLOCK &lt;string&gt;</p>
<p>Name in the form <b>CLOCK_</b></p>
<p>NAME &lt;string&gt;</p>
<p>Shorter, easier to read name.</p>
<p>TIME &lt;number&gt;</p>
<p>Current clock timestamp as returned by <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2).</p>
<p>ISO_TIME &lt;string&gt;</p>
<p>ISO8601 formatted version of <b>TIME</b>.</p>
<p>RESOL_RAW &lt;number&gt;</p>
<p>Clock resolution as returned by <b><a href="/docs/linux/man/2-clock_getres/">clock_getres</a></b>(2).</p>
<p>RESOL &lt;number&gt;</p>
<p>Human readable version of <b>RESOL_RAW</b>.</p>
<p>REL_TIME &lt;string&gt;</p>
<p><b>TIME</b> time formatted as time range.</p>
<p>NS_OFFSET &lt;number&gt;</p>
<p>Offset of the current namespace to the parent namespace as read from <b>/proc/self/timens_offsets</b>.</p> <h2>AUTHORS</h2>
<p><i>Thomas Weißschuh</i> &lt;thomas@t-8ch.de&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clock_getres/">clock_getres</a></b>(2) <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>lsclocks</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>

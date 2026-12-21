---
title: "lsirq(1)"
name: "lsirq"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lsirq/"
description: "lsirq – utility to display kernel interrupt information"
---

<p>lsirq – utility to display kernel interrupt information</p> <h2>SYNOPSIS</h2>
<pre><code>lsirq [options]</code></pre><h2>DESCRIPTION</h2>
<p>Display kernel interrupt counter information.</p>
<p>The default output is subject to change. So whenever possible, you should avoid using default outputs in your scripts. Always explicitly define expected columns by using <b>--output</b>.</p> <h2>OPTIONS</h2>
<p><b>-n</b>, <b>--noheadings</b></p>
<p>Don’t print headings.</p>
<p><b>-i</b>, <b>--input</b> <i>file</i></p>
<p>Read data from <i>file</i> (Which was created by other tools, e.g. <b><a href="/docs/linux/man/1-sosreport/">sosreport</a></b>(1)).</p>
<p><b>-o</b>, <b>--output</b> <i>list</i></p>
<p>Specify which output columns to print. Use <b>--help</b> to get a list of all supported columns. The default list of columns may be extended if list is specified in the format <i>+list</i>.</p>
<p><b>-s</b>, <b>--sort</b> <i>column</i></p>
<p>Specify sort criteria by column name. See <b>--help</b> output to get column names.</p>
<p><b>-J</b>, <b>--json</b></p>
<p>Use JSON output format.</p>
<p><b>-P</b>, <b>--pairs</b></p>
<p>Produce output in the form of key=&quot;value&quot; pairs. All potentially unsafe characters are hex-escaped (\x&lt;code&gt;).</p>
<p><b>-S</b>, <b>--softirq</b></p>
<p>Show softirqs information.</p>
<p><b>-t</b>, <b>--threshold</b> <i>min</i></p>
<p>Only show IRQs with counters above the specified threshold. Human readable values are supported (e.g. 1.2K).</p>
<p><b>-C</b>, <b>--cpu-list</b> <i>list</i></p>
<p>Only show interrupt counters on the specified CPU list.</p>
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
<p><i>Zhenwei Pi</i> &lt;pizhenwei@bytedance.com&gt;, <i>Sami Kerola</i> &lt;kerolasa@iki.fi&gt;, <i>Karel Zak</i> &lt;kzak@redhat.com&gt;, <i>Robin Jarry</i> &lt;robin@jarry.cc&gt;</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>lsirq</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>

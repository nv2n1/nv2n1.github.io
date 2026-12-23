---

title: "uuidparse(1)"
name: "uuidparse"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uuidparse/"
description: "uuidparse – a utility to parse unique identifiers"
---

<p>uuidparse – a utility to parse unique identifiers</p> <h2>SYNOPSIS</h2>
<pre><code>uuidparse [options] uuid</code></pre><h2>DESCRIPTION</h2>
<p>This command will parse unique identifier inputs from either command line arguments or standard input. The inputs are white-space separated.</p> <h2>OUTPUT</h2> <h3>Variants</h3>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">NCS</td> <td style="vertical-align: top;">Network Computing System identifier. These were the original UUIDs.</td> </tr> <tr> <td style="vertical-align: top;">DCE</td> <td style="vertical-align: top;">The Open Software Foundation’s (OSF) Distributed Computing Environment UUIDs.</td> </tr> <tr> <td style="vertical-align: top;">Microsoft</td> <td style="vertical-align: top;">Microsoft Windows platform globally unique identifier (GUID).</td> </tr> <tr> <td style="vertical-align: top;">other</td> <td style="vertical-align: top;">Unknown variant. Usually invalid input data.</td> </tr>
</table>
 <h3>Types</h3>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">nil</td> <td style="vertical-align: top;">Special type for zero in type file.</td> </tr> <tr> <td style="vertical-align: top;">time-based</td> <td style="vertical-align: top;">The DCE time based.</td> </tr> <tr> <td style="vertical-align: top;">DCE</td> <td style="vertical-align: top;">The DCE time and MAC Address.</td> </tr> <tr> <td style="vertical-align: top;">name-based</td> <td style="vertical-align: top;">RFC 4122 md5sum hash.</td> </tr> <tr> <td style="vertical-align: top;">random</td> <td style="vertical-align: top;">RFC 4122 random.</td> </tr> <tr> <td style="vertical-align: top;">sha1-based</td> <td style="vertical-align: top;">RFC 4122 sha-1 hash.</td> </tr> <tr> <td style="vertical-align: top;">unknown</td> <td style="vertical-align: top;">Unknown type. Usually invalid input data.</td> </tr>
</table>
 <h2>OPTIONS</h2>
<p><b>-J</b>, <b>--json</b></p>
<p>Use JSON output format.</p>
<p><b>-n</b>, <b>--noheadings</b></p>
<p>Do not print a header line.</p>
<p><b>-o</b>, <b>--output</b></p>
<p>Specify which output columns to print. Use <b>--help</b> to get a list of all supported columns.</p>
<p><b>-r</b>, <b>--raw</b></p>
<p>Use the raw output format.</p>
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
<p><i>Sami Kerola</i> &lt;kerolasa@iki.fi&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-uuidgen/">uuidgen</a></b>(1), <b>libuuid</b>(3), <i>RFC 4122</i> &lt;https://tools.ietf.org/html/rfc4122&gt;</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>uuidparse</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>

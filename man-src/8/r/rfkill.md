---
title: "rfkill(8)"
name: "rfkill"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rfkill/"
description: "rfkill – tool for enabling and disabling wireless devices"
---

<p>rfkill – tool for enabling and disabling wireless devices</p> <h2>SYNOPSIS</h2>
<pre><code>rfkill [options] [command] [ID|type ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>rfkill</b> lists, enabling and disabling wireless devices.</p>
<p>The command &quot;list&quot; output format is deprecated and maintained for backward compatibility only. The new output format is the default when no command is specified or when the option <b>--output</b> is used.</p>
<p>The default output is subject to change. So whenever possible, you should avoid using default outputs in your scripts. Always explicitly define expected columns by using the <b>--output</b> option together with a columns list in environments where a stable output is required.</p> <h2>OPTIONS</h2>
<p><b>-J</b>, <b>--json</b></p>
<p>Use JSON output format.</p>
<p><b>-n</b>, <b>--noheadings</b></p>
<p>Do not print a header line.</p>
<p><b>-o</b>, <b>--output</b></p>
<p>Specify which output columns to print. Use <b>--help</b> to get a list of available columns.</p>
<p><b>--output-all</b></p>
<p>Output all available columns.</p>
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
<p>Controls JSON output format when using <b>--json</b>. Supported values are <b>compact</b> for JSON output with minimal whitespace, and <b>lines</b> for JSON Lines format (one JSON object per line). If unset or set to any other value, pretty-printed JSON is used.</p> <h2>COMMANDS</h2>
<p><b>help</b></p>
<p>Display help text and exit.</p>
<p><b>event</b></p>
<p>Listen for rfkill events and display them on stdout.</p>
<p><b>list</b> [<i>id</i>|<i>type</i> ...]</p>
<p>List the current state of all available devices. The command output format is deprecated, see the <b>DESCRIPTION</b> section. It is a good idea to check with <b>list</b> command <i>id</i> or <i>type</i> scope is appropriate before setting <b>block</b> or <b>unblock</b>. Special <i>all</i> type string will match everything. Use of multiple <i>ID</i> or <i>type</i> arguments is supported. Possible types are all, {wlan | wifi}, bluetooth, {uwb | ultrawideband}, wimax, wwan, gps, fm, nfc.</p>
<p><b>block</b> <i>id</i>|<i>type</i> [...]</p>
<p>Disable the corresponding device.</p>
<p><b>unblock</b> <i>id</i>|<i>type</i> [...]</p>
<p>Enable the corresponding device. If the device is hard-blocked, for example via a hardware switch, it will remain unavailable though it is now soft-unblocked.</p>
<p><b>toggle</b> <i>id</i>|<i>type</i> [...]</p>
<p>Enable or disable the corresponding device.</p> <h2>EXAMPLE</h2> <pre>  rfkill --output ID,TYPE
  rfkill block all
  rfkill unblock wlan
  rfkill block bluetooth uwb wimax wwan gps fm nfc</pre> <h2>AUTHORS</h2>
<p><b>rfkill</b> was originally written by <i>Johannes Berg</i> &lt;johannes@sipsolutions.net&gt; and <i>Marcel Holtmann</i> &lt;marcel@holtmann.org&gt;. The code has been later modified by <i>Sami Kerola</i> &lt;kerolasa@iki.fi&gt; and <i>Karel Zak</i> &lt;kzak@redhat.com&gt; for the util-linux project.</p>
<p>This manual page was written by <i>Darren Salt</i> &lt;linux@youmustbejoking.demon.co.uk&gt; for the Debian project (and may be used by others).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-powertop/">powertop</a></b>(8), <b><a href="/docs/linux/man/8-systemd-rfkill/">systemd-rfkill</a></b>(8), <i>Linux kernel documentation</i> &lt;https://docs.kernel.org/driver-api/rfkill.html&gt;</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>rfkill</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>

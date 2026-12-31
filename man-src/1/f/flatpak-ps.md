---

title: "flatpak-ps(1)"
name: "flatpak-ps"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-ps/"
description: "flatpak-ps – Enumerate running instances"
---

<p>flatpak-ps – Enumerate running instances</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak ps [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>Lists useful information about running Flatpak instances.</p>
<p>To see full details of a running instance, you can open the file /run/user/$UID/.flatpak/$INSTANCE/info, where <i>$INSTANCE</i> is the instance ID reported by flatpak ps.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p>
<p><b>--columns=FIELD,...</b></p>
<p>Specify what information to show about each instance. You can list multiple fields, or use this option multiple times.</p><p>Append :s[tart], :m[iddle], :e[nd] or :f[ull] to column names to change ellipsization.</p> <h2>FIELDS</h2>
<p>The following fields are understood by the <b>--columns</b> option:</p>
<p>instance</p>
<p>Show the instance ID</p>
<p>application</p>
<p>Show the application ID</p>
<p>arch</p>
<p>Show the architecture</p>
<p>branch</p>
<p>Show the application branch</p>
<p>commit</p>
<p>Show the application commit</p>
<p>runtime</p>
<p>Show the runtime ID</p>
<p>runtime-branch</p>
<p>Show the runtime branch</p>
<p>runtime-commit</p>
<p>Show the runtime commit</p>
<p>pid</p>
<p>Show the PID of the wrapper process</p>
<p>child-pid</p>
<p>Show the PID of the sandbox process</p>
<p>active</p>
<p>Show whether the app is active (i.e. has an active window)</p>
<p>background</p>
<p>Show whether the app is in the background (with no open windows)</p>
<p>all</p>
<p>Show all columns</p>
<p>help</p>
<p>Show the list of available columns</p>
<p>Note that field names can be abbreviated to a unique prefix.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak ps --columns=application,pid,runtime,runtime-branch</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-run/">flatpak-run</a></b>(1)</p>

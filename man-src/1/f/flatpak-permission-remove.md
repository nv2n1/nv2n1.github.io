---

title: "flatpak-permission-remove(1)"
name: "flatpak-permission-remove"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-permission-remove/"
description: "flatpak-permission-remove – Remove permissions"
---

<p>flatpak-permission-remove – Remove permissions</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak permission-remove [OPTION...] TABLE ID [APP_ID]</code></pre><h2>DESCRIPTION</h2>
<p>Removes an entry for the object with id ID to the permission store table TABLE. The ID must be in a suitable format for the table. If APP_ID is specified, only the entry for that application is removed.</p>
<p>The permission store is used by portals. Each portal generally has its own table in the permission store, and the format of the table entries is specific to each portal.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-permissions/">flatpak-permissions</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-permission-show/">flatpak-permission-show</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-permission-reset/">flatpak-permission-reset</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-permission-set/">flatpak-permission-set</a></b>(1)</p>

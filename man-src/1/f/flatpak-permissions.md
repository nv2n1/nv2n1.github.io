---

title: "flatpak-permissions(1)"
name: "flatpak-permissions"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-permissions/"
description: "flatpak-permissions – List permissions"
---

<p>flatpak-permissions – List permissions</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak permissions [OPTION...] [TABLE] [ID]</code></pre><h2>DESCRIPTION</h2>
<p>Lists dynamic permissions which are stored in the Flatpak permission store.</p>
<p>When called without arguments, lists all the entries in all permission store tables. When called with one argument, lists all the entries in the named table. When called with two arguments, lists the entry in the named table for the given object ID.</p>
<p>The permission store is used by portals. Each portal generally has its own table in the permission store, and the format of the table entries is specific to each portal.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-permission-show/">flatpak-permission-show</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-permission-remove/">flatpak-permission-remove</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-permission-reset/">flatpak-permission-reset</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-permission-set/">flatpak-permission-set</a></b>(1)</p>

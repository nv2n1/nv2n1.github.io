---

title: "flatpak-permission-reset(1)"
name: "flatpak-permission-reset"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-permission-reset/"
description: "flatpak-permission-reset – Reset permissions"
---

<p>flatpak-permission-reset – Reset permissions</p> <h2>SYNOPSIS</h2>
<p>flatpak permission-reset [OPTION...] APP_ID</p><p>flatpak permission-reset [OPTION...] --all</p><h2>DESCRIPTION</h2>
<p>Removes all permissions for the given app from the Flatpak permission store.</p>
<p>The permission store is used by portals. Each portal generally has its own table in the permission store, and the format of the table entries is specific to each portal.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--all</b></p>
<p>Remove permissions for all applications.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-permissions/">flatpak-permissions</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-permission-show/">flatpak-permission-show</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-permission-remove/">flatpak-permission-remove</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-permission-set/">flatpak-permission-set</a></b>(1)</p>

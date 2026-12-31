---

title: "flatpak-permission-set(1)"
name: "flatpak-permission-set"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-permission-set/"
description: "flatpak-permission-set – Set permissions"
---

<p>flatpak-permission-set – Set permissions</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak permission-set [OPTION...] TABLE ID APP_ID [PERMISSION...]</code></pre><h2>DESCRIPTION</h2>
<p>Set the permissions for an application in an entry in the permission store. The entry is identified by TABLE and ID, the application is identified by APP_ID. The PERMISSION strings must be in a format suitable for the table.</p>
<p>The permission store is used by portals. Each portal generally has its own table in the permission store, and the format of the table entries is specific to each portal.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>--data=DATA</b></p>
<p>Associate DATA with the entry. The data must be a serialized GVariant.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak permission-set --data &quot;{'always-ask':&lt;true&gt;}&quot; desktop-used-apps text/plain org.mozilla.Firefox org.gnome.gedit 0 3</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-permissions/">flatpak-permissions</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-permission-remove/">flatpak-permission-remove</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-permission-reset/">flatpak-permission-reset</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-permission-show/">flatpak-permission-show</a></b>(1)</p>

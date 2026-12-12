---

title: "flatpak-remote-list(1)"
name: "flatpak-remote-list"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-remote-list/"
description: "flatpak-remote-list – List remote repositories"
---

<p> flatpak-remote-list &#8211; List remote repositories </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>flatpak remote-list</code> [OPTION&#8230;]</dt></dl>
<h2>DESCRIPTION</h2>
<dd>Lists the known remote repositories, in priority order. </dd>
<p> By default, both per-user and system-wide installations are shown. Use the &#8211;user, &#8211;system or &#8211;installation options to change this.</p>
<h2>OPTIONS</h2>
<p> The following options are understood: </p>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Show help options and exit.</dd></dl>
<p> <code>--user</code></p>
<dl>
<dd> Show the per-user configuration.</dd></dl>
<p> <code>--system</code></p>
<dl>
<dd> Show the default system-wide configuration.</dd></dl>
<p> <code>--installation=NAME</code></p>
<dl>
<dd> Show a system-wide installation by NAME among those defined in /etc/flatpak/installations.d. Using &#8211;installation=default is equivalent to using &#8211;system.</dd></dl>
<p> <code>-d</code>, <code>--show-details</code></p>
<dl>
<dd> Show more information each repository in addition to the name.</dd></dl>
<p> <code>--show-disabled</code></p>
<dl>
<dd> Show disabled repos.</dd></dl>
<p> <code>-v</code>, <code>--verbose</code></p>
<dl>
<dd> Print debug information during command processing.</dd></dl>
<p> <code>--ostree-verbose</code></p>
<dl>
<dd> Print OSTree debug information during command processing.</dd></dl>
<p> <code>--version</code></p>
<dl>
<dd> Print version information and exit.</dd></dl>
<h2>EXAMPLES</h2>
<p> <code>$ flatpak remote-list --user --show-details</code> </p>
<dl>
<dd>
<pre>
testrepo        Test Repository  <a rel="nofollow" href="http://209.132.179.91/repo/">http://209.132.179.91/repo/</a> no-gpg-verify
</pre>
</dd></dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-flatpak/">flatpak</a></code>(1), <code>flatpak-add-remote</code>(1), <code>flatpak-delete-remote</code>(1) </p>

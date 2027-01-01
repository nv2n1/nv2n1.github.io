---
title: "goa-daemon(8)"
name: "goa-daemon"
section: "8"
letter: "g"
url: "/docs/linux/man/8-goa-daemon/"
description: "goa-daemon – GNOME Online Accounts Daemon"
---

<p>goa-daemon – GNOME Online Accounts Daemon</p> <h2>SYNOPSIS</h2>
<pre><code>goa-daemon [--help] [--replace] [--version]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>goa-daemon</b> program provides the <i>org.gnome.OnlineAccounts</i> name on the session message bus. Users or administrators should never need to start this daemon as it will be automatically started by <b><a href="/docs/linux/man/1-dbus-daemon/">dbus-daemon</a></b>(1) whenever an application sends a D-Bus message to the <i>org.gnome.OnlineAccounts</i> name on the session bus.</p> <h2>CONFIGURATION FILE</h2>
<p>The <b>goa-daemon</b> program stores configuration in the $XDG_CONFIG_HOME/goa-1.0/accounts.conf (typically ~/.config/goa-1.0/accounts.conf) file. The format of this file is private and 3rd party programs or libraries should never read it. This file does not contain any passwords or secrets.</p>
<p>See the <b>XDG Base Directory Specification</b>[1] for more information about $XDG_CONFIG_HOME.</p> <h2>SECRETS</h2>
<p>The <b>goa-daemon</b> program stores secrets (such as OAuth tokens) in <b>GNOME Keyring</b>[2]. The format of the stored secrets is private and 3rd party programs or libraries should never read, modify or delete these secrets.</p> <h2>OPTIONS</h2>
<p><b>--replace</b></p>
<p>Replace existing instance.</p>
<p><b>--version</b></p>
<p>Show program version.</p>
<p><b>--help</b></p>
<p>Show help options.</p> <h2>AUTHOR</h2>
<p>Written by David Zeuthen &lt;zeuthen@gmail.com&gt; with a lot of help from many others.</p> <h2>BUGS</h2>
<p>Please send bug reports to either the distribution bug tracker or the upstream bug tracker at <b>https://gitlab.gnome.org/GNOME/gnome-online-accounts/issues</b>. There are some debugging tips at <b>https://wiki.gnome.org/Projects/GnomeOnlineAccounts/Debugging</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dbus-daemon/">dbus-daemon</a></b>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>XDG Base Directory Specification</dd>
</dl>
<p>http://standards.freedesktop.org/basedir-spec/basedir-spec-latest.html</p>
<dl> 
<dt> 2.</dt> 
<dd>GNOME Keyring</dd>
</dl>
<p>https://wiki.gnome.org/Projects/GnomeKeyring</p>

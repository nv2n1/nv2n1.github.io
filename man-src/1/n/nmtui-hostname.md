---

title: "nmtui-hostname(1)"
name: "nmtui-hostname"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nmtui-hostname/"
description: "nmtui – Text User Interface for controlling NetworkManager"
---

<p>nmtui – Text User Interface for controlling NetworkManager</p> <h2>SYNOPSIS</h2>
<p>nmtui-edit | nmtui edit {name | id}</p><p>nmtui-connect | nmtui connect {name | uuid | device | SSID}</p><p>nmtui-hostname | nmtui hostname</p><h2>DESCRIPTION</h2>
<p><b>nmtui</b> is a curses‐based TUI application for interacting with NetworkManager. When starting <b>nmtui</b>, the user is prompted to choose the activity to perform unless it was specified as the first argument.</p>
<p>The supported activities are:</p>
<p><b>edit</b></p>
<p>Show a connection editor that supports adding, modifying, viewing and deleting connections. It provides similar functionality as <b>nm-connection-editor</b>.</p><p>For Wi-Fi connections, the <b>Share QR...</b> button displays a QR code that encodes the network credentials, so they can be scanned to join the network from another device. When the password is available, it is shown alongside the code; when it cannot be read (for example, due to insufficient privileges), a warning is shown instead.</p> <p><b>connect</b></p>
<p>Show a list of available connections, with the option to activate or deactivate them. It provides similar functionality as <b>nm-applet</b>.</p>
<p><b>hostname</b></p>
<p>Set the system hostname.</p>
<p>Corresponding to above activities, <b>nmtui</b> also comes with binaries named <b>nmtui-edit</b>, <b>nmtui-connect</b>, and <b>nmtui-hostname</b> to skip the selection of the activities.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nmcli/">nmcli</a></b>(1), <b><a href="/docs/linux/man/1-nm-applet/">nm-applet</a></b>(1), <b><a href="/docs/linux/man/1-nm-connection-editor/">nm-connection-editor</a></b>(1), <b><a href="/docs/linux/man/8-networkmanager/">NetworkManager</a></b>(8).</p>

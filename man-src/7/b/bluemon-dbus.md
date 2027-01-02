---
title: "bluemon-dbus(7)"
name: "bluemon-dbus"
section: "7"
letter: "b"
url: "/docs/linux/man/7-bluemon-dbus/"
description: "bluemon – DBUS interface to bluemon(1)"
---

<p>bluemon – DBUS interface to bluemon(1)</p> <h2>DESCRIPTION</h2>
<p>This manual page documents briefly the DBUS interface to bluemon(1)</p> <h2>INTERFACE</h2>
<p>Bluemon exposes 2 signals and 1 method. The bluemon process is registered on the system bus as <b>cx.ath.matthew.bluemon.server</b>. The exposed object is <b>/cx/ath/matthew/bluemon/Bluemon</b> and the exposed interface is <b>cx.ath.matthew.bluemon.Bluemon</b>. The signal interface is <b>cx.ath.matthew.bluemon.ProximitySignal</b> and have the names <b>Connect</b> and <b>Disconnect</b> which both have 1 parameter, which is the string representation of the bluetooth device ID which has been connected or disconnected. The method has the signature <b>Status(IN STRING address, OUT STRING address,</b> <b>OUT BOOLEAN status, OUT UINT32 level)</b>. The in parameter may be blank in which case the first connected device will be returned. If status is true (device is connected) then the address and level will correspond to the device address and the reported link quality. Otherwise they will set to the address asked for and -1 respectively.</p>

<p>This information is also available as an XML protocol description in /usr/share/doc/bluemon/bluemon-dbus.xml</p>
 <h2>SEE ALSO</h2>
<p>bluemon (1), bluemon-client(1), bluemon-query(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Matthew Johnson &lt;debian@matthew.ath.cx&gt; for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>

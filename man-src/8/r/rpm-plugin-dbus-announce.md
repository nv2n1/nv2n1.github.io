---
title: "rpm-plugin-dbus-announce(8)"
name: "rpm-plugin-dbus-announce"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rpm-plugin-dbus-announce/"
description: "rpm-plugin-dbus-announce – D-Bus plugin for the RPM Package Manager"
---

<p>rpm-plugin-dbus-announce – D-Bus plugin for the RPM Package Manager</p> <h2>DESCRIPTION</h2>
<p>The plugin writes basic information about rpm transactions to the system D-Bus - like packages installed or removed. Other programs can subscribe to the signals to be notified of the packages on the system change.</p> <h2>D-BUS SIGNALS</h2>
<p>Sends <b>StartTransaction</b>, <b>EndTransaction</b>, <b>StartTransactionDetails</b> and <b>EndTransactionDetails</b> messages from the <b>/org/rpm/Transaction</b> object with the <b>org.rpm.Transaction</b> interface.</p>
<p>The first two signals pass the DB cookie as a string and the transaction id as an unsigned 32 bit integer.</p>
<p>The second two signals, those &quot;details&quot;, also pass the DB cookie as a string and the transaction id as an unsigned 32 bit integer and then in addition an array of strings containing space-separated string of values describing the operation and the package NEVRA which are part of the transaction. The last argument is a signed integer with the transaction result.</p>
<p>The package operation can be one of &quot;added&quot;, &quot;removed&quot;, &quot;rpmdb&quot; or &quot;restored&quot; (quotes for clarity only).</p> <h2>CONFIGURATION</h2>
<p>There are currently no options for this plugin in particular. See <b>rpm-plugins</b>(8) on how to control plugins in general.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dbus-monitor/">dbus-monitor</a></b>(1), <b>rpm-plugins</b>(8)</p>

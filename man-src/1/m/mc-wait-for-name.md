---

title: "mc-wait-for-name(1)"
name: "mc-wait-for-name"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mc-wait-for-name/"
description: "mc-wait-for-name – run until a D-Bus name appears on the session bus"
---

<p>mc-wait-for-name – run until a D-Bus name appears on the session bus</p> <h2>SYNOPSIS</h2>
<p>mc-wait-for-name WELL-KNOWN-NAME</p><pre><code>[D-BUS Service]
Name=org.freedesktop.Telepathy.Client.Something
Exec=/usr/bin/mc-wait-for-name org.freedesktop.Telepathy.Client.Something</code></pre><h2>DESCRIPTION</h2>
<p><b>mc-wait-for-name</b> runs until a bus name appears, then exits successfully. This can be used as a service-activation helper for a bus name that is not directly activatable, but will be provided automatically (after a while) by the desktop session.</p> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>The bus name eventually appeared.</dd> 
<dt>64 (EX_USAGE)</dt> 
<dd>Invocation error (too many or too few arguments, or the bus name given was not a syntactically valid well-known bus name).</dd> 
<dt>69 (EX_UNAVAILABLE)</dt> 
<dd>mc-wait-for-name was unable to connect to the session bus.</dd> 
<dt>75 (EX_TEMPFAIL)</dt> 
<dd>The name did not appear within a reasonable time.</dd>
</dl> <h2>OPTIONS</h2>
<p>There are no additional command-line options.</p> <h2>BUGS</h2>
<p>The &quot;reasonable time&quot; to wait is currently hard-coded.</p>

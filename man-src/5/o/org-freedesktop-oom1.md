---
title: "org.freedesktop.oom1(5)"
name: "org-freedesktop-oom1"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-freedesktop-oom1/"
description: "org.freedesktop.oom1 – The D-Bus interface of systemd-oomd"
---

<p>org.freedesktop.oom1 – The D-Bus interface of systemd-oomd</p> <h2>INTRODUCTION</h2>
<p><b>systemd-oomd.service</b>(8) is a system service which implements a userspace out-of-memory (OOM) killer. This page describes the D-Bus interface.</p> <h2>THE MANAGER OBJECT</h2>
<p>The service exposes the following interfaces on the Manager object on the bus:</p>
 <pre>node /org/freedesktop/oom1 {
  interface org.freedesktop.oom1.Manager {
    methods:
      DumpByFileDescriptor(out h fd);
    signals:
      Killed(s cgroup,
             s reason);
  };
  interface org.freedesktop.DBus.Peer { ... };
  interface org.freedesktop.DBus.Introspectable { ... };
  interface org.freedesktop.DBus.Properties { ... };
};</pre> 

 <h3>Methods</h3>
<p><b>Killed()</b> signal is sent when any cgroup is killed by oomd.</p>
<p>Note that more reasons will be added in the future, and the table below will be expanded accordingly.</p>
<p><b>Table 1. Killing reasons</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Reason</b></td> <td><b>Description</b></td> </tr> <tr> <td>memory-used</td> <td>Application took too much memory and swap.</td> </tr> <tr> <td>memory-pressure</td> <td>Application took enough memory and swap to cause sufficient slowdown of other applications.</td> </tr>
</table>
 <h2>VERSIONING</h2>
<p>These D-Bus interfaces follow <br/> <b>the usual interface versioning guidelines</b>[1].</p> <h2>HISTORY</h2> <h3>The Manager Object</h3>
<p><b>Killed()</b> was added in version 252.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd-oomd.service</b>(8), <b>oomctl</b>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>the usual interface versioning guidelines</dd>
</dl>
<p>https://0pointer.de/blog/projects/versioning-dbus.html</p>

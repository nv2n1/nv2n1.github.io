---
title: "systemd-xdg-autostart-generator(8)"
name: "systemd-xdg-autostart-generator"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-xdg-autostart-generator/"
description: "systemd-xdg-autostart-generator – User unit generator for XDG autostart files"
---

<p>systemd-xdg-autostart-generator – User unit generator for XDG autostart files</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/systemd/user-generators/systemd-xdg-autostart-generator</code></pre><h2>DESCRIPTION</h2>
<p>systemd-xdg-autostart-generator is a generator that creates .service units for <b>XDG autostart</b>[1] files. This permits desktop environments to delegate startup of these applications to <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) .</p>
<p>Units created by systemd-xdg-autostart-generator can be started by the desktop environment using &quot;xdg-desktop-autostart.target&quot;. See <b>systemd.special</b>(7) for more details.</p>
<p>XDG autostart may be conditionalized using both standardized and non-standardized keys. In order to handle these, the generator may create one or more <i>ExecCondition=</i> entries. For non-standardized keys, well-known helper binaries provided by Desktop Environments are used. All external helpers <i>must</i> detect their corresponding desktop environment and <i>must</i> return success when run in a different environment. This is important as all <i>ExecCondition=</i> directives must succeed for an application to be started.</p>
<p><b>Table 1.  Special XDG desktop file entries that are processed</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Entry</b></td> <td><b>Handling</b></td> </tr> <tr> <td><i>Hidden=</i>, <i>X-systemd-skip=</i></td> <td>No service will be generated if set to true</td> </tr> <tr> <td><i>OnlyShowIn=</i>, <i>NotShowIn=</i></td> <td><i>ExecCondition=</i> using systemd-xdg-autostart-condition</td> </tr> <tr> <td><i>TryExec=</i></td> <td>No service will be generated if the binary does not exist or cannot be executed</td> </tr> <tr> <td><i>AutostartCondition=</i> (GNOME extension)</td> <td><i>ExecCondition=</i> using gnome-systemd-autostart-condition</td> </tr> <tr> <td><i>X-GNOME-Autostart-Phase=</i></td> <td>No service will be generated if set to any value</td> </tr> <tr> <td><i>X-KDE-autostart-condition=</i></td> <td><i>ExecCondition=</i> using kde-systemd-start-condition</td> </tr>
</table>

<p>systemd-xdg-autostart-generator <br/> implements <b>systemd.generator</b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd.service</b>(5), <b>systemd.target</b>(5)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>XDG autostart</dd>
</dl>
<p>https://specifications.freedesktop.org/autostart-spec/autostart-spec-latest.html</p>

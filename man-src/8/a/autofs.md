---
title: "autofs(8)"
name: "autofs"
section: "8"
letter: "a"
url: "/docs/linux/man/8-autofs/"
description: "autofs – Service control for the automounter"
---

<p>autofs – Service control for the automounter</p> <h2>SYNOPSIS</h2>
<p>If a SysV init script system is being used: /etc/init.d/autofs start|stop|restart|reload|status</p><p>or if the systemd init system is being used: systemctl start|stop|restart|reload|status autofs.service</p><h2>DESCRIPTION</h2>
<p><b>autofs</b> controls the operation of the <b><a href="/docs/linux/man/8-automount/">automount</a></b>(8) daemon(s) running on the Linux system. Usually <b>autofs</b> is invoked at system boot time with the <i>start</i> parameter and at shutdown time with the <i>stop</i> parameter. Service control actions can also be manually invoked by the system administrator to shut down, restart, reload or obtain service status.</p> <h2>OPERATION</h2>
<p><b>autofs</b> will consult a configuration file <i>/etc/auto.master</i> (see <b><a href="/docs/linux/man/5-auto-master/">auto.master</a></b>(5)) by default to find mount points on the system. For each of those mount points <b><a href="/docs/linux/man/8-automount/">automount</a></b>(8) will mount and start a thread, with the appropriate parameters, to manage the mount point.</p>
<p><b>/etc/init.d/autofs reload</b> or <b>systemctl autofs.service reload</b> will check the current auto.master map against the current automount managed mounts. It will terminate those daemons or threads (depending on <b>autofs</b> version) whose entries have been removed, re-read the automount maps for entries that have changed and start new daemons or threads for entries that have been added.</p>
<p>If an indirect map is modified then the change will become effective immediately. If an indirect map uses the <b>browse</b> option, the master map contains direct mount maps or the <i>auto.master</i> map is modified then the <b>autofs</b> service control reload action must be rerun to activate the changes.</p>
<p>However, if a map entry has offsets and is currently in use the offset mounts cannot be updated due to potential mount dependencies. In this case the map entry offsets will not be updated until after the map entry has expired.</p>
<p><b>/etc/init.d/autofs status</b> or <b>systemctl status autofs.service</b> will display the status of, <b><a href="/docs/linux/man/8-automount/">automount</a></b>(8), running or not. When using the systemd init system the status output includes somewhat more information related to the service status.</p>
<p><b><a href="/docs/linux/man/1-systemctl/">systemctl</a>(1)</b> has more functions than the actions mentioned here, see <b><a href="/docs/linux/man/1-systemctl/">systemctl</a>(1)</b> for more information.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-automount/">automount</a></b>(8), <b><a href="/docs/linux/man/5-autofs/">autofs</a></b>(5), <b><a href="/docs/linux/man/5-autofs-conf/">autofs.conf</a></b>(5), <b><a href="/docs/linux/man/5-auto-master/">auto.master</a></b>(5), <b><a href="/docs/linux/man/5-autofs_ldap_auth-conf/">autofs_ldap_auth.conf</a></b>(5), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a>(1).</b></p> <h2>AUTHOR</h2>
<p>This manual page was written by Christoph Lameter &lt;chris@waterf.org&gt;, for the Debian GNU/Linux system. Edited by H. Peter Anvin &lt;hpa@transmeta.com&gt; and Ian Kent &lt;raven@themaw.net&gt;.</p>

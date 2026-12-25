---
title: "udev.conf.d(5)"
name: "udev-conf-d"
section: "5"
letter: "u"
url: "/docs/linux/man/5-udev-conf-d/"
description: "udev.conf, udev.conf.d – Configuration for device event managing daemon"
---

<p>udev.conf, udev.conf.d – Configuration for device event managing daemon</p> <h2>SYNOPSIS</h2>
<p>/etc/udev/udev.conf</p><p>/run/udev/udev.conf</p><p>/usr/local/lib/udev/udev.conf</p><p>/usr/lib/udev/udev.conf</p><p>/etc/udev/udev.conf.d/*.conf</p><p>/run/udev/udev.conf.d/*.conf</p><p>/usr/local/lib/udev/udev.conf.d/*.conf</p><p>/usr/lib/udev/udev.conf.d/*.conf</p><h2>DESCRIPTION</h2>
<p>These files contain configuration options for <b><a href="/docs/linux/man/8-systemd-udevd/">systemd-udevd</a></b>(8). The syntax of these files is very simple: a list of assignments, one per line. All empty lines or lines beginning with &quot;#&quot; are ignored.</p>
<p>The following options can be set:</p>
<p><i>udev_log=</i></p>
<p>The log level. Valid values are the numerical syslog priorities or their textual representations: <b>err</b>, <b>info</b> and <b>debug</b>.</p>
<p><br/>
<b>Note</b>
<br/>
This option is also honored by <b><a href="/docs/linux/man/8-udevadm/">udevadm</a></b>(8).</p>
<p>Added in version 216.</p>
<p><i>children_max=</i></p>
<p>An integer. The maximum number of events executed in parallel. When unspecified or 0 is specified, the maximum is determined based on the system resources.</p><p>This is the same as the <b>--children-max=</b> option.</p>
<p>Added in version 240.</p> <p><i>exec_delay=</i></p>
<p>An integer. Delay the execution of each <i>RUN{</i><i></i><i>program</i><i>}</i> parameter by the given number of seconds. This option might be useful when debugging system crashes during coldplug caused by loading non-working kernel modules.</p><p>This is the same as the <b>--exec-delay=</b> option.</p>
<p>Added in version 240.</p> <p><i>event_timeout=</i></p>
<p>An integer. The number of seconds to wait for events to finish. After this time, the event will be terminated. The default is 180 seconds.</p><p>This is the same as the <b>--event-timeout=</b> option.</p>
<p>Added in version 240.</p> <p><i>resolve_names=</i></p>
<p>Specifies when systemd-udevd should resolve names of users and groups. When set to <b>early</b> (the default), names will be resolved when the rules are parsed. When set to <b>late</b>, names will be resolved for every event. When set to <b>never</b>, names will never be resolved and all devices will be owned by root.</p><p>This is the same as the <b>--resolve-names=</b> option.</p>
<p>Added in version 240.</p> <p><i>timeout_signal=</i></p>
<p>Specifies a signal that systemd-udevd will send on worker timeouts. Note that both workers and spawned processes will be killed using this signal. Defaults to <b>SIGKILL</b>.</p><p>Added in version 246.</p> <p>In addition, systemd-udevd can be configured by command line options and the kernel command line (see <b><a href="/docs/linux/man/8-systemd-udevd/">systemd-udevd</a></b>(8)).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-systemd-udevd/">systemd-udevd</a></b>(8), <b><a href="/docs/linux/man/7-udev/">udev</a></b>(7), <b><a href="/docs/linux/man/8-udevadm/">udevadm</a></b>(8)</p>

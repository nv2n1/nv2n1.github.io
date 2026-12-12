---
title: "lvmconf(8)"
name: "lvmconf"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lvmconf/"
description: "lvmconf — LVM configuration modifier"
---

<p>lvmconf &#8212; LVM configuration modifier</p>
<h2>Synopsis</h2>
<p><code>lvmconf</code> [<code>--disable-cluster</code>] [<code>--enable-cluster</code>] [<code>--enable-halvm</code>] [<code>--disable-halvm</code>] [<code>--file</code> &lt;<i>configfile</i>&gt;] [<code>--lockinglib</code> &lt;<i>lib</i>&gt;] [<code>--lockinglibdir</code> &lt;<i>dir</i>&gt;] [<code>--services</code>] [<code>--mirrorservice</code>] [<code>--startstopservices</code>] </p>
<h2>Description</h2>
<p>lvmconf is a script that modifies the locking configuration in an lvm configuration file. See <code><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></code>(5). In addition to that, it can also set Systemd or SysV services according to changes in the lvm configuration if needed. </p>
<h2>Options</h2>
<dl>
<dt><code>--disable-cluster</code></dt>
<dd>Set <code>locking_type</code> to the default non-clustered type. Also reset lvmetad use to its default.</dd>
<dt><code>--enable-cluster</code></dt>
<dd>Set <code>locking_type</code> to the default clustered type on this system. Also disable lvmetad use as it is not yet supported in clustered environment.</dd>
<dt><code>--disable-halvm</code></dt>
<dd>Set <code>locking_type</code> to the default non-clustered type. Also reset lvmetad use to its default.</dd>
<dt><code>--enable-halvm</code></dt>
<dd>Set <code>locking_type</code> suitable for HA LVM use. Also disable lvmetad use as it is not yet supported in HA LVM environment.</dd>
<dt><code>--file</code> &lt;<i>configfile</i>&gt;</dt>
<dd>Apply the changes to <i>configfile</i> instead of the default <i>/etc/lvm/lvm.conf</i>.</dd>
<dt><code>--lockinglib</code> &lt;<i>lib</i>&gt;</dt>
<dd>Set external <code>locking_library</code> locking library to load if an external locking type is used.</dd>
<dt><code>--lockinglibdir</code> &lt;<i>dir</i>&gt;</dt>
<dt><code>--services</code></dt>
<dd>In addition to setting the lvm configuration, also enable or disable related Systemd or SysV clvmd and lvmetad services. This script does not configure services provided by cluster resource agents.</dd>
<dt><code>--mirrorservice</code></dt>
<dd>Also enable or disable optional cmirrord service when handling services (applicable only with &#8211;services).</dd>
<dt><code>--startstopservices</code></dt>
<dd>In addition to enabling or disabling related services, start or stop them immediately (applicable only with &#8211;services).</dd></dl>
<h2>Files</h2>
<p><i>/etc/lvm/lvm.conf</i></p>
<h2>See Also</h2>
<p><code><a href="/docs/linux/man/8-lvm/">lvm</a></code>(8), <code><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></code>(5) </p>

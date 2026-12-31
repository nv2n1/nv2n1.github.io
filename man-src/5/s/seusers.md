---
title: "seusers(5)"
name: "seusers"
section: "5"
letter: "s"
url: "/docs/linux/man/5-seusers/"
description: "seusers – The SELinux GNU/Linux user to SELinux user mapping configuration file"
---

<p>seusers – The SELinux GNU/Linux user to SELinux user mapping configuration file</p> <h2>DESCRIPTION</h2>
<p>The <i>seusers</i> file contains a list GNU/Linux user to SELinux user mapping for use by SELinux-aware login applications such as <b><a href="/docs/linux/man/8-pam/">PAM</a></b>(8).</p>
<p><b><a href="/docs/linux/man/3-selinux_usersconf_path/">selinux_usersconf_path</a></b>(3) will return the active policy path to this file. The default SELinux users mapping file is located at:</p>
<p><i>/etc/selinux/{SELINUXTYPE}/seusers</i></p>
<p>Where <i>{SELINUXTYPE}</i> is the entry from the selinux configuration file <i>config</i> (see <b><a href="/docs/linux/man/5-selinux_config/">selinux_config</a></b>(5)).</p>
<p><b><a href="/docs/linux/man/3-getseuserbyname/">getseuserbyname</a></b>(3) reads this file to map a GNU/Linux user or group to an SELinux user. </p> <h2>FILE FORMAT</h2>
<p>Each line of the <i>seusers</i> configuration file consists of the following:</p>

<p>[<b>%</b><i>group_id</i>]|[<i>user_id</i>]<b>:</b><i>seuser_id</i>[<b>:</b><i>range</i>]</p>
<p>Where:</p>
<p><i>group_id</i>|<i>user_id</i></p><p>The GNU/Linux user id, or if preceded by the percentage (<b>%</b>) symbol, then a GNU/Linux group id.
<br/>
An optional entry set to <b>__default__</b> can be provided as a fall back if required.</p><p><i>seuser_id</i></p><p>The SELinux user identity.</p><p><i>range</i></p><p>The optional level or range for an MLS/MCS policy.</p> <h2>EXAMPLE</h2>
<p># ./seusers <br/> system_u:system_u:s0-s15:c0.c255 <br/> root:root:s0-s15:c0.c255 <br/> fred:user_u:s0 <br/> __default__:user_u:s0 <br/> %user_group:user_u:s0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/8-pam/">PAM</a></b>(8), <b><a href="/docs/linux/man/3-selinux_usersconf_path/">selinux_usersconf_path</a></b>(3), <b><a href="/docs/linux/man/3-getseuserbyname/">getseuserbyname</a></b>(3), <b><a href="/docs/linux/man/5-selinux_config/">selinux_config</a></b>(5) </p>

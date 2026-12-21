---
title: "hostname(5)"
name: "hostname"
section: "5"
letter: "h"
url: "/docs/linux/man/5-hostname/"
description: "hostname – Local hostname configuration file"
---

<p>hostname – Local hostname configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/hostname</code></pre><h2>DESCRIPTION</h2>
<p>The /etc/hostname file configures the name of the local system. Unless overridden as described in the next section, <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) will set this hostname during boot using the <b><a href="/docs/linux/man/2-sethostname/">sethostname</a></b>(2) system call.</p>
<p>The file should contain a single newline-terminated hostname string. Comments (lines starting with a &quot;#&quot;) are ignored. The hostname should be composed of up to 64 7-bit ASCII lower-case alphanumeric characters or hyphens forming a valid DNS domain name. It is strongly recommended that this name contains only a single DNS label, i.e does not contain any dots. This recommendation reflects both usual expectations of applications, and the fact that the Linux kernel limits the length of the system hostname to 64 (i.e. close to the maximum DNS label length of 63) rather than 255 (the maximum DNS domain name length). When applied, invalid characters will be filtered out in an attempt to make the name valid, but obviously it is recommended to use a valid name and not rely on this filtering.</p>
<p>If the question mark character &quot;?&quot; appears in the hostname, it is automatically substituted by a hexadecimal character derived from the <b><a href="/docs/linux/man/5-machine-id/">machine-id</a></b>(5) when applied, securely and deterministically by cryptographic hashing. Example: &quot;foobar-????-????&quot; will automatically expand to &quot;foobar-92a9-061c&quot; or similar, depending on the local machine ID.</p>
<p>You may use <b><a href="/docs/linux/man/1-hostnamectl/">hostnamectl</a></b>(1) to change the value of this file during runtime from the command line. Use <b><a href="/docs/linux/man/1-systemd-firstboot/">systemd-firstboot</a></b>(1) to initialize it on mounted (but not booted) system images.</p> <h2>HOSTNAME SEMANTICS</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) and the associated tools will obtain the hostname in the following ways:</p>

<p>•If the kernel command line parameter <i>systemd.hostname=</i> specifies a valid hostname, <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) will use it to set the hostname during early boot, see <b><a href="/docs/linux/man/7-kernel-command-line/">kernel-command-line</a></b>(7),</p>

<p>•Otherwise, the &quot;static&quot; hostname specified by /etc/hostname as described above will be used.</p>

<p>•Otherwise, a transient hostname may be set during runtime, for example based on information in a DHCP lease, see <b>systemd-hostnamed.service</b>(8). Both <b>NetworkManager</b>[1] and <b>systemd-networkd.service</b>(8) allow this. Note that <b>systemd-hostnamed.service</b>(8) gives higher priority to the static hostname, so the transient hostname will only be used if the static hostname is not configured.</p>

<p>•Otherwise, a fallback hostname configured at compilation time will be used (&quot;localhost&quot;).</p>
<p>Effectively, the static hostname has higher priority than a transient hostname, which has higher priority than the fallback hostname. Transient hostnames are equivalent, so setting a new transient hostname causes the previous transient hostname to be forgotten. The hostname specified on the kernel command line is like a transient hostname, with the exception that it has higher priority when the machine boots. Also note that those are the semantics implemented by systemd tools, but other programs may also set the hostname.</p> <h2>HISTORY</h2>
<p>The simple configuration file format of /etc/hostname originates from Debian GNU/Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/2-sethostname/">sethostname</a></b>(2), <b><a href="/docs/linux/man/1-hostname/">hostname</a></b>(1), <b><a href="/docs/linux/man/7-hostname/">hostname</a></b>(7), <b><a href="/docs/linux/man/5-machine-id/">machine-id</a></b>(5), <b><a href="/docs/linux/man/5-machine-info/">machine-info</a></b>(5), <b><a href="/docs/linux/man/1-hostnamectl/">hostnamectl</a></b>(1), <b>systemd-hostnamed.service</b>(8), <b><a href="/docs/linux/man/1-systemd-firstboot/">systemd-firstboot</a></b>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>NetworkManager</dd>
</dl>
<p>https://developer.gnome.org/NetworkManager/stable/</p>

---
title: "smbios-type-11(7)"
name: "smbios-type-11"
section: "7"
letter: "s"
url: "/docs/linux/man/7-smbios-type-11/"
description: "smbios-type-11 – SMBIOS Type 11 strings"
---

<p>smbios-type-11 – SMBIOS Type 11 strings</p> <h2>SYNOPSIS</h2>
<pre><code>/sys/firmware/dmi/entries/11-*/raw</code></pre><h2>DESCRIPTION</h2>
<p>Various OS components process SMBIOS Type 11 vendor strings that a virtual machine manager (VMM) may set and a virtual machine (VM) receives. SMBIOS Type 11 vendor strings may play a similar role as <b><a href="/docs/linux/man/7-kernel-command-line/">kernel-command-line</a></b>(7) parameters but generally are under control of the VMM rather than the boot loader or UKI.</p>
<p>For details on SMBIOS Type 11 see the <b>System Management BIOS</b>[1] specifications.</p> <h2>STRINGS</h2>
<p>The following strings are supported:</p>
<p><i>io.systemd.credential:</i><i>CREDENTIAL=VALUE</i>, <i>io.systemd.credential.binary:</i><i>CREDENTIAL=VALUE</i></p>
<p>This allows passing additional system credentials into the system, in textual or binary (Base64) form. See <b>systemd.exec</b>(5) and <b>System and Service Credentials</b>[2] for details.</p><p>Added in version 252.</p> <p><i>io.systemd.stub.kernel-cmdline-extra=</i><i>CMDLINE</i></p>
<p>This allows configuration of additional kernel command line options, and is read by the kernel UEFI stub. For details see <b>systemd-stub</b>(7).</p><p>Added in version 254.</p> <p><i>io.systemd.boot.kernel-cmdline-extra=</i><i>CMDLINE</i></p>
<p>This allows configuration of additional kernel command line options for Boot Loader Specification Type 1 entries, and is read by <b>systemd-boot</b>. For details see <b><a href="/docs/linux/man/7-systemd-boot/">systemd-boot</a></b>(7).</p><p>Added in version 256.</p> <p><i>io.systemd.boot-entries.extra:</i><i>ID=DEFINITION</i></p>
<p>This allows inserting additional entries into the <b>systemd-boot</b> menu. For details see <b><a href="/docs/linux/man/7-systemd-boot/">systemd-boot</a></b>(7).</p><p>Added in version 258.</p> <p><i>io.systemd.boot.loglevel=</i><i>LEVEL</i></p>
<p>This allows configuration of the log level, and is read by <b>systemd-boot</b> and <b>systemd-stub</b>. For details see <b><a href="/docs/linux/man/7-systemd-boot/">systemd-boot</a></b>(7) and <b>systemd-stub</b>(7).</p><p>Added in version 259.</p> <p><i>io.systemd.boot.timeout=</i><i>TIMEOUT</i></p>
<p>This allows configuration of the menu timeout in seconds, and is read by <b>systemd-boot</b>. For details see <b><a href="/docs/linux/man/7-systemd-boot/">systemd-boot</a></b>(7).</p><p>Added in version 260.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/7-kernel-command-line/">kernel-command-line</a></b>(7), <b>systemd.system-credentials</b>(7)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>System Management BIOS</dd>
</dl>
<p>https://www.dmtf.org/standards/smbios/</p>
<dl> 
<dt> 2.</dt> 
<dd>System and Service Credentials</dd>
</dl>
<p>https://systemd.io/CREDENTIALS</p>

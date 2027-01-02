---
title: "fwts-collect(1)"
name: "fwts-collect"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fwts-collect/"
description: "fwts-collect – collect logs for fwts bug reporting."
---

<p>fwts-collect – collect logs for fwts bug reporting.</p>
 <h2>SYNOPSIS</h2>
<pre><code>fwts-collect [FILES]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>fwts-collect</b> firmware test suite log collecting tool. The tool <b>fwts-collect</b> collects logs and various system and firmware dumps into the gzip'd tar ball fwts-logs.tar.gz which can then be added to bug reports. It collects data from /proc/iomem, /proc/mtrr, /proc/interrupts, IRQ counts from /sys/firmware/acpi/interrupts and kernel logs. It also invokes fwts and gathers ACPI tables, memorymaps, MultiProcessor table dumps, CMOS data, UEFI variables, kernel version and ACPI version information. <b>fwts</b> using sudo is required. <br/> Running <b>fwts</b> with no options will collect logs automatically. However, one can also specify the names of addition files to be added to the gzip'd tar ball.</p> <h2>EXAMPLES</h2>
<p>Gather up logs into fwts-logs.tar.gz</p>
<p>sudo fwts-collect</p>
<p>Gather up logs and also /var/log/pm-powersave.log</p>
<p>sudo fwts-collect /var/log/pm-powersave.log</p> <h2>SEE ALSO</h2>
<p><b>fwts</b>(1), <b><a href="/docs/linux/man/8-dmidecode/">dmidecode</a></b>(8), <b><a href="/docs/linux/man/8-lspci/">lspci</a></b>(8)</p> <h2>AUTHOR</h2>
<p>fwts-collect was written by Colin King &lt;colin.king@canonical.com&gt;</p>
<p>This manual page was written by Colin King &lt;colin.king@canonical.com&gt;, for the Ubuntu project (but may be used by others).</p>

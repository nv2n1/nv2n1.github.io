---
title: "inteltool(8)"
name: "inteltool"
section: "8"
letter: "i"
url: "/docs/linux/man/8-inteltool/"
description: "inteltool – a tool for dumping Intel(R) CPU / chipset configuration parameters"
---

<p>inteltool – a tool for dumping Intel(R) CPU / chipset configuration parameters</p> <h2>SYNOPSIS</h2>
<pre><code>inteltool [-vh?gGrpmedPMaAsfS]</code></pre><h2>DESCRIPTION</h2>
<p><b>inteltool</b> is a handy little tool for dumping the configuration space of Intel(R) CPUs, northbridges and southbridges.</p>
<p>This tool has been developed for the coreboot project (see <b>https://coreboot.org</b> for details on coreboot).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show a help text and exit.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show version information and exit.</dd> 
<dt><b>-a, --all</b></dt> 
<dd>Dump all known information listed below.</dd> 
<dt><b>-g, --gpio</b></dt> 
<dd>Dump I/O Controller Hub (ICH) southbridge GPIO registers.</dd> 
<dt><b>-G, --gpio-diffs</b></dt> 
<dd>Show only GPIO register differences from hardware defaults.</dd> 
<dt><b>-r, --rcba</b></dt> 
<dd>Dump I/O Controller Hub (ICH) southbridge RCBA registers.</dd> 
<dt><b>-s, --spi</b></dt> 
<dd>Dump I/O Controller Hub (ICH) southbridge SPI registers and BIOS control.</dd> 
<dt><b>-f, --gfx</b></dt> 
<dd>Dump graphics registers. <b>Due to unknown reasons this might lock up some systems after a few seconds.</b></dd> 
<dt><b>-p, --pmbase</b></dt> 
<dd>Dump I/O Controller Hub (ICH) southbridge PMBASE registers.</dd> 
<dt><b>-m, --mchbar</b></dt> 
<dd>Dump Intel(R) northbridge MCHBAR registers.</dd> 
<dt><b>-S</b> <i>file</i>, <b>--spd=</b><i>file</i></dt> 
<dd>Dump the memory registers as above and store the current timing settings into <i>file</i>.</dd> 
<dt><b>-e, --epbar</b></dt> 
<dd>Dump Intel(R) northbridge EPBAR registers.</dd> 
<dt><b>-d, --dmibar</b></dt> 
<dd>Dump Intel(R) northbridge DMIBAR registers.</dd> 
<dt><b>-P, --pciexbar</b></dt> 
<dd>Dump Intel(R) northbridge PCIEXBAR registers.</dd> 
<dt><b>-M, --msrs</b></dt> 
<dd>Dump Intel(R) CPU MSRs.</dd> 
<dt><b>-A, --ambs</b></dt> 
<dd>Dump Advanced Memory Buffer (AMB) registers.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs on the coreboot mailing list (<b>https://coreboot.org/Mailinglist</b>).</p> <h2>LICENCE</h2>
<p><b>inteltool</b> is covered by the GNU General Public License (GPL), version 2.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008 coresystems GmbH</p> <h2>AUTHORS</h2>
<p>Stefan Reinauer &lt;stepan@coresystems.de&gt;</p>
<p>This manual page was written by Stefan Reinauer &lt;stepan@coresystems.de&gt;. It is licensed under the terms of the GNU GPL (version 2).</p>
<p>Intel(R) is a registered trademark of Intel Corporation. Other product and/or company names mentioned herein may be trademarks or registered trademarks of their respective owners.</p>

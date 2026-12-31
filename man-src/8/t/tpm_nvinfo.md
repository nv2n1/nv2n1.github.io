---
title: "tpm_nvinfo(8)"
name: "tpm_nvinfo"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tpm_nvinfo/"
description: "tpm_nvinfo"
---

<p>tpm_nvinfo</p> <h2>SYNOPSIS</h2>
<pre><code>tpm_nvinfo [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm_nvinfo</b> displays information about defined NVRAM areas. The user may restrict it to display only a single NVRAM area by providing an index or may choose ton only list available NVRAM areas indices without displaying the NVRAM areas' detailed information.</p>
<p>The following options are supported:</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display command usage info.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Display command version info.</dd> 
<dt><b>-l, --log [none|error|info|debug]</b></dt> 
<dd>Set logging level.</dd> 
<dt><b>-i, --index</b> (optional parameter)</dt> 
<dd>Only display the NVRAM area with the given index. If this option is not provided all NVRAM areas will be displayed.</dd> 
<dt><b>-n, --list-only</b> (optional parameter)</dt> 
<dd>Only display the defined NVRAM areas' indices.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tpm_nvdefine/">tpm_nvdefine</a></b>(8), <b><a href="/docs/linux/man/8-tpm_nvread/">tpm_nvread</a></b>(8), <b><a href="/docs/linux/man/8-tpm_nvwrite/">tpm_nvwrite</a></b>(8), <b><a href="/docs/linux/man/8-tpm_nvrelease/">tpm_nvrelease</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;trousers-users@lists.sourceforge.net&gt;</p>

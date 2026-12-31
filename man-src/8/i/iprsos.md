---
title: "iprsos(8)"
name: "iprsos"
section: "8"
letter: "i"
url: "/docs/linux/man/8-iprsos/"
description: "iprsos – IBM Power RAID report generator"
---

<p>iprsos – IBM Power RAID report generator</p> <h2>SYNOPSIS</h2>
<pre><code>iprsos</code></pre><h2>DESCRIPTION</h2>
<p><b>iprsos</b> is used to generate an sosreport-like report by collecting hardware information from the system, along with other system calls such as lspci, lscsi, and others. The information is collected from 'iprconfig' commands and printed on stdin by default. User can specify the log file by -o /path/to/report/file of his/her choice.</p> <h2>FILES</h2>
<p>A detailed report file is printed both at stdin and the /path/to/report/file specified by the user, with the information collected from the hardware and system information. If no files are used, the information will be only displayed at stdin.</p> <h2>AUTHORS</h2>
<p>Daniel B. Kreling &lt;kreling@linux.vnet.ibm.com&gt; <br/> Brian King &lt;brking@us.ibm.com&gt;</p>

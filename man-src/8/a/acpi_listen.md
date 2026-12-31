---
title: "acpi_listen(8)"
name: "acpi_listen"
section: "8"
letter: "a"
url: "/docs/linux/man/8-acpi_listen/"
description: "acpi_listen – ACPI event listener"
---

<p>acpi_listen – ACPI event listener</p> <h2>SYNOPSIS</h2>
<pre><code>acpi_listen [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>acpid</b> is the system-wide ACPI event catcher. <b>acpi_listen</b> is a simple shell-friendly tool which connects to acpid and listens for events. When an event occurs, acpi_listen will print it on stdout.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b><i>, </i><b>--count</b><i> events</i></dt> 
<dd>Receive up to a maximum number of ACPI events, then exit.</dd> 
<dt><b>-s</b><i>, </i><b>--socketfile</b><i> filename</i></dt> 
<dd>This option changes the name of the UNIX domain socket which <b>acpid</b> opens. Default is <i>/var/run/acpid.socket</i>.</dd> 
<dt><b>-t</b><i>, </i><b>--time</b><i> seconds</i></dt> 
<dd>Listen for the specified time in seconds, before exiting.</dd> 
<dt><b>-v</b><i>, </i><b>--version</b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b>-h</b><i>, </i><b>--help</b></dt> 
<dd>Show help and exit.  </dd>
</dl> <h2>FILES</h2>
<p><b>/var/run/acpid.socket</b></p>
 <h2>BUGS</h2>
<p>There are no known bugs. To file bug reports, see <b>AUTHORS</b> below.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-acpid/">acpid</a>(8)</p> <h2>AUTHORS</h2>
<p>Ted Felix (www.tedfelix.com) <br/> Tim Hockin &lt;thockin@hockin.org&gt; <br/> Luca Capello &lt;luca@pca.it&gt;</p>

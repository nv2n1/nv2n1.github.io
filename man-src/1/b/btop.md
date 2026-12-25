---
title: "btop(1)"
name: "btop"
section: "1"
letter: "b"
url: "/docs/linux/man/1-btop/"
description: "btop – Resource monitor that shows usage and stats for processor, memory, disks, network, and processes."
---

<p>btop – Resource monitor that shows usage and stats for processor, memory, disks, network, and processes.</p> <h2>SYNOPSIS</h2>
<p>btop [-c file] [-d] [-f filter] [-l] [-p id] [-t] [-u ms] [--force-utf] [--themes-dir dir]</p><p>btop [--default-config | {-h | --help} | {-V | --version}]</p><h2>DESCRIPTION</h2>
<p><b>btop</b> is a program that shows usage and stats for processor, memory, disks, network, and processes.</p> <h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax, with long options starting with two dashes (‘-’). A summary of options is included below.</p>
<dl> 
<dt><b>-c</b>, <b>--config </b><b><i>file</i></b><b></b></dt> 
<dd>Path to a config file.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Start in debug mode with additional logs and metrics.</dd> 
<dt><b>-f</b>, <b>--filter </b><b><i>filter</i></b><b></b></dt> 
<dd>Set an initial process filter.</dd> 
<dt><b>--force-utf</b></dt> 
<dd>Force start even if no UTF-8 locale was detected.</dd> 
<dt><b>-l</b>, <b>--low-color</b></dt> 
<dd>Disable true color, 256 colors only.</dd> 
<dt><b>-p</b>, <b>--preset </b><b><i>id</i></b><b></b></dt> 
<dd>Start with a preset (0-9).</dd> 
<dt><b>-t</b>, <b>--tty</b></dt> 
<dd>Force tty mode with ANSI graph symbols and 16 colors only.</dd> 
<dt><b>--no-tty</b></dt> 
<dd>Force disable tty mode.</dd> 
<dt><b>--themes-dir </b><b><i>dir</i></b><b></b></dt> 
<dd>Path to a custom themes directory. When specified, this directory takes priority over the default theme search paths.</dd> 
<dt><b>-u</b>, <b>--update </b><b><i>ms</i></b><b></b></dt> 
<dd>Set an initial update rate in milliseconds.</dd> 
<dt><b>--default-config</b></dt> 
<dd>Print default config to standard output.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version of program.</dd>
</dl> <h2>BUGS</h2>
<p>The upstream bug tracker can be found at <a href="https://github.com/aristocratos/btop/issues">https://github.com/aristocratos/btop/issues</a>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-top/">top</a></b>(1), <b><a href="/docs/linux/man/1-htop/">htop</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>btop</b> was written by Jakob P. Liljenberg a.k.a. “Aristocratos”.</p>

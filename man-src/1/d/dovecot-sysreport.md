---
title: "dovecot-sysreport(1)"
name: "dovecot-sysreport"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dovecot-sysreport/"
description: "dovecot-sysreport – Dovecot's system report utility"
---

<p><b>dovecot-sysreport</b> - Dovecot's system report utility</p> <h2>SYNOPSIS</h2>
<pre><code>dovecot-sysreport [-h|--help] [-c|--core
    [binary] core [...]] [-d|--destination dest]
    [-k|--keeptemp]</code></pre><h2>DESCRIPTION</h2>
<p><b>dovecot-sysreport</b> is a utility that should be used to gather information from the current system to be reported for dovecot bug fixes. It will collect dovecot's ps output, service status, process status, uptime command's output, error log, stats dump and if given, a core file along with its binary dependencies.</p> <h2>OPTIONS</h2>
<p><b>-h|--help</b></p> <p>Prints a help message.</p> 

<p><b>-c|--config</b> <i>root_config_file</i></p> <p>Sets the root file of the dovecot's configuration. If not set, it will be assumed to be in the default configuration path.</p> 

<p><b>-o|--core</b> [ <i>binary</i> ] <i>core</i> <i>[...]</i></p> <p>Includes core files along with their dependencies extracted from the specified binary file.</p> 

<p><b>-d|--destination</b> <i>dest</i></p> <p>Sets the file location which the report archive should be put to. The default value is dovecot-sysreport-&lt;hostname&gt;-&lt;current_timestamp&gt;.tar.gz in the current path.</p> 

<p><b>-k|--keeptemp</b></p> <p>If set, temp files would not be deleted at the end.</p> 
 <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p>

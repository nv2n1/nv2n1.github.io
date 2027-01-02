---
title: "dlt-system(1)"
name: "dlt-system"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dlt-system/"
description: "dlt-system – DLT system logging process"
---

<p><b>dlt-system</b> - DLT system logging process</p> <h2>SYNOPSIS</h2>
<p>dlt-system [-h] [-d] [-c filename]</p><p>#DESCRIPTION</p><p>The DLT system logging process is the central application, which logs system information from the platform. It provides the features filetransfer, syslog adapter, logging of any kind of files and procfilesystem logger. The individual features can be enabled and disabled in the configuration file.</p><p>dlt-system loads by default the configuration file /etc/dlt-system.conf.</p><h3>OPTIONS</h3><dl> 
<dt>-h</dt> 
<dd>Display a short help text.</dd> 
<dt>-d</dt> 
<dd>Daemonize, needed in System V init systems.</dd> 
<dt>-c</dt> 
<dd>Load an alternative configuration file. By default the configuration file /etc/dlt.conf is loaded.</dd>
</dl><h2>EXAMPLES</h2>
<p>Start DLT system with custom configuration: <b>dlt-system -c</b> <b>~/my-configuration.cfg</b></p> <h2>EXIT STATUS</h2>
<p>Non zero is returned in case of failure.</p> <h2>AUTHOR</h2>
<p>Alexander Wenzel (alexander.aw.wenzel (at) bmw (dot) de)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2015 BMW AG. License MPL-2.0: Mozilla Public License version 2.0 <a href="http://mozilla.org/MPL/2.0/">http://mozilla.org/MPL/2.0/</a>.</p> <h2>BUGS</h2>
<p>See Github issue: <a href="https://github.com/COVESA/dlt-daemon/issues">https://github.com/COVESA/dlt-daemon/issues</a></p> <h2>SEE ALSO</h2>
<p><b>dlt-system.conf(5)</b>, <b>dlt-daemon(1)</b></p>

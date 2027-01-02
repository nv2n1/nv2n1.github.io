---
title: "timblserver(1)"
name: "timblserver"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timblserver/"
description: "timblserver – Tilburg Memory Based Learner Server"
---

<p>timblserver – Tilburg Memory Based Learner Server</p> <h2>SYNOPSIS</h2>
<p>timblserver [TiMBL options] [Server options]</p><p>timblserver --config=configfile [--pidfile=pfile] [--logfile=lfile] [--daemonize=val]</p><h2>DESCRIPTION</h2>
<p>timblserver extends <b>timbl</b> with a server layer. It provides the possibility to access one timbl instance from multiple sessions. It also allows running and accessing different timbl instances in parallel.</p>
 <h2>OPTIONS</h2>
<p>The <b>server</b> options are</p>
<dl> 
<dt><b>--config</b>=file</dt> 

</dl>
<p>read server settings from file</p>
<p><b>--pidfile</b>=file</p>
<p>store the pid of the main server process in 'file'. A full path must me given for 'file' otherwise the file will end up in '/'.</p>
<p><b>--logfile</b>=file</p>

<p>log server actions to 'file'. A full path must me given for 'file' otherwise the file will end up in '/'.</p>
<p><b>--daemonize</b>=[yes|no]</p>
<p>run the server as a daemon. Default is yes.</p>
<p><b>-S</b> &lt;port&gt;</p>
<p>run the server on 'port' (deprecated)</p>
<p><b>-C</b> &lt;num&gt;</p>
<p>set maximum number of parallel connections to 'num' (deprecated)</p>
<p>all <b>timbl</b> options are documented in <b>timbl</b>(1)</p>
 <h2>BUGS</h2>
<p>possibly</p>
 <h2>AUTHORS</h2>
<p>Ko van der Sloot Timbl@uvt.nl</p>
<p>Antal van den Bosch Timbl@uvt.nl</p>
 <h2>SEE ALSO</h2>
<p><b>timbl</b>(1)</p>

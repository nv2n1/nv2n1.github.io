---
title: "pandora_agent(1)"
name: "pandora_agent"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pandora_agent/"
description: "pandora_agent – Pandora FMS software agent"
---

<p>pandora_agent – Pandora FMS software agent</p> <h2>SYNOPSIS</h2>
<p>/usr/bin/pandora_agent &lt;configuration_file&gt;</p><p>/etc/init.d/pandora_agent_daemon [ stop | start | restart ]</p><h2>DESCRIPTION</h2>
<p><b>Pandora FMS Agent</b> is a perl-based application, which collects information about local system, running commands and gathering its output to create a XML data file, sent to Pandora FMS server.</p>
<p>It uses /etc/pandora/pandora_agent.conf to define what information is gathered and how to get it, running local commands. It uses a startup script on /etc/init.d/pandora_agent_daemon to control the status of the agent service.</p>
<p>Pandora FMS agent uses tentacle_client to transfer information, but can also transmit that information using a local filesystem copy (NFS, SMB, local), SSH or FTP.</p>
<p>You can get more information at the official website at:</p>
<p>http://openideas.info/wiki/index.php?title=Pandora_3.0:Documentation_en</p> <h2>NOTES</h2>
<p>Pandora FMS Agent requires Perl 5.8 or higher to works</p>
 <h2>FILES</h2>
<p>/usr/bin/pandora_agent <br/> /etc/init.d/pandora_agent_daemon <br/> /etc/pandora/pandora_agent.conf</p>
 <h2>SEE ALSO</h2>
<p>pandora_server(1), tentacle(1)</p>

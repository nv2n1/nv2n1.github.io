---
title: "nsmd(1)"
name: "nsmd"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nsmd/"
description: "nsmd – manual page for nsmd Version 1.6.1"
---

<p>nsmd – manual page for nsmd Version 1.6.1</p> <h2>DESCRIPTION</h2>
<p>nsmd - Daemon and server for the 'New Session Manager'</p> <h3>Usage:</h3>
<dl> 
 
<dd>nsmd nsmd <b>--help</b> nsmd <b>--version</b></dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show this screen</dd> 
<dt><b>--version</b></dt> 
<dd>Show version</dd> 
<dt><b>--osc-port</b> portnum</dt> 
<dd>OSC port number [Default: provided by system].</dd> 
<dt><b>--session-root</b> path</dt> 
<dd>Base path for sessions [Default: $XDG_DATA_HOME/nsm/].</dd> 
<dt><b>--load-session</b> name</dt> 
<dd>Load existing session [Example: &quot;My Song&quot;].</dd> 
<dt><b>--gui-url</b> url</dt> 
<dd>Connect to running legacy-gui [Example: osc.udp://mycomputer.localdomain:38356/].</dd> 
<dt><b>--detach</b></dt> 
<dd>Detach from console.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Suppress messages except warnings and errors.</dd>
</dl>
<p>nsmd can be run headless with existing sessions. To create new ones it is recommended to use a GUI such as nsm-legacy-gui (included) or Agordejo (separate package)</p> <h2>REPORTING BUGS</h2>
<p>https://github.com/jackaudio/new-session-manager/issues</p> <h2>COPYRIGHT</h2>
<p>up to 2020: Jonathan Moore Liles https://non.tuxfamily.org/</p>
<p>from 2020: Nils Hilbricht et al. https://new-session-manager.jackaudio.org</p> <h2>SEE ALSO</h2>
<p>The full documentation for NSM is maintained as html site in your systems doc-dir. For example: <br/> xdg-open file:///usr/share/doc/new-session-manager/index.html</p>
<p>The documentation can also be found online https://new-session-manager.jackaudio.org</p>

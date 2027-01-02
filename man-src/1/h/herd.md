---
title: "herd(1)"
name: "herd"
section: "1"
letter: "h"
url: "/docs/linux/man/1-herd/"
description: "herd – Control the shepherd(1) service manager"
---

<p>herd – Control the shepherd(1) service manager</p> <h2>DESCRIPTION</h2>
<p>herd [OPTIONS...] ACTION SERVICE [ARG...] Apply ACTION (start, stop, status, etc.) on SERVICE with the ARGs.</p>
<dl> 
<dt><b>--group</b>=<i>GROUP</i></dt> 
<dd>run the given program as GROUP</dd> 
<dt><b>--user</b>=<i>USER</i></dt> 
<dd>run the given program as USER</dd> 
<dt><b>-E</b>, <b>--environment-variable</b>=<i>ENVIRONMENT</i></dt> 
<dd>pass the environment variable specified by ENVIRONMENT</dd> 
<dt><b>-d</b>, <b>--working-directory</b>=<i>DIRECTORY</i></dt> 
<dd>run service from DIRECTORY (for transient services)</dd> 
<dt><b>--log-file</b>=<i>FILE</i></dt> 
<dd>log service output to FILE</dd> 
<dt><b>-N</b>, <b>--service-name</b>=<i>NAME</i></dt> 
<dd>register new service under NAME</dd> 
<dt><b>-n</b>, <b>--log-history</b>=<i>NUMBER</i></dt> 
<dd>display up to NUMBER service log lines</dd> 
<dt><b>-s</b>, <b>--socket</b>=<i>FILE</i></dt> 
<dd>send commands to FILE</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--usage</b></dt> 
<dd>display short usage message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>display version information and exit</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional to the corresponding short options.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: https://codeberg.org/shepherd/shepherd/issues . <br/> GNU Shepherd general home page: &lt;https://shepherding.services&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2025 the Shepherd authors License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>herd</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>herd</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shepherd</b></dd>
</dl>
<p>should give you access to the complete manual.</p>

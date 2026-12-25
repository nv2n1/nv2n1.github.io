---
title: "basic_radius_auth(8)"
name: "basic_radius_auth"
section: "8"
letter: "b"
url: "/docs/linux/man/8-basic_radius_auth/"
description: "basic_radius_auth – Squid RADIUS authentication helper"
---

<p>basic_radius_auth – Squid RADIUS authentication helper</p> <h2>SYNOPSIS</h2>
<pre><code>basic_radius_auth -f config file
  
  basic_radius_auth -h " server name " [-p  port
    ] [-i  identifier ] -w  secret [-t  timeout
  ]</code></pre><h2>DESCRIPTION</h2>
<p><b>basic_radius_auth</b> allows Squid to connect to a RADIUS server to validate the user name and password of Basic HTTP authentication.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f configfile</b></dt> 
<dd>Specifies the path to a configuration file. See the CONFIGURATION section for details on the file content.</dd> 
<dt><b>-h server</b></dt> 
<dd>Alternative method of specifying the server to connect to</dd> 
<dt><b>-p port</b></dt> 
<dd>Specify another server port where the RADIUS server listens for requests if different from the default RADIUS port. Normally not specified.</dd> 
<dt><b>-i identifier</b></dt> 
<dd>Unique identifier identifying this Squid proxy to the RADIUS server. If not specified the IP address is used to identify the proxy.</dd> 
<dt><b>-w secret</b></dt> 
<dd>Alternative method of specifying the shared secret. Using the <b>-f</b> option with a configuration file is generally more secure and recommended.</dd> 
<dt><b>-t timeout</b></dt> 
<dd>RADIUS request timeout. Default is 10 seconds.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>The configuration specifies how the helper connects to RADIUS. The file contains a list of directives (one per line). Lines beginning with a <b>#</b> are ignored.</p>
<dl> 
<dt><b>server </b><i>radiusserver</i></dt> 
<dd>specifies the name or address of the RADIUS server to connect to.</dd> 
<dt><b>secret </b><i>somesecretstring</i></dt> 
<dd>specifies the shared RADIUS secret.</dd> 
<dt><b>identifier </b><i>nameofserver</i></dt> 
<dd>specifies what name the proxy should use to identify itself to the RADIUS server. This directive is optional.</dd> 
<dt><b>port </b><i>portnumber</i></dt> 
<dd>Specifies the port number or service name where the helper should connect.</dd> 
<dt><b>timeout </b><i>seconds</i></dt> 
<dd>Specifies the RADIUS request timeout.</dd>
</dl> <h2>AUTHOR</h2>
<p>This program is written by <i>Marc van Selm &lt;selm@cistron.nl&gt;</i> <i>Henrik Nordstrom &lt;hno@squid-cache.org&gt;</i></p>
<p>With contributions from many others.</p>
<p>This manual was written by <i>Henrik Nordstrom &lt;hno@squid-cache.org&gt;</i></p> <h2>COPYRIGHT</h2><p> * Copyright (C) 1996-2026 The Squid Software Foundation and contributors <br/> * <br/> * Squid software is distributed under GPLv2+ license and includes <br/> * contributions from numerous individuals and organizations. <br/> * Please see the COPYING and CONTRIBUTORS files for details.</p>
<p>This program and documentation is copyright to the authors named above.</p>
<p>Distributed under the GNU General Public License (GNU GPL) version 2 or later (GPLv2+).</p> <h2>QUESTIONS</h2>
<p>Questions on the usage of this program can be sent to the <i>Squid Users mailing list</i> &lt;squid-users@lists.squid-cache.org&gt;</p>
<p>Or contact your favorite RADIUS list/friend if the question is more related to RADIUS than Squid.</p> <h2>REPORTING BUGS</h2>
<p>Bug reports need to be made in English. See https://wiki.squid-cache.org/SquidFaq/BugReporting for details of what you need to include with your bug report.</p>
<p>Report bugs or bug fixes using https://bugs.squid-cache.org/</p>
<p>Report serious security bugs to <i>Squid Bugs &lt;squid-bugs@lists.squid-cache.org&gt;</i></p>
<p>Report ideas for new improvements to the <i>Squid Developers mailing list</i> &lt;squid-dev@lists.squid-cache.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-squid/">squid</a></b>(8), <b><a href="/docs/linux/man/7-gpl/">GPL</a></b>(7), <br/> <b>RFC2058</b> - Remote Authentication Dial In User Service (RADIUS) <br/> The Squid FAQ wiki https://wiki.squid-cache.org/SquidFaq <br/> The Squid Configuration Manual http://www.squid-cache.org/Doc/config/</p>

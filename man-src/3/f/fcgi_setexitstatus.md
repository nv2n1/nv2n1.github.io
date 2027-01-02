---
title: "FCGI_SetExitStatus(3)"
name: "fcgi_setexitstatus"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcgi_setexitstatus/"
description: "NAME FCGI_SetExitStatus – fcgi_stdio compatibility library"
---

<p>NAME
<br/> FCGI_SetExitStatus - fcgi_stdio compatibility library</p><p>SYNOPSIS <br/> #include &quot;fcgi_stdio.h&quot;</p>
<p> <br/> void <br/> FCGI_SetExitStatus(int status);</p>

<p>DESCRIPTION <br/> Sets the exit status for the current FastCGI request. <br/> The exit status is the status code the request would have <br/> exited with, had the request been run as a CGI program.</p>
<p> <br/> You can call FCGI_SetExitStatus several times during a request; <br/> the last call before the request ends determines the value.</p>
<p>SEE ALSO <br/> FCGI_Accept(3) <br/> FCGI_StartFilterData(3) <br/> cgi-fcgi(1)</p>
<p>HISTORY <br/> Copyright (c) 1996 Open Market, Inc. <br/> See the file &quot;LICENSE&quot; for information on usage and redistribution <br/> of this file, and for a DISCLAIMER OF ALL WARRANTIES. <br/> $Id: FCGI_SetExitStatus.3,v 1.1.1.1 1997/09/16 15:36:25 stanleyg Exp $</p>

---
title: "FCGI_StartFilterData(3)"
name: "fcgi_startfilterdata"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcgi_startfilterdata/"
description: "NAME FCGI_StartFilterData – fcgi_stdio compatibility library"
---

<p>NAME
<br/> FCGI_StartFilterData - fcgi_stdio compatibility library</p><p>SYNOPSIS <br/> #include &quot;fcgi_stdio.h&quot;</p>
<p> <br/> int <br/> FCGI_StartFilterData(void);</p>

<p>DESCRIPTION <br/> Enables a FastCGI Filter application to begin reading its filter <br/> input data from stdin.</p>
<p> <br/> In order to call FCGI_StartFilterData, the FastCGI <br/> application should have been invoked in the Filter role <br/> (getenv(&quot;FCGI_ROLE&quot;) == &quot;FILTER&quot;), and should have read <br/> stdin to EOF, consuming the entire FCGI_STDIN data stream. <br/> The call to FCGI_StartFilterData positions stdin at the <br/> start of FCGI_DATA.</p>
<p> <br/> If the preconditions are not met (e.g. the application has <br/> not read stdin to EOF), FCGI_StartFilterData returns <br/> a negative result, and the application will get EOF on attempts <br/> to read from stdin.</p>
<p> <br/> The application can determine the number of bytes available <br/> on FCGI_DATA by performing atoi(getenv(&quot;FCGI_DATA_LENGTH&quot;)). <br/> If fewer than this many bytes are delievered on stdin after <br/> calling FCGI_StartFilterData, the application should perform <br/> an application-specific error response. If the application <br/> normally makes an update, most likely it should abort the update.</p>
<p> <br/> The application can determine last modification time of the <br/> filter input data by performing getenv(&quot;FCGI_DATA_LAST_MOD&quot;). <br/> This allows applications to perform caching based on last <br/> modification time.</p>

<p>RETURN VALUES <br/> 0 for successful call, &lt; 0 for error.</p>
<p>SEE ALSO <br/> FCGI_Accept(3) <br/> FCGI_SetExitStatus(3) <br/> cgi-fcgi(1)</p>
<p>HISTORY <br/> Copyright (c) 1996 Open Market, Inc. <br/> See the file &quot;LICENSE&quot; for information on usage and redistribution <br/> of this file, and for a DISCLAIMER OF ALL WARRANTIES. <br/> $Id: FCGI_StartFilterData.3,v 1.1.1.1 1997/09/16 15:36:26 stanleyg Exp $</p>

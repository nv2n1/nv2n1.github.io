---
title: "FCGI_Accept(3)"
name: "fcgi_accept"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcgi_accept/"
description: "NAME FCGI_Accept, FCGI_ToFILE, FCGI_ToFcgiStream – fcgi_stdio compatibility library"
---

<p>NAME
<br/> FCGI_Accept, FCGI_ToFILE, FCGI_ToFcgiStream
<br/> - fcgi_stdio compatibility library</p><p>SYNOPSIS <br/> #include &quot;fcgi_stdio.h&quot;</p>
<p> <br/> int <br/> FCGI_Accept(void);</p>
<p> <br/> FILE * <br/> FCGI_ToFILE(FCGI_FILE *);</p>
<p> <br/> FCGI_Stream * <br/> FCGI_ToFcgiStream(FCGI_FILE *);</p>

<p>DESCRIPTION <br/> The FCGI_Accept function accepts a new request from the HTTP server <br/> and creates a CGI-compatible execution environment for the request.</p>
<p> <br/> If the application was invoked as a CGI program, the first <br/> call to FCGI_Accept is essentially a no-op and the second <br/> call returns -1. This causes a correctly coded FastCGI Responder <br/> application to run a single request and exit, giving CGI <br/> behavior.</p>
<p> <br/> If the application was invoked as a FastCGI server, the first <br/> call to FCGI_Accept indicates that the application has completed <br/> its initialization and is ready to accept its first request. <br/> Subsequent calls to FCGI_Accept indicate that the application has <br/> completed processing its current request and is ready to accept a <br/> new request. An application can complete the current request <br/> without accepting a new one by calling FCGI_Finish(3); later, when <br/> ready to accept a new request, the application calls FCGI_Accept.</p>
<p> <br/> In completing the current request, FCGI_Accept may detect <br/> errors, e.g. a broken pipe to a client who has disconnected <br/> early. FCGI_Accept ignores such errors. An application <br/> that wishes to handle such errors should explicitly call <br/> fclose(stderr), then fclose(stdout); an EOF return from <br/> either one indicates an error.</p>
<p> <br/> If the environment variable FCGI_WEB_SERVER_ADDRS is set when <br/> FCGI_Accept is called, it should contain a comma-separated list <br/> of IP addresses. Each IP address is written as four decimal <br/> numbers in the range [0..255] separated by decimal points. <br/> (nslookup(8) translates the more familiar symbolic IP hostname <br/> into this form.) So one legal binding for this variable is</p>
<p> <br/> FCGI_WEB_SERVER_ADDRS=199.170.183.28,199.170.183.71</p>
<p> <br/> FCGI_Accept checks the peer IP address of each new connection for <br/> membership in the list. If the check fails (including the <br/> possibility that the connection didn't use TCP/IP transport), <br/> FCGI_Accept closes the connection and accepts another one <br/> (without returning in between).</p>
<p> <br/> After accepting a new request, FCGI_Accept assigns new values <br/> to the global variables stdin, stdout, stderr, and environ. <br/> After FCGI_Accept returns, these variables have the same <br/> interpretation as on entry to a CGI program.</p>
<p> <br/> FCGI_Accept frees any storage allocated by the previous call <br/> to FCGI_Accept. This has important consequences:</p>
<p> <br/> DO NOT retain pointers to the environ array or any strings <br/> contained in it (e.g. to the result of calling <a href="/docs/linux/man/3-getenv/">getenv</a>(3)), <br/> since these will be freed by the next call to FCGI_Finish or <br/> FCGI_Accept.</p>
<p> <br/> DO NOT use <a href="/docs/linux/man/3-setenv/">setenv</a>(3) or <a href="/docs/linux/man/3-putenv/">putenv</a>(3) to modify the environ array <br/> created by FCGI_Accept, since this will either leak storage <br/> or cause the next call to FCGI_Finish or FCGI_Accept to free <br/> storage that should not be freed.</p>
<p> <br/> If your application needs to use setenv or putenv to modify <br/> the environ array, it should follow this coding pattern:</p>
<p> <br/> char **savedEnviron, **requestEnviron; <br/> int acceptStatus;</p>
<p> <br/> savedEnviron = environ; <br/> acceptStatus = FCGI_Accept(); <br/> requestEnviron = environ; <br/> environ = savedEnviron; <br/> if(acceptStatus &gt;= 0 &amp;&amp; !FCGX_IsCGI()) { <br/> /* <br/> * requestEnviron points to name-value pairs in <br/> * storage allocated by FCGI_Accept. OK to read, <br/> * not OK to retain pointers -- make copies instead. <br/> */ <br/> } <br/> /* <br/> * OK to do setenv or putenv, but beware of storage leaks! <br/> */</p>
<p> <br/> In addition to the standard CGI environment variables, the <br/> environment variable FCGI_ROLE is always set to the role <br/> of the current request. The roles currently defined are <br/> RESPONDER, AUTHORIZER, and FILTER.</p>
<p> <br/> In the FILTER role, the additional variables FCGI_DATA_LENGTH <br/> and FCGI_DATA_LAST_MOD are also defined. See the manpage <br/> FCGI_StartFilterData(3) for complete information.</p>
<p> <br/> The macros FCGI_ToFILE and FCGI_ToFcgiStream are provided <br/> to allow escape to native functions that use the types FILE or <br/> FCGI_Stream. In the case of FILE, functions would have to <br/> be separately compiled, since fcgi_stdio.h replaces the standard <br/> FILE with FCGI_FILE.</p>

<p>RETURN VALUES <br/> 0 for successful call, -1 for error (application should exit).</p>
<p>SEE ALSO <br/> FCGI_Finish(3) <br/> FCGI_StartFilterData(3) <br/> FCGI_SetExitStatus(3) <br/> cgi-fcgi(1) <br/> nslookup(8)</p>
<p>HISTORY <br/> Copyright (c) 1996 Open Market, Inc. <br/> See the file &quot;LICENSE&quot; for information on usage and redistribution <br/> of this file, and for a DISCLAIMER OF ALL WARRANTIES. <br/> $Id: FCGI_Accept.3,v 1.1.1.1 1997/09/16 15:36:25 stanleyg Exp $</p>

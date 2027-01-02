---
title: "FCGI::Client::Connection(3)"
name: "fcgi-client-connection"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcgi-client-connection/"
description: "FCGI::Client::Connection – connection to FastCGI server"
---

<p>FCGI::Client::Connection – connection to FastCGI server</p> <h2>DESCRIPTION</h2>
<p>This module handles connection to FastCGI server.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>sock</dt> 
<dd>the socket object.</dd> 
<dt>timeout</dt> 
<dd>read only integer value, default is 10seconds.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>my ($stdout, $stderr, $appstatus) = $self-&gt;request($env, $content)</dt> 
<dd>$env is environment hash, same as CGI.$content is request body string. This method returns $stdout and $stderr strings.When error got, return undef. $appstatus is the status code of FastCGI server, this is one of the following code.  <pre>    #define FCGI_REQUEST_COMPLETE 0
    #define FCGI_CANT_MPX_CONN    1
    #define FCGI_OVERLOADED       2
    #define FCGI_UNKNOWN_ROLE     3
    </pre> <p>These constants defined at FCGI::Client::Constat.</p> </dd>
</dl> <h2>FAQ</h2>
<dl> 
<dt>Why don't support FCGI_KEEP_CONN?</dt> 
<dd>FCGI_KEEP_CONN is not used by lighttpd's mod_fastcgi.c, and mod_fast_cgi for apache. And, FCGI.xs doesn't support it. <p>I seems FCGI_KEEP_CONN is not used in real world.</p> </dd>
</dl>

---
title: "FCGI::Client::RecordFactory(3)"
name: "fcgi-client-recordfactory"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcgi-client-recordfactory/"
description: "FCGI::Client::RecordFactory – FCGI record factory"
---

<p>FCGI::Client::RecordFactory – FCGI record factory</p> <h2>HIGH LEVEL API METHODS</h2>
<dl> 
<dt>FCGI::Client::RecordFactory-&gt;create_request($reqid, $env, $content);</dt> 
<dd>This method creates set of request records.$env is environment variables same as CGI. $content is request body.This method returns string of request records.You can send it to socket.</dd>
</dl> <h2>LOW LEVEL API METHODS</h2>
<dl> 
<dt>FCGI::Client::RecordFactory-&gt;build_begin_request($reqid, FCGI_RESPONDER, $flags);</dt> 
<dd>build FCGI_BEGIN_REQUEST record.</dd> 
<dt>FCGI::Client::RecordFactory-&gt;build_params($reqid, %$env)</dt> 
<dd>build FCGI_PARAMS record.</dd> 
<dt>FCGI::Client::RecordFactory-&gt;build_stdin($reqid, $content);</dt> 
<dd>build FCGI_STDIN record.</dd>
</dl> <h2>SEE ALSO</h2>
<p>FCGI::Client</p>

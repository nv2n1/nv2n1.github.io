---
title: "NetSDS::App::FCGI(3)"
name: "netsds-app-fcgi"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsds-app-fcgi/"
description: "NetSDS::App::FCGI – FastCGI applications superclass"
---

<p>NetSDS::App::FCGI – FastCGI applications superclass</p> <h2>SYNOPSIS</h2>
<pre><code>        # Run application
        MyFCGI-&gt;run();
        1;
        # Application package itself
        package MyFCGI;
        use base 'NetSDS::App::FCGI';
        sub process {
                my ($self) = @_;
                $self-&gt;data('Hello World');
                $self-&gt;mime('text/plain');
                $self-&gt;charset('utf-8');
        }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetSDS::App::FCGI&quot; module contains superclass for FastCGI applications. This class is based on &quot;NetSDS::App&quot; module and inherits all its functionality like logging, configuration processing, etc.</p> <h2>CLASS API</h2>
<dl> 
<dt><b>new(%params)</b> - class constructor</dt> 
<dd>Normally constructor of application framework shouldn't be invoked directly.</dd> 
<dt><b>cgi()</b> - accessor to CGI.pm request handler</dt> 
<dd> <pre>        my $https_header = $self-&gt;cgi-&gt;https('X-Some-Header');
    </pre> </dd> 
<dt><b>status([$new_status])</b> - set response HTTP status</dt> 
<dd>Paramters: new status to set <p>Returns: response status value</p>  <pre>        $self-&gt;status('200 OK');
    </pre> </dd> 
<dt><b>mime()</b> - set response MIME type</dt> 
<dd>Paramters: new MIME type for response  <pre>        $self-&gt;mime('text/xml'); # output will be XML data
    </pre> </dd> 
<dt><b>charset()</b> - set response character set if necessary</dt> 
<dd> <pre>        $self-&gt;mime('text/plain');
        $self-&gt;charset('koi8-r'); # ouput as KOI8-R text
    </pre> </dd> 
<dt><b>data($new_data)</b> - set response data</dt> 
<dd>Paramters: new data &quot;as is&quot;  <pre>        $self-&gt;mime('text/plain');
        $self-&gt;data('Hello world!');
    </pre> </dd> 
<dt><b>redirect($redirect_url)</b> - send HTTP redirect</dt> 
<dd>Paramters: new URL (relative or absolute) <p>This method send reponse with 302 status and new location.</p>  <pre>        if (havent_data()) {
                $self-&gt;redirect('http://www.google.com'); # to google!
        };
    </pre> </dd> 
<dt><b>cookie()</b> -</dt> 
<dd>Paramters: <p>Returns:</p> <p>This method provides.....</p> </dd> 
<dt><b>headers($headers_hashref)</b> - set/get response HTTP headers</dt> 
<dd>Paramters: new headers as hash reference  <pre>        $self-&gt;headers({
                'X-Beer' =&gt; 'Guiness',
        );
    </pre> </dd> 
<dt><b>main_loop()</b> - main FastCGI loop</dt> 
<dd>Paramters: none <p>This method implements common FastCGI (or CGI) loop.</p> </dd> 
<dt><b>set_cookie(%params)</b> - set cookie</dt> 
<dd>Paramters: hash (name, value, expires)  <pre>        $self-&gt;set_cookie(name =&gt; 'sessid', value =&gt; '343q5642653476', expires =&gt; '+1h');
    </pre> </dd> 
<dt><b>get_cookie(%params)</b> - get cookie by name</dt> 
<dd>Paramters: cookie name <p>Returns cookie value by it's name</p>  <pre>        my $sess = $self-&gt;get_cookie('sessid');
    </pre> </dd> 
<dt><b>param($name)</b> - CGI request parameter</dt> 
<dd>Paramters: CGI parameter name <p>Returns: CGI parameter value</p> <p>This method returns CGI parameter value by it's name.</p>  <pre>        my $cost = $self-&gt;param('cost');
    </pre> </dd> 
<dt><b>url_param($name)</b> - CGI request parameter</dt> 
<dd>Paramters: URL parameter name <p>Returns: URL parameter value</p> <p>This method works similar to <b>param()</b> method, but returns only parameters from the query string.</p>  <pre>        my $action = $self-&gt;url_param('a');
    </pre> </dd> 
<dt><b>http($http_field)</b> - request HTTP header</dt> 
<dd>Paramters: request header name <p>Returns: header value</p> <p>This method returns HTTP request header value by name.</p>  <pre>        my $beer = $self-&gt;http('X-Beer');
    </pre> </dd> 
<dt><b>https($https_field)</b> - request HTTPS header</dt> 
<dd>This method returns HTTPS request header value by name and is almost the same as <b>http()</b> method except of it works with SSL requests.  <pre>        my $beer = $self-&gt;https('X-Beer');
    </pre> </dd> 
<dt><b>raw_cookie()</b> - get raw cookie data</dt> 
<dd>Just proxying raw_cookie() method from CGI.pm</dd> 
<dt><b>user_agent()</b> - User-Agent request header</dt> 
<dd> <pre>        my $ua_info = $self-&gt;user_agent();
    </pre> </dd> 
<dt><b>request_method()</b> - HTTP request method</dt> 
<dd> <pre>        if ($self-&gt;request_method eq 'POST') {
                $self-&gt;log(&quot;info&quot;, &quot;Something POST'ed from client&quot;);
        }
    </pre> </dd> 
<dt><b>script_name()</b> - CGI script name</dt> 
<dd>Returns: script name from CGI.pm</dd> 
<dt><b>path_info()</b> - get PATH_INFO value</dt> 
<dd> <pre>        if ($self-&gt;path_info eq '/help') {
                $self-&gt;data('Help yourself');
        }
    </pre> </dd> 
<dt><b>remote_host()</b> - remote (client) host name</dt> 
<dd> <pre>        warn &quot;Client from: &quot; . $self-&gt;remote_host();
    </pre> </dd> 
<dt><b>remote_addr()</b> - remote (client) IP address</dt> 
<dd>Returns: IP address of client from REMOTE_ADDR environment  <pre>        if ($self-&gt;remote_addr eq '10.0.0.1') {
                $self-&gt;data('Welcome people from our gateway!');
        }
    </pre> </dd> 
<dt><b>_set_req_cookies()</b> - fetching request cookies (internal method)</dt> 
<dd>Fetching cookies from HTTP request to object &quot;req_cookies&quot; variable.</dd>
</dl> <h2>EXAMPLES</h2>
<p>See &quot;samples&quot; catalog for more example code.</p> <h2>SEE ALSO</h2>
<p>CGI, CGI::Fast, NetSDS::App</p> <h2>AUTHOR</h2>
<p>Michael Bochkaryov &lt;misha@rattler.kiev.ua&gt;</p> <h2>LICENSE</h2>
<p>Copyright (C) 2008-2009 Net Style Ltd.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p>

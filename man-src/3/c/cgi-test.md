---
title: "CGI::Test(3)"
name: "cgi-test"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-test/"
description: "CGI::Test – CGI regression test framework"
---

<p>CGI::Test – CGI regression test framework</p> <h2>SYNOPSIS</h2>
<pre><code> # In some t/script.t regression test, for instance
 use CGI::Test;
 use Test::More tests =&gt; 7;
 my $ct = CGI::Test-&gt;new(
    -base_url   =&gt; "http://some.server:1234/cgi-bin",
    -cgi_dir    =&gt; "/path/to/cgi-bin",
 );
 my $page = $ct-&gt;GET("http://some.server:1234/cgi-bin/script?arg=1");
 like $page-&gt;content_type, qr|text/html\b|, "Content type";
 my $form = $page-&gt;forms-&gt;[0];
 is $form-&gt;action, "/cgi-bin/some_target", "Form action URI";
 my $menu = $form-&gt;menu_by_name("months");
 ok $menu-&gt;is_selected("January"), "January selected";
 ok !$menu-&gt;is_selected("March"),  "March not selected";
 ok $menu-&gt;multiple,               "Menu is multi-choice";
 my $send = $form-&gt;submit_by_name("send_form");
 ok defined $send, "Send form defined";
 #
 # Now interact with the CGI
 #
 $menu-&gt;select("March");        # "click" on the March label
 my $answer = $send-&gt;press;     # "click" on the send button
 
 # and make sure we don't get an HTTP error
 ok $answer-&gt;is_ok, "Answer response";</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;CGI::Test&quot; module provides a CGI regression test framework which allows you to run your CGI programs offline, i.e. outside a web server, and interact with them programmatically, without the need to type data and click from a web browser.</p>
<p>If you're using the &quot;CGI&quot; module, you may be familiar with its offline testing mode. However, this mode is appropriate for simple things, and there is no support for conducting a full session with a stateful script. &quot;CGI::Test&quot; fills this gap by providing the necessary infrastructure to run CGI scripts, then parse the output to construct objects that can be queried, and on which you can interact to &quot;play&quot; with the script's control widgets, finally submitting data back. And so on...</p>
<p>Note that the CGI scripts you can test with &quot;CGI::Test&quot; need not be implemented in Perl at all. As far as this framework is concerned, CGI scripts are executables that are run on a CGI-like environment and which produce an output.</p>
<p>To use the &quot;CGI::Test&quot; framework, you need to configure a &quot;CGI::Test&quot; object to act like a web server, by providing the URL base where CGI scripts lie on this pseudo-server, and which physical directory corresponds to that URL base.</p>
<p>From then on, you may issue GET and POST requests giving an URL, and the pseudo-server returns a &quot;CGI::Test::Page&quot; object representing the outcome of the request. This page may be an error, plain text, some binary data, or an HTML page (see CGI::Test::Page for details).</p>
<p>The latter (an HTML page) can contain one or more CGI forms (identified by &quot;&lt;FORM&gt;&quot; tags), which are described by instances of &quot;CGI::Test::Form&quot; objects (see CGI::Test::Form for details).</p>
<p>Forms can be queried to see whether they contain a particular type of widget (menu, text area, button, etc...), of a particular name (that's the CGI parameter name). Once found, one may interact with a widget as the user would from a browser. Widgets are described by polymorphic objects which conform to the &quot;CGI::Test::Form::Widget&quot; type. The specific interaction that is offered depends on the dynamic type of the object (see CGI::Test::Form::Widget for details).</p>
<p>An interaction with a form ends by a submission of the form data to the server, and getting a reply back. This is done by pressing a submit button, and the <b>press()</b> routine returns a new page. Naturally, no server is contacted at all within the &quot;CGI::Test&quot; framework, and the CGI script is ran through a proper call to one of the GET/POST method on the &quot;CGI::Test&quot; object.</p> <h2>INTERFACE</h2> <h3>Creation Interface</h3>
<p>The creation routine &quot;new()&quot; takes the following mandatory parameters:</p>
<dl> 
<dt>&quot;-base_url&quot; =&gt; <i>URL of the cgi-bin directory</i></dt> 
<dd>Defines the URL domain which is handled by &quot;CGI::Test&quot;. This is the URL of the &quot;cgi-bin&quot; directory. <p>Note that there is no need to have something actually running on the specified host or port, and the server name can be any host name, whether it exists or not. For instance, if you say:</p>  <pre>    -base_url =&gt; &quot;http://foo.example.com:70/cgi-bin&quot;
    </pre> <p>you simply declare that the &quot;CGI::Test&quot; object will know how to handle a GET request for, say:</p>  <pre>    http://foo.example.com:70/cgi-bin/script
    </pre> <p>and it will do so <i>internally</i>, without contacting &quot;foo.example.com&quot; on port 70...</p> </dd> 
<dt>&quot;-cgi_dir&quot; =&gt; <i>path to the cgi-bin directory</i></dt> 
<dd>Defines the physical path corresponding to the &quot;cgi-bin&quot; directory defined by the &quot;-base_url&quot; parameter. <p>For instance, given the settings:</p>  <pre>    -base_url =&gt; &quot;http://foo.example.com:70/cgi-bin&quot;,
    -cgi_dir  =&gt; &quot;/home/ram/cgi/test&quot;
    </pre> <p>then requesting</p>  <pre>    http://foo.example.com:70/cgi-bin/script
    </pre> <p>will actually run</p>  <pre>    /home/ram/cgi/test/script
    </pre> <p>Those things are really easier to understand via examples than via formal descriptions, aren't they?</p> </dd>
</dl>
<p>The following optional arguments may also be provided:</p>
<dl> 
<dt>&quot;-cgi_env&quot; =&gt; <i>HASH ref</i></dt> 
<dd>Defines additional environment variables that must be set, or changes hardwirted defaults. Some variables like &quot;CONTENT_TYPE&quot; really depend on the request and will be dynamically computed by &quot;CGI::Test&quot;. <p>For instance:</p>  <pre>    -cgi_env =&gt; {
        HTTP_USER_AGENT     =&gt; &quot;Mozilla/4.76&quot;,
        AUTH_TYPE           =&gt; &quot;Digest&quot;,
    }
    </pre> <p>See &quot;CGI ENVIRONMENT VARIABLES&quot; for more details on which environment variables are defined, and which may be superseded.</p> </dd> 
<dt>&quot;-doc_dir&quot; =&gt; <i>path to document tree</i></dt> 
<dd>This defines the root directory of the HTTP server, for path translation. It defaults to &quot;/var/www&quot;. <p><b>NOTE</b>: &quot;CGI::Test&quot; only serves CGI scripts for now, so this setting is not terribly useful, unless you care about &quot;PATH_TRANSLATED&quot;.</p> </dd> 
<dt>&quot;-tmp_dir&quot; =&gt; <i>path to temporary directory</i></dt> 
<dd>The temporary directory to use for internal files created while processing requests. Defaults to the value of the environment variable &quot;TMPDIR&quot;, or &quot;/tmp&quot; if it is not set.</dd>
</dl> <h3>Object Interface</h3>
<p>The following methods, listed in alphabetical order, are available:</p>
<dl> 
<dt>&quot;GET&quot; <i>url_string</i> [, <i>auth_user</i>]</dt> 
<dd>Issues an HTTP GET request of the specified URL, given as the string <i>url_string</i>. It must be in the http scheme, and must lie within the configured CGI space (i.e. under the base URL given at creation time via &quot;-base_url&quot;). <p>Optionally, you may specify the name of an authenticated user as the <i>auth_user</i> string. &quot;CGI::Test&quot; will simply setup the CGI environment variable &quot;REMOTE_USER&quot; accordingly. Since we're in a testing framework, you can pretend to be anyone you like. See &quot;CGI ENVIRONMENT VARIABLES&quot; for more information on environment variables, and in particular &quot;AUTH_TYPE&quot;.</p> <p>&quot;GET&quot; returns a &quot;CGI::Test::Page&quot; polymorphic object, i.e. an object whose dynamic type is an heir of &quot;CGI::Test::Page&quot;. See CGI::Test::Page for more information on this class hierarchy.</p> </dd> 
<dt>&quot;POST&quot; <i>url_string</i>, <i>input_data</i> [, <i>auth_user</i>]</dt> 
<dd>Issues an HTTP POST request of the specified URL. See &quot;GET&quot; above for a discussion on <i>url_string</i> and <i>auth_user</i>, which applies to &quot;POST&quot; as well. <p>The <i>input_data</i> parameter must be a &quot;CGI::Test::Input&quot; object. It specifies the CGI parameters to be sent to the script. Users normally don't issue POST requests manually: they are the result of submits on forms, which are obtained via an initial GET. Nonetheless, you can create your own input easily and issue a &quot;faked&quot; POST request, to see how your script might react to inconsistent (and probably malicious) input for instance. See CGI::Test::Input to learn how to construct suitable input.</p> <p>&quot;POST&quot; returns a &quot;CGI::Test::Page&quot; polymorphic object, like &quot;GET&quot; does.</p> </dd> 
<dt>&quot;base_path&quot;</dt> 
<dd>The base path in the URL space of the base URL configured at creation time. It's the URL with the scheme, host and port information removed.</dd> 
<dt>&quot;cgi_dir&quot;</dt> 
<dd>The configured CGI root directory where scripts to be run are held.</dd> 
<dt>&quot;doc_dir&quot;</dt> 
<dd>The configured document root directory.</dd> 
<dt>&quot;host_port&quot;</dt> 
<dd>The host and port of the base URL you configured at creation time.</dd> 
<dt>&quot;split_uri&quot; <i>URI</i></dt> 
<dd>Splits an URI object into server (host and port), path and query components. The path is simplified using UNIX semantics, i.e. &quot;/./&quot; is ignored and stripped, and &quot;/../&quot; is resolved by forgetting the path component that immediately precedes it (no attempt is made to make sure the translated path was indeed pointing to an existing directory: simplification happens in the path space). <p>Returns the list (host, path, query).</p> </dd> 
<dt>&quot;tmp_dir&quot;</dt> 
<dd>The temporary directory that is being used.</dd> 
<dt>&quot;http_headers&quot;</dt> 
<dd>Returns hashref with parsed HTTP headers received from CGI script.</dd>
</dl> <h2>CGI ENVIRONMENT VARIABLES</h2>
<p>The CGI protocol defines a set of environment variables which are to be set by the web server before invoking the script. The environment created by &quot;CGI::Test&quot; conforms to the CGI/1.1 specifications.</p>
<p>Here is a list of all the known variables. Some of those are marked <i>read-only</i>. It means you may choose to set them via the &quot;-cgi_env&quot; switch of the &quot;new()&quot; routine, but your settings will have no effect and &quot;CGI::Test&quot; will always compute a suitable value.</p>
<p>Variables are listed in alphabetical order:</p>
<dl> 
<dt>&quot;AUTH_TYPE&quot;</dt> 
<dd>The authentication scheme used to authenticate the user given by &quot;REMOTE_USER&quot;. This variable is not present in the environment if there was no user specified in the GET/POST requests. <p>By default, it is set to &quot;Basic&quot; when present.</p> </dd> 
<dt>&quot;CONTENT_LENGTH&quot;</dt> 
<dd>Read-only variable, giving the length of data to be read on STDIN by POST requests (as told by &quot;REQUEST_METHOD&quot;). If is not present for GET requests.</dd> 
<dt>&quot;CONTENT_TYPE&quot;</dt> 
<dd>Read-only variable, giving the MIME type of data to be read on STDIN by POST requests (as told by &quot;REQUEST_METHOD&quot;). If is not present for GET requests.</dd> 
<dt>&quot;GATEWAY_INTERFACE&quot;</dt> 
<dd>The Common Gateway Interface (CGI) version specification. Defaults to &quot;CGI/1.1&quot;.</dd> 
<dt>&quot;HTTP_ACCEPT&quot;</dt> 
<dd>The set of Content-Type that are said to be accepted by the client issuing the HTTP request. Since there is no browser making any request here, the default is set to &quot;*/*&quot;. <p>It is up to your script to honour the value of this variable if it wishes to be nice with the client.</p> </dd> 
<dt>&quot;HTTP_ACCEPT_CHARSET&quot;</dt> 
<dd>The charset that is said to be accepted by the client issuing the HTTP request. Since there is no browser making any request here, the default is set to &quot;iso-8859-1&quot;.</dd> 
<dt>&quot;HTTP_CONNECTION&quot;</dt> 
<dd>Whether the connection should be kept alive by the server or closed after this request. Defaults to &quot;Close&quot;, but since there's no connection and no real client...</dd> 
<dt>&quot;HTTP_HOST&quot;</dt> 
<dd>This is the host processing the HTTP request. It is a read-only variable, set to the hostname and port parts of the requested URL.</dd> 
<dt>&quot;HTTP_USER_AGENT&quot;</dt> 
<dd>The user agent tag string. This can be used by scripts to emit code that can be understood by the client, and is also further abused to derive the OS type where the user agent runs. <p>In order to be as neutral as possible, it is set to &quot;CGI::Test&quot; by default.</p> </dd> 
<dt>&quot;PATH_INFO&quot;</dt> 
<dd>Read-only variable set to the extra path information part of the requested URL. Always present, even if empty.</dd> 
<dt>&quot;PATH_TRANSLATED&quot;</dt> 
<dd>This read-only variable is only present when there is a non-empty &quot;PATH_INFO&quot; variable. It is simply set to the value of &quot;PATH_INFO&quot; with the document rootdir path prepended to it (the value of the &quot;-doc_dir&quot; creation argument).</dd> 
<dt>&quot;QUERY_STRING&quot;</dt> 
<dd>This very important read-only variable is the query string present in the requested URL. Note that it may very well be set even for a POST request.</dd> 
<dt>&quot;REMOTE_ADDR&quot;</dt> 
<dd>The IP address of the client making the requst. Can be used to implement an access policy from within the script. Here, given that there's no real client, the default is set to &quot;127.0.0.1&quot;, which is the IP of the local loopback interface.</dd> 
<dt>&quot;REMOTE_HOST&quot;</dt> 
<dd>The DNS-translated hostname of the IP address held in &quot;REMOTE_ADDR&quot;. Here, for testing purposes, it is not computed after &quot;REMOTE_ADDR&quot; but can be freely set. Defaults to &quot;localhost&quot;.</dd> 
<dt>&quot;REMOTE_USER&quot;</dt> 
<dd>This read-only variable is only present when making an authenticated GET or POST request. Its value is the name of the user we are supposed to have successfully authenticated, using the scheme held in &quot;AUTH_TYPE&quot;.</dd> 
<dt>&quot;REQUEST_METHOD&quot;</dt> 
<dd>Read-only variable, whose value is either &quot;GET&quot; or &quot;POST&quot;.</dd> 
<dt>&quot;SCRIPT_FILENAME&quot;</dt> 
<dd>Read-only variable set to the filesystem path of the CGI script being run.</dd> 
<dt>&quot;SCRIPT_NAME&quot;</dt> 
<dd>Read-only variable set to the virtual path of the CGI script being run, i.e. the path given in the requested URL.</dd> 
<dt>&quot;SERVER_NAME&quot;</dt> 
<dd>The host name running the server, which defaults to the host name present in the base URL, provided at creation time as the &quot;-base_url&quot; argument.</dd> 
<dt>&quot;SERVER_PORT&quot;</dt> 
<dd>The port where the server listens, which defaults to the port present in the base URL, provided at creation time as the &quot;-base_url&quot; argument. If no port was explicitely given, 80 is assumed.</dd> 
<dt>&quot;SERVER_PROTOCOL&quot;</dt> 
<dd>The protocol which must be followed when replying to the client request. Set to &quot;HTTP/1.1&quot; by default.</dd> 
<dt>&quot;SERVER_SOFTWARE&quot;</dt> 
<dd>The name of the server software. Defaults to &quot;CGI::Test&quot;.</dd>
</dl> <h2>BUGS</h2>
<p>There are some, most probably. Please notify me about them.</p>
<p>The following limitations (in decreasing amount of importance) are known and may be lifted one day -- patches welcome:</p>
<ul> <li>There is no support for cookies. A CGI installing cookies and expecting them to be resent on further invocations to friendly scripts is bound to disappointment.</li> <li>There is no support for plain document retrieval: only CGI scripts can be fetched by an HTTP request for now.</li>
</ul> <h2>PUBLIC REPOSITORY</h2>
<p>CGI::Test now has a publicly accessible Git server provided by Github.com: &lt;http://github.com/nohuhu/CGI-Test&gt;</p> <h2>REPORTING BUGS</h2>
<p>Please use Github issue tracker to open bug reports and maintenance requests.</p> <h2>AUTHORS</h2>
<p>The original author is Raphael Manfredi.</p>
<p>Steven Hilton was long time maintainer of this module.</p>
<p>Current maintainer is Alex Tokarev <i>&lt;tokarev@cpan.org&gt;</i>.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the Artistic License, a copy of which can be found with Perl 5.6.0.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the Artistic License for more details.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cgi/">CGI</a></b>(3), <b>CGI::Test::Page</b>(3), <b>CGI::Test::Form</b>(3), <b>CGI::Test::Input</b>(3), <b>CGI::Test::Form::Widget</b>(3), <b>HTTP::Status</b>(3), <b><a href="/docs/linux/man/3-uri/">URI</a></b>(3).</p>

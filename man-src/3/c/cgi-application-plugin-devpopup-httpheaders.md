---
title: "CGI::Application::Plugin::DevPopup::HTTPHeaders(3)"
name: "cgi-application-plugin-devpopup-httpheaders"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-devpopup-httpheaders/"
description: "CGI::Application::Plugin::DevPopup::HTTPHeaders – show incoming and outgoing HTTP headers"
---

<p>CGI::Application::Plugin::DevPopup::HTTPHeaders – show incoming and outgoing HTTP headers</p> <h2>VERSION</h2>
<p>version 1.08</p> <h2>SYNOPSIS</h2>
<pre><code>    use CGI::Application::Plugin::DevPopup;
    use CGI::Application::Plugin::DevPopup::HTTPHeaders;
    The rest of your application follows
    ...</code></pre><p>Output looks roughly like this:</p><pre><code>    Incoming HTTP Headers
    -----------------------------------
    http
    -----------------------------------
    HTTP_ACCEPT         text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8
    HTTP_ACCEPT_CHARSET UTF-8,*;q=0.5
    HTTP_HOST           www.example.com
    
    Outgoing HTTP Headers
    -----------------------------------
    Content-Type: text/html; charset=utf8
    
    Environment Dump
    -----------------------------------
    CAP_DEVPOPUP_EXEC   1
    DOCUMENT_ROOT       /var/www/html
    GATEWAY_INTERFACE   CGI/1.1
    QUERY_STRING
    REMOTE_ADDR         127.0.0.1</code></pre><h2>LIMITATIONS</h2>
<p>For obvious reasons, the outgoing headers only display what CGI::Application will generate.</p> <h2>SEE ALSO</h2>
<p>CGI::Application::Plugin::DevPopup, CGI::Application</p> <h2>AUTHOR</h2>
<p>Rhesa Rozendaal, rhesa@cpan.org</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to bug-cgi-application-plugin-devpopup@rt.cpan.org, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=CGI-Application-Plugin-DevPopup&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2005 Rhesa Rozendaal, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

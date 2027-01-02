---
title: "UR::Service::WebServer(3)"
name: "ur-service-webserver"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-service-webserver/"
description: "UR::Service::WebServer – A PSGI-based web server"
---

<p>UR::Service::WebServer – A PSGI-based web server</p> <h2>SYNOPSIS</h2>
<pre><code>  my $s = UR::Service::WebServer(port =&gt; 4321);
  $s-&gt;run( \&amp;handle_request );</code></pre><h2>DESCRIPTION</h2>
<p>Implements a simple, standalone web server based on HTTP::Server::PSGI. The event loop is entered by calling the <b>run()</b> method.</p> <h3>Properties</h3>
<dl> 
<dt>host</dt> 
<dd>The IP address to listen on for connections. The default value is 'localhost'. host can be changed any time before the server is created, usually the first time <b>run()</b> is called.</dd> 
<dt>port</dt> 
<dd>The TCP port to listen on for connections. The detault value is undef, meaning that the system will pick an unused port. port can be changed any time before the server is created, usually the first time <b>run()</b> is called.</dd> 
<dt>server</dt> 
<dd>Holds a reference to an object that isa HTTP::Server::PSGI. This will be automatically created the first time <b>run()</b> is called.</dd> 
<dt>cb</dt> 
<dd>Holds a CODE reference used as the default request handler within <b>run()</b>.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>$self-&gt;<b>announce()</b></dt> 
<dd>This method is called when the PSGI server is ready to accept requests. The base-class behavior is to print the listening URL on STDOUT. Subclasses can override it to implement their own behavior.</dd> 
<dt>my $code = $self-&gt;file_handler_for_directory($path)</dt> 
<dd>A helper method used for implementing server for files located in the directory $path. It returns a CODE ref that takes 2 arguments, $env (the standard PSGI env hashref) and $pathname (a path relative to $path). It returns the standard tuple a PSGI server expects. <p>$pathname is pre-processed by removing all occurrences of &quot;..&quot; to keep requests within the provided $path. If the requested file is not found, then it returns a 404.</p> </dd> 
<dt>$self-&gt;run(&lt;$cb&gt;)</dt> 
<dd>Enter the request loop. If a callback is not provided to <b>run()</b>, then the object's cb property is used instead. If neither have a value, then <b>run()</b> returns immediately. <p>For each request $cb is called with one argument, the standard PSGI env hashref.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>UR::Service::UrlRouter</p>

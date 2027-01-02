---
title: "Dancer::Logger::Abstract(3)"
name: "dancer-logger-abstract"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-logger-abstract/"
description: "Dancer::Logger::Abstract – Abstract logging engine for Dancer"
---

<p>Dancer::Logger::Abstract – Abstract logging engine for Dancer</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>SYNOPSIS</h2>
<p>In your configuration file:</p><pre><code>    # default
    logger_format: simple
    # [1234] debug @0.12&gt; [hit #123]message from your log in File.pm line 12
    # custom
    logger_format: %m %{%H:%M}t [%{accept_type}h]
    # message from your log [11:59] [text/html]</code></pre><h2>DESCRIPTION</h2>
<p>This is an abstract logging engine that provides loggers with basic functionality and some sanity checking.</p> <h2>CONFIGURATION</h2> <h3>logger_format</h3>
<p>This is a format string (or a preset name) to specify the log format.</p>
<p>The possible values are:</p>
<dl> 
<dt>%h</dt> 
<dd>host emitting the request</dd> 
<dt>%t</dt> 
<dd>date (local timezone, formatted like %d/%b/%Y %H:%M:%S)</dd> 
<dt>%T</dt> 
<dd>date (local timezone, formatted like %Y-%m-%d %H:%M:%S)</dd> 
<dt>%u</dt> 
<dd>date (UTC timezone, formatted like %d/%b/%Y %H:%M:%S)</dd> 
<dt>%U</dt> 
<dd>date (UTC timezone, formatted like %Y-%m-%d %H:%M:%S)</dd> 
<dt>%P</dt> 
<dd>PID</dd> 
<dt>%L</dt> 
<dd>log level</dd> 
<dt>%D</dt> 
<dd>timer</dd> 
<dt>%m</dt> 
<dd>message</dd> 
<dt>%f</dt> 
<dd>file name that emit the message</dd> 
<dt>%l</dt> 
<dd>line from the file</dd> 
<dt>%i</dt> 
<dd>request ID</dd> 
<dt>%{$fmt}t</dt> 
<dd>timer formatted with a valid time format</dd> 
<dt>%{header}h</dt> 
<dd>header value</dd>
</dl>
<p>There is currently a single preset log format:</p>
<dl> 
<dt>simple</dt> 
<dd>will format the message like: [%P] %L @%D&gt; %i%m in %f l. %l</dd>
</dl> <h2>METHODS</h2> <h3>format_message</h3>
<p>Provides a common message formatting.</p> <h3>core</h3>
<p>Logs messages as core.</p> <h3>debug</h3>
<p>Logs messages as debug.</p> <h3>warning</h3>
<p>Logs messages as warning.</p> <h3>error</h3>
<p>Logs messages as error.</p> <h3>info</h3>
<p>Logs messages as info.</p> <h3>_log</h3>
<p>A method to override. If your logger does not provide this, it will cause the application to die.</p> <h3>_should</h3>
<p>Checks a certain level number against a certain level type (core, debug, info warning, error).</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

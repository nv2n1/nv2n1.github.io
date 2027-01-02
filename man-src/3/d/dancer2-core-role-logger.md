---
title: "Dancer2::Core::Role::Logger(3)"
name: "dancer2-core-role-logger"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-core-role-logger/"
description: "Dancer2::Core::Role::Logger – Role for logger engines"
---

<p>Dancer2::Core::Role::Logger – Role for logger engines</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>DESCRIPTION</h2>
<p>Any class that consumes this role will be able to implement to write log messages.</p>
<p>In order to implement this role, the consumer <b>must</b> implement the &quot;log&quot; method. This method will receives as argument the &quot;level&quot; and the &quot;message&quot;.</p> <h2>ATTRIBUTES</h2> <h3>auto_encoding_charset</h3>
<p>Charset to use when writing a message.</p> <h3>app_name</h3>
<p>Name of the application. Can be used in the message.</p> <h3>log_format</h3>
<p>This is a format string (or a preset name) to specify the log format.</p>
<p>The possible values are:</p>
<dl> 
<dt>%a</dt> 
<dd>app name</dd> 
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
<dt>%p</dt> 
<dd>package name that emits the message</dd> 
<dt>%f</dt> 
<dd>file name that emits the message</dd> 
<dt>%l</dt> 
<dd>line from the file</dd> 
<dt>%i</dt> 
<dd>request ID</dd> 
<dt>%{$fmt}t</dt> 
<dd>timer formatted with a valid time format</dd> 
<dt>%{header}h</dt> 
<dd>header value</dd>
</dl> <h3>log_level</h3>
<p>Level to use by default.</p> <h2>METHODS</h2> <h3>core</h3>
<p>Log messages as <b>core</b>.</p> <h3>debug</h3>
<p>Log messages as <b>debug</b>.</p> <h3>info</h3>
<p>Log messages as <b>info</b>.</p> <h3>warning</h3>
<p>Log messages as <b>warning</b>.</p> <h3>error</h3>
<p>Log messages as <b>error</b>.</p> <h3>format_message</h3>
<p>Provides a common message formatting.</p> <h3>map_chars_to_subs</h3>
<p>Returns a hashref which has all the items needed for message formatting.</p> <h2>CONFIGURATION</h2>
<p>The <b>logger</b> configuration variable tells Dancer2 which engine to use.</p>
<p>You can change it either in your config.yml file:</p>

<pre>    # logging to console
    logger: &quot;console&quot;
</pre>
<p>The log format can also be configured, please see &quot;log_format&quot; in Dancer2::Core::Role::Logger for details.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

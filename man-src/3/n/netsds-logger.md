---
title: "NetSDS::Logger(3)"
name: "netsds-logger"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsds-logger/"
description: "NetSDS::Logger – syslog wrapper for applications and classes"
---

<p>NetSDS::Logger – syslog wrapper for applications and classes</p> <h2>SYNOPSIS</h2>
<pre><code>        use NetSDS::Logger;
        my $logger = NetSDS::Logger-&gt;new(
                name =&gt; 'NetSDS-SuperDaemon',
        );
        $logger-&gt;log("info", "Syslog message here");</code></pre><h2>DESCRIPTION</h2>
<p>This module contains implementation of logging functionality for NetSDS components.</p>
<p>By default, messages are logged with &quot;local0&quot; facility and &quot;pid,ndelay,nowait&quot; options.</p>
<p><b>NOTE</b>: &quot;NetSDS::Logger&quot; module is for internal use mostly from application frameworks like &quot;NetSDS::App&quot;, &quot;NetSDS::App::FCGI&quot;, etc.</p> <h2>CLASS API</h2>
<dl> 
<dt><b>new(%parameters)</b> - constructor</dt> 
<dd>Constructor <b>new()</b> creates new logger object and opens socket with default NetSDS logging parameters. <p>Arguments allowed (as hash):</p> <p><b>name</b> - application name for identification</p>  <pre>        Use only ASCII characters in &quot;name&quot; to avoid possible errors.
        Default value is &quot;NetSDS&quot;.
    </pre> <p><b>facility</b> - logging facility</p>  <pre>        Available facility values:
                * local0..local7
                * user
                * daemon
        If not set 'local0' is used as default value
    </pre> </dd> 
<dt><b>log($level, </b><b>$message</b><b>)</b> - write record to log</dt> 
<dd>Wrapper to syslog() method of Unix::Syslog module. <p>Level is passed as string and may be one of the following:</p>  <pre>        alert   - LOG_ALERT
        crit    - LOG_CRIT
        debug   - LOG_DEBUG
        emerg   - LOG_EMERG
        error   - LOG_ERR
        info    - LOG_INFO
        notice  - LOG_NOTICE
        warning - LOG_WARNING
    </pre> </dd> 
<dt><b>DESTROY</b> - class destructor</dt> 
<dd>Destructor (DESTROY method) calls closelog() function. That's all.</dd>
</dl> <h2>EXAMPLES</h2>
<p>See NetSDS::App for example.</p> <h2>SEE ALSO</h2>
<p>Sys::Syslog</p> <h2>TODO</h2>
<p>1. Implement logging via UDP socket.</p> <h2>AUTHOR</h2>
<p>Michael Bochkaryov &lt;misha@rattler.kiev.ua&gt;</p> <h2>LICENSE</h2>
<p>Copyright (C) 2008-2009 Net Style Ltd.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p>

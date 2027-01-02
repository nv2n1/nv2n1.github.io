---
title: "Rex::Logger(3)"
name: "rex-logger"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-logger/"
description: "Rex::Logger – Logging Module"
---

<p>Rex::Logger – Logging Module</p> <h2>DESCRIPTION</h2>
<p>This module is the logging module. You can define custom logformats.</p> <h2>SYNOPSIS</h2>
<pre><code> $Rex::Logger::format = '[%D] %s';
 # will output something like
 # [2012-04-12 18:35:12] Installing package vim
 $Rex::Logger::format = '%h - %D - %s';
 # will output something like
 # srv001 - 2012-04-12 18:35:12 - Installing package vim</code></pre><h2>VARIABLES</h2>
<dl> 
<dt>$debug</dt> 
<dd>Setting this variable to 1 will enable debug logging.  <pre> $Rex::Logger::debug = 1;
    </pre> </dd> 
<dt>$silent</dt> 
<dd>If you set this variable to 1 nothing will be logged.  <pre> $Rex::Logger::silent = 1;
    </pre> </dd> 
<dt>$format</dt> 
<dd>You can define the logging format with the following parameters. <p>%D - Appends the current date yyyy-mm-dd HH:mm:ss</p> <p>%h - The target host</p> <p>%p - The pid of the running process</p> <p>%l - Loglevel (INFO or DEBUG)</p> <p>%s - The Logstring</p> <p>Default is: [%D] %l - %s</p> </dd>
</dl>

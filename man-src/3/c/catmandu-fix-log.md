---
title: "Catmandu::Fix::log(3)"
name: "catmandu-fix-log"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-log/"
description: "Catmandu::Fix::log – Log::Any logger as fix"
---

<p>Catmandu::Fix::log – Log::Any logger as fix</p> <h2>SYNOPSIS</h2>
<pre><code>  log('test123')
  log('hello world' , level:WARN)</code></pre><h2>DESCRIPTION</h2>
<p>This fix add debugging capabilities to fixes. To use it via the command line you need to add the '-D' option to your script. E.g.</p>

<pre>  echo '{}' | catmandu convert -D to YAML --fix 'log(&quot;help!&quot;, level:WARN)'
</pre>
<p>By default all logging messages have a level:INFO and will not be displayed unless a log4perl configuration is in place (see below). Using log messages without a log4perl configuration requires a log level of 'WARN', 'ERROR' or 'FATAL'.</p> <h2>CONFIGURATION</h2>
<p>To have a full control over the log messages, create a 'catmandu.yml' with a 'log4perl' section as shown below:</p>

<pre>    $ cat catmandu.yml
    log4perl: |
     log4perl.category.Catmandu::Fix::log=TRACE,OUT
     log4perl.appender.OUT=Log::Log4perl::Appender::Screen
     log4perl.appender.OUT.stderr=1
     log4perl.appender.OUT.utf8=1
     log4perl.appender.OUT.layout=PatternLayout
     log4perl.appender.OUT.layout.ConversionPattern=%d [%P] - %p %l time=%r : %m%n
</pre>
<p>Using this configuration file all logging messages are written to the screen (stderr output). With this configuration in place use the catmandu command with the -D option to view the logging output:</p>

<pre>    $ echo '{}' | catmandu convert -D to YAML --fix 'log(&quot;help!&quot;)' &gt; output.yaml 2&gt; log.txt
</pre>
<p>The Unix redirections '&gt;' and '2&gt;' can be used to write the output of the catmandu command and the logging in two separate files.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fix, Catmandu::Logger , Log::log4perl</p>

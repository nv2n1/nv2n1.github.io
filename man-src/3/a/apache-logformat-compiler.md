---
title: "Apache::LogFormat::Compiler(3)"
name: "apache-logformat-compiler"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-logformat-compiler/"
description: "Apache::LogFormat::Compiler – Compile a log format string to perl-code"
---

<p>Apache::LogFormat::Compiler – Compile a log format string to perl-code</p> <h2>SYNOPSIS</h2>
<pre><code>  use Apache::LogFormat::Compiler;
  my $log_handler = Apache::LogFormat::Compiler-&gt;new("combined");
  my $log = $log_handler-&gt;log_line(
      $env,
      $res,
      $length,
      $reqtime,
      $time
  );</code></pre><h2>DESCRIPTION</h2>
<p>Compile a log format string to perl-code. For faster generation of access_log lines.</p> <h2>METHOD</h2>
<dl> 
<dt>new($fmt:String)</dt> 
<dd>Takes a format string (or a preset template &quot;combined&quot; or &quot;custom&quot;) to specify the log format. This module implements a subset of Apache's LogFormat templates &lt;http://httpd.apache.org/docs/2.0/mod/mod_log_config.html&gt;:  <pre>   %%    a percent sign
   %h    REMOTE_ADDR from the PSGI environment, or -
   %l    remote logname not implemented (currently always -)
   %u    REMOTE_USER from the PSGI environment, or -
   %t    [local timestamp, in default format]
   %r    REQUEST_METHOD, REQUEST_URI and SERVER_PROTOCOL from the PSGI environment
   %s    the HTTP status code of the response
   %b    content length of the response
   %T    custom field for handling times in subclasses
   %D    custom field for handling sub-second times in subclasses
   %v    SERVER_NAME from the PSGI environment, or -
   %V    HTTP_HOST or SERVER_NAME from the PSGI environment, or -
   %p    SERVER_PORT from the PSGI environment
   %P    the worker's process id
   %m    REQUEST_METHOD from the PSGI environment
   %U    PATH_INFO from the PSGI environment
   %q    QUERY_STRING from the PSGI environment
   %H    SERVER_PROTOCOL from the PSGI environment
    </pre> <p>In addition, custom values can be referenced, using &quot;%{name}&quot;, with one of the mandatory modifier flags &quot;i&quot;, &quot;o&quot; or &quot;t&quot;:</p>  <pre>   %{variable-name}i    HTTP_VARIABLE_NAME value from the PSGI environment
   %{header-name}o      header-name header in the response
   %{time-format]t      localtime in the specified strftime format
    </pre> </dd> 
<dt>log_line($env:HashRef, $res:ArrayRef, $length:Integer, $reqtime:Integer, $time:Integer): $log:String</dt> 
<dd>Generates log line.  <pre>  $env      PSGI env request HashRef
  $res      PSGI response ArrayRef
  $length   Content-Length
  $reqtime  The time taken to serve request in microseconds. optional
  $time     Time the request was received. optional. If $time is undefined. current timestamp is used.
    </pre> <p>Sample psgi</p>  <pre>  use Plack::Builder;
  use Time::HiRes;
  use Apache::LogFormat::Compiler;
  my $log_handler = Apache::LogFormat::Compiler-&gt;new(
      '%h %l %u %t &quot;%r&quot; %&gt;s %b &quot;%{Referer}i&quot; &quot;%{User-agent}i&quot; %D'
  );
  my $compile_log_app = builder {
      enable sub {
          my $app = shift;
          sub {
              my $env = shift;
              my $t0 = [gettimeofday];
              my $res = $app-&gt;();
              my $reqtime = int(Time::HiRes::tv_interval($t0) * 1_000_000);
              $env-&gt;{psgi.error}-&gt;print($log_handler-&gt;log_line(
                  $env,$res,6,$reqtime, $t0-&gt;[0]));
          }
      };
      $app
  };
    </pre> </dd>
</dl> <h2>ABOUT POSIX::strftime::Compiler</h2>
<p>This module uses POSIX::strftime::Compiler for generate datetime string. POSIX::strftime::Compiler provides GNU C library compatible <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3). But this module will not affected by the system locale. This feature is useful when you want to write loggers, servers and portable applications.</p> <h2>ADD CUSTOM FORMAT STRING</h2>
<p>Apache::LogFormat::Compiler allows one to add a custom format string</p>

<pre>  my $log_handler = Apache::LogFormat::Compiler-&gt;new(
      '%z %{HTTP_X_FORWARDED_FOR|REMOTE_ADDR}Z',
      char_handlers =&gt; +{
          'z' =&gt; sub {
              my ($env,$req) = @_;
              return $env-&gt;{HTTP_X_FORWARDED_FOR};
          }
      },
      block_handlers =&gt; +{
          'Z' =&gt; sub {
              my ($block,$env,$req) = @_;
              # block eq 'HTTP_X_FORWARDED_FOR|REMOTE_ADDR'
              my ($main, $alt) = split('\|', $args);
              return exists $env-&gt;{$main} ? $env-&gt;{$main} : $env-&gt;{$alt};
          }
      },
  );
</pre>
<p>Any single letter can be used, other than those already defined by Apache::LogFormat::Compiler. Your sub is called with two or three arguments: the content inside the &quot;{}&quot; from the format (block_handlers only), the PSGI environment ($env), and the ArrayRef of the response. It should return the string to be logged.</p> <h2>AUTHOR</h2>
<p>Masahiro Nagano &lt;kazeburo@gmail.com&gt;</p> <h2>SEE ALSO</h2>
<p>Plack::Middleware::AccessLog, &lt;http://httpd.apache.org/docs/2.2/mod/mod_log_config.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright (C) Masahiro Nagano</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

---
title: "Plack::Middleware::AccessLog(3)"
name: "plack-middleware-accesslog"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-accesslog/"
description: "Plack::Middleware::AccessLog – Logs requests like Apache's log format"
---

<p>Plack::Middleware::AccessLog – Logs requests like Apache's log format</p> <h2>SYNOPSIS</h2>
<pre><code>  # in app.psgi
  use Plack::Builder;
  builder {
      enable "Plack::Middleware::AccessLog", format =&gt; "combined";
      $app;
  };</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Middleware::AccessLog forwards the request to the given app and logs request and response details to the logger callback. The format can be specified using Apache-like format strings (or &quot;combined&quot; or &quot;common&quot; for the default formats). If none is specified &quot;combined&quot; is used.</p>
<p>This middleware uses calculable Content-Length by checking body type, and cannot log the time taken to serve requests. It also logs the request <b>before</b> the response is actually sent to the client. Use Plack::Middleware::AccessLog::Timed if you want to log details <b>after</b> the response is transmitted (more like a real web server) to the client.</p>
<p>This middleware is enabled by default when you run plackup as a default &quot;development&quot; environment.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>format</dt> 
<dd> <pre>  enable &quot;Plack::Middleware::AccessLog&quot;,
      format =&gt; '%h %l %u %t &quot;%r&quot; %&gt;s %b &quot;%{Referer}i&quot; &quot;%{User-agent}i&quot;';
    </pre> <p>Takes a format string (or a preset template &quot;combined&quot; or &quot;custom&quot;) to specify the log format. This middleware uses Apache::LogFormat::Compiler to generate access_log lines. See more details on perldoc Apache::LogFormat::Compiler</p>  <pre>   %%    a percent sign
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
    </pre> <p>Some of these format fields are only supported by middleware that subclasses &quot;AccessLog&quot;.</p> <p>In addition, custom values can be referenced, using &quot;%{name}&quot;, with one of the mandatory modifier flags &quot;i&quot;, &quot;o&quot; or &quot;t&quot;:</p>  <pre>   %{variable-name}i    HTTP_VARIABLE_NAME value from the PSGI environment
   %{header-name}o      header-name header in the response
   %{time-format]t      localtime in the specified strftime format
    </pre> </dd> 
<dt>logger</dt> 
<dd> <pre>  my $logger = Log::Dispatch-&gt;new(...);
  enable &quot;Plack::Middleware::AccessLog&quot;,
      logger =&gt; sub { $logger-&gt;log(level =&gt; 'debug', message =&gt; @_) };
    </pre> <p>Sets a callback to print log message to. It prints to the &quot;psgi.errors&quot; output stream by default.</p> </dd> 
<dt>char_handlers</dt> 
<dd> <pre>  my $handlers = {
      'z' =&gt; sub {
          my ($env,$req) = @_;
          return $env-&gt;{HTTP_X_FORWARDED_FOR};
      }
  };
  enable &quot;Plack::Middleware::AccessLog&quot;,
      format =&gt; '%z %{HTTP_X_FORWARDED_FOR|REMOTE_ADDR}Z',
      char_handlers =&gt; $handlers;
    </pre> <p>Takes a hash reference and passes it to the underlying Apache::LogFormat::Compiler's &quot;char_handlers&quot;. For more details see &quot;ADD CUSTOM FORMAT STRING&quot; in Apache::LogFormat::Compiler.</p> </dd> 
<dt>block_handlers</dt> 
<dd> <pre>  my $handlers = {
      'Z' =&gt; sub {
          my ($block,$env,$req) = @_;
          # block eq 'HTTP_X_FORWARDED_FOR|REMOTE_ADDR'
          my ($main, $alt) = split('\|', $args);
          return exists $env-&gt;{$main} ? $env-&gt;{$main} : $env-&gt;{$alt};
      }
  };
  enable &quot;Plack::Middleware::AccessLog&quot;,
      format =&gt; '%z %{HTTP_X_FORWARDED_FOR|REMOTE_ADDR}Z',
      block_handlers =&gt; $handlers;
    </pre> <p>Takes a hash reference and passes it to the underlying Apache::LogFormat::Compiler's &quot;block_handlers&quot;. For more details see &quot;ADD CUSTOM FORMAT STRING&quot; in Apache::LogFormat::Compiler.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Tatsuhiko Miyagawa</p>
<p>Masahiro Nagano</p> <h2>SEE ALSO</h2>
<p>Apache::LogFormat::Compiler, &lt;http://httpd.apache.org/docs/2.2/mod/mod_log_config.html&gt; Rack::CustomLogger</p>

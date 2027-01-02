---
title: "Apache2::Log(3)"
name: "apache2-log"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-log/"
description: "Apache2::Log – Perl API for Apache Logging Methods"
---

<p>Apache2::Log – Perl API for Apache Logging Methods</p> <h2>Synopsis</h2>
<pre><code>  # in startup.pl
  #--------------
  use Apache2::Log;
  
  use Apache2::Const -compile =&gt; qw(OK :log);
  use APR::Const    -compile =&gt; qw(:error SUCCESS);
  
  my $s = Apache2::ServerUtil-&gt;server;
  
  $s-&gt;log_error("server: log_error");
  $s-&gt;log_serror(__FILE__, __LINE__, Apache2::Const::LOG_ERR,
                 APR::Const::SUCCESS, "log_serror logging at err level");
  $s-&gt;log_serror(Apache2::Log::LOG_MARK, Apache2::Const::LOG_DEBUG,
                 APR::Const::ENOTIME, "debug print");
  Apache2::ServerRec-&gt;log_error("routine warning");
  
  Apache2::ServerRec::warn("routine warning");
  # in a handler
  #-------------
  package Foo;
  
  use strict;
  use warnings FATAL =&gt; 'all';
  
  use Apache2::Log;
  
  use Apache2::Const -compile =&gt; qw(OK :log);
  use APR::Const    -compile =&gt; qw(:error SUCCESS);
  
  sub handler {
      my $r = shift;
      $r-&gt;log_error("request: log_error");
  
      my $rlog = $r-&gt;log;
      for my $level qw(emerg alert crit error warn notice info debug) {
          no strict 'refs';
          $rlog-&gt;$level($package, "request: $level log level");
      }
  
      # can use server methods as well
      my $s = $r-&gt;server;
      $s-&gt;log_error("server: log_error");
  
      $r-&gt;log_rerror(Apache2::Log::LOG_MARK, Apache2::Const::LOG_DEBUG,
                     APR::Const::ENOTIME, "in debug");
  
      $s-&gt;log_serror(Apache2::Log::LOG_MARK, Apache2::Const::LOG_INFO,
                     APR::Const::SUCCESS, "server info");
  
      $s-&gt;log_serror(Apache2::Log::LOG_MARK, Apache2::Const::LOG_ERR,
                     APR::Const::ENOTIME, "fatal error");
  
      $r-&gt;log_reason("fatal error");
      $r-&gt;warn('routine request warning');
      $s-&gt;warn('routine server warning');
  
      return Apache2::Const::OK;
  }
  1;
  # in a registry script
  # httpd.conf: PerlOptions +GlobalRequest
  use Apache2::ServerRec qw(warn); # override warn locally
  print "Content-type: text/plain\n\n";
  warn "my warning";</code></pre><h2>Description</h2>
<p>&quot;Apache2::Log&quot; provides the Perl API for Apache logging methods.</p>
<p>Depending on the the current &quot;LogLevel&quot; setting, only logging with the same log level or higher will be loaded. For example if the current &quot;LogLevel&quot; is set to <i>warning</i>, only messages with log level of the level <i>warning</i> or higher (<i>err</i>, <i>crit</i>, <i>elert</i> and <i>emerg</i>) will be logged. Therefore this:</p>

<pre>  $r-&gt;log_rerror(Apache2::Log::LOG_MARK, Apache2::Const::LOG_WARNING,
                 APR::Const::ENOTIME, &quot;warning!&quot;);
</pre>
<p>will log the message, but this one won't:</p>

<pre>  $r-&gt;log_rerror(Apache2::Log::LOG_MARK, Apache2::Const::LOG_INFO,
                 APR::Const::ENOTIME, &quot;just an info&quot;);
</pre>
<p>It will be logged only if the server log level is set to <i>info</i> or <i>debug</i>. &quot;LogLevel&quot; is set in the configuration file, but can be changed using the &quot;$s-&gt;loglevel()&quot; method.</p>
<p>The filename and the line number of the caller are logged only if &quot;Apache2::Const::LOG_DEBUG&quot; is used (because that's how Apache 2.0 logging mechanism works).</p>
<p>Note: On Win32 Apache attempts to lock all writes to a file whenever it's opened for append (which is the case with logging functions), as Unix has this behavior built-in, while Win32 does not. Therefore &quot;Apache2::Log&quot; functions could be slower than Perl's <b>print()</b>/<b>warn()</b>.</p> <h2>Constants</h2>
<p>Log level constants can be compiled all at once:</p>

<pre>  use Apache2::Const -compile =&gt; qw(:log);
</pre>
<p>or individually:</p>

<pre>  use Apache2::Const -compile =&gt; qw(LOG_DEBUG LOG_INFO);
</pre> <h3>LogLevel Constants</h3>
<p>The following constants (sorted from the most severe level to the least severe) are used in logging methods to specify the log level at which the message should be logged:</p>
<p><i>&quot;Apache2::Const::LOG_EMERG&quot;</i><i></i></p>
<p><i>&quot;Apache2::Const::LOG_ALERT&quot;</i><i></i></p>
<p><i>&quot;Apache2::Const::LOG_CRIT&quot;</i><i></i></p>
<p><i>&quot;Apache2::Const::LOG_ERR&quot;</i><i></i></p>
<p><i>&quot;Apache2::Const::LOG_WARNING&quot;</i><i></i></p>
<p><i>&quot;Apache2::Const::LOG_NOTICE&quot;</i><i></i></p>
<p><i>&quot;Apache2::Const::LOG_INFO&quot;</i><i></i></p>
<p><i>&quot;Apache2::Const::LOG_DEBUG&quot;</i><i></i></p> <h3>Other Constants</h3>
<p>Make sure to compile the APR status constants before using them. For example to compile &quot;APR::Const::SUCCESS&quot; and all the APR error status constants do:</p>

<pre>  use APR::Const    -compile =&gt; qw(:error SUCCESS);
</pre>
<p>Here is the rest of the logging related constants:</p>
<p><i>&quot;Apache2::Const::LOG_LEVELMASK&quot;</i><i></i></p>
<p>used to mask off the level value, to make sure that the log level's value is within the proper bits range. e.g.:</p>

<pre>  $loglevel &amp;= LOG_LEVELMASK;
</pre>
<p><i>&quot;Apache2::Const::LOG_TOCLIENT&quot;</i><i></i></p>
<p>used to give content handlers the option of including the error text in the &quot;ErrorDocument&quot; sent back to the client. When &quot;Apache2::Const::LOG_TOCLIENT&quot; is passed to log_rerror() the error message will be saved in the $r's notes table, keyed to the string <i>&quot;error-notes&quot;</i>, if and only if the severity level of the message is &quot;Apache2::Const::LOG_WARNING&quot; or greater and there are no other <i>&quot;error-notes&quot;</i> entry already set in the request record's notes table. Once the <i>&quot;error-notes&quot;</i> entry is set, it is up to the error handler to determine whether this text should be sent back to the client. For example:</p>

<pre>  use Apache2::Const -compile =&gt; qw(:log);
  use APR::Const    -compile =&gt; qw(ENOTIME);
  $r-&gt;log_rerror(Apache2::Log::LOG_MARK,
                 Apache2::Const::LOG_ERR|Apache2::Const::LOG_TOCLIENT,
                 APR::Const::ENOTIME,
                 &quot;request log_rerror&quot;);
</pre>
<p>now the log message can be retrieved via:</p>

<pre>  $r-&gt;notes-&gt;get(&quot;error-notes&quot;);
</pre>
<p>Remember that client-generated text streams sent back to the client <b>MUST</b> be escaped to prevent CSS attacks.</p>
<p><i>&quot;Apache2::Const::LOG_STARTUP&quot;</i><i></i></p>
<p>is useful for startup message where no timestamps, logging level is wanted. For example:</p>

<pre>  use Apache2::Const -compile =&gt; qw(:log);
  use APR::Const    -compile =&gt; qw(SUCCESS);
  $s-&gt;log_serror(Apache2::Log::LOG_MARK,
                 Apache2::Const::LOG_INFO,
                 APR::Const::SUCCESS,
                 &quot;This log message comes with a header&quot;);
</pre>
<p>will print:</p>

<pre>  [Wed May 14 16:47:09 2003] [info] This log message comes with a header
</pre>
<p>whereas, when &quot;Apache2::Const::LOG_STARTUP&quot; is binary ORed as in:</p>

<pre>  use Apache2::Const -compile =&gt; qw(:log);
  use APR::Const    -compile =&gt; qw(SUCCESS);
  $s-&gt;log_serror(Apache2::Log::LOG_MARK,
                 Apache2::Const::LOG_INFO|Apache2::Const::LOG_STARTUP,
                 APR::Const::SUCCESS,
                 &quot;This log message comes with no header&quot;);
</pre>
<p>then the logging will be:</p>

<pre>  This log message comes with no header
</pre> <h2>Server Logging Methods</h2> <h3>&quot;$s-&gt;log&quot;</h3>
<p>get a log handle which can be used to log messages of different levels.</p>

<pre>  my $slog = $s-&gt;log;
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>ret: $slog ( &quot;Apache2::Log::Server&quot; object )</dt> 
<dd>&quot;Apache2::Log::Server&quot; object to be used with LogLevel methods.</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;$s-&gt;log_error&quot;</h3>
<p>just logs the supplied message to <i>error_log</i></p>

<pre>  $s-&gt;log_error(@message);
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>arg1: @message ( strings ARRAY )</dt> 
<dd>what to log</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example:</p>

<pre>  $s-&gt;log_error(&quot;running low on memory&quot;);
</pre> <h3>&quot;$s-&gt;log_serror&quot;</h3>
<p>This function provides a fine control of when the message is logged, gives an access to built-in status codes.</p>

<pre>  $s-&gt;log_serror($file, $line, $level, $status, @message);
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>arg1: $file ( string )</dt> 
<dd>The file in which this function is called</dd> 
<dt>arg2: $line ( number )</dt> 
<dd>The line number on which this function is called</dd> 
<dt>arg3: $level ( &quot;Apache2::LOG_* constant&quot; )</dt> 
<dd>The level of this error message</dd> 
<dt>arg4: $status ( &quot;APR::Const status constant&quot; )</dt> 
<dd>The status code from the last command (similar to $! in perl), usually &quot;APR::Const constant&quot; or coming from an exception object.</dd> 
<dt>arg5: @message ( strings ARRAY )</dt> 
<dd>The log message(s)</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example:</p>

<pre>  use Apache2::Const -compile =&gt; qw(:log);
  use APR::Const    -compile =&gt; qw(ENOTIME SUCCESS);
  $s-&gt;log_serror(Apache2::Log::LOG_MARK, Apache2::Const::LOG_ERR,
                 APR::Const::SUCCESS, &quot;log_serror logging at err level&quot;);
  
  $s-&gt;log_serror(Apache2::Log::LOG_MARK, Apache2::Const::LOG_DEBUG,
                 APR::Const::ENOTIME, &quot;debug print&quot;);
</pre> <h3>&quot;$s-&gt;warn&quot;</h3>
<pre>  $s-&gt;warn(@warnings);
</pre>
<p>is the same as:</p>

<pre>  $s-&gt;log_serror(Apache2::Log::LOG_MARK, Apache2::Const::LOG_WARNING,
                 APR::Const::SUCCESS, @warnings)
</pre>
<dl> 
<dt>obj: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>arg1: @warnings ( strings ARRAY )</dt> 
<dd>array of warning strings</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example:</p>

<pre>  $s-&gt;warn('routine server warning');
</pre> <h2>Request Logging Methods</h2> <h3>&quot;$r-&gt;log&quot;</h3>
<p>get a log handle which can be used to log messages of different levels.</p>

<pre>  $rlog = $r-&gt;log;
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>ret: $rlog ( &quot;Apache2::Log::Request&quot; object )</dt> 
<dd>&quot;Apache2::Log::Request&quot; object to be used with LogLevel methods.</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;$r-&gt;log_error&quot;</h3>
<p>just logs the supplied message (similar to &quot;$s-&gt;log_error&quot; ).</p>

<pre>  $r-&gt;log_error(@message);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>arg1: @message ( strings ARRAY )</dt> 
<dd>what to log</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example:</p>

<pre>  $r-&gt;log_error(&quot;the request is about to end&quot;);
</pre> <h3>&quot;$r-&gt;log_reason&quot;</h3>
<p>This function provides a convenient way to log errors in a preformatted way:</p>

<pre>  $r-&gt;log_reason($message);
  $r-&gt;log_reason($message, $filename);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>arg1: $message ( string )</dt> 
<dd>the message to log</dd> 
<dt>opt arg2: $filename ( string )</dt> 
<dd>where to report the error as coming from (e.g. &quot;__FILE__&quot;)</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example:</p>

<pre>  $r-&gt;log_reason(&quot;There is no enough data&quot;);
</pre>
<p>will generate a log entry similar to the following:</p>

<pre>  [Fri Sep 24 11:58:36 2004] [error] access to /someuri
  failed for 127.0.0.1, reason: There is no enough data.
</pre> <h3>&quot;$r-&gt;log_rerror&quot;</h3>
<p>This function provides a fine control of when the message is logged, gives an access to built-in status codes.</p>

<pre>  $r-&gt;log_rerror($file, $line, $level, $status, @message);
</pre>
<p>arguments are identical to &quot;$s-&gt;log_serror&quot;.</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example:</p>

<pre>  use Apache2::Const -compile =&gt; qw(:log);
  use APR::Const    -compile =&gt; qw(ENOTIME SUCCESS);
  $r-&gt;log_rerror(Apache2::Log::LOG_MARK, Apache2::Const::LOG_ERR,
                 APR::Const::SUCCESS, &quot;log_rerror logging at err level&quot;);
  
  $r-&gt;log_rerror(Apache2::Log::LOG_MARK, Apache2::Const::LOG_DEBUG,
                 APR::Const::ENOTIME, &quot;debug print&quot;);
</pre> <h3>&quot;$r-&gt;warn&quot;</h3>
<pre>  $r-&gt;warn(@warnings);
</pre>
<p>is the same as:</p>

<pre>  $r-&gt;log_rerror(Apache2::Log::LOG_MARK, Apache2::Const::LOG_WARNING,
                 APR::Const::SUCCESS, @warnings)
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>arg1: @warnings ( strings ARRAY )</dt> 
<dd>array of warning strings</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example:</p>

<pre>  $r-&gt;warn('routine server warning');
</pre> <h2>Other Logging Methods</h2> <h3>LogLevel Methods</h3>
<p>after getting the log handle with &quot;$s-&gt;log&quot; or &quot;$r-&gt;log&quot;, use one of the following methods (corresponding to the &quot;LogLevel&quot; levels):</p>

<pre>  emerg(), alert(), crit(), error(), warn(), notice(), info(), debug()
</pre>
<p>to control when messages should be logged:</p>

<pre>  $s-&gt;log-&gt;emerg(@message);
  $r-&gt;log-&gt;emerg(@message);
</pre>
<dl> 
<dt>obj: $slog ( server or request log handle )</dt> 
 
<dt>arg1: @message ( strings ARRAY )</dt> 
 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example if the &quot;LogLevel&quot; is &quot;error&quot; and the following code is executed:</p>

<pre>  my $slog = $s-&gt;log;
  $slog-&gt;debug(&quot;just &quot;, &quot;some debug info&quot;);
  $slog-&gt;warn(@warnings);
  $slog-&gt;crit(&quot;dying&quot;);
</pre>
<p>only the last command's logging will be performed. This is because <i>warn</i>, <i>debug</i> and other logging command which are listed right to <i>error</i> will be disabled.</p> <h3>&quot;alert&quot;</h3>
<p>See LogLevel Methods.</p> <h3>&quot;crit&quot;</h3>
<p>See LogLevel Methods.</p> <h3>&quot;debug&quot;</h3>
<p>See LogLevel Methods.</p> <h3>&quot;emerg&quot;</h3>
<p>See LogLevel Methods.</p> <h3>&quot;error&quot;</h3>
<p>See LogLevel Methods.</p> <h3>&quot;info&quot;</h3>
<p>See LogLevel Methods.</p> <h3>&quot;notice&quot;</h3>
<p>See LogLevel Methods.</p>
<p>Though Apache treats notice() calls as special. The message is always logged regardless the value of &quot;ErrorLog&quot;, unless the error log is set to use syslog. (For details see httpd-2.0/server/log.c.)</p> <h3>&quot;warn&quot;</h3>
<p>See LogLevel Methods.</p> <h2>General Functions</h2> <h3>&quot;LOG_MARK&quot;</h3>
<p>Though looking like a constant, this is a function, which returns a list of two items: &quot;(__FILE__, __LINE__)&quot;, i.e. the file and the line where the function was called from.</p>

<pre>  my ($file, $line) = Apache2::Log::LOG_MARK();
</pre>
<dl> 
<dt>ret1: $file ( string )</dt> 
 
<dt>ret2: $line ( number )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>It's mostly useful to be passed as the first argument to those logging methods, expecting the filename and the line number as the first arguments (e.g., &quot;$s-&gt;log_serror&quot; and &quot;$r-&gt;log_rerror&quot; ).</p> <h2>Virtual Hosts</h2>
<p>Code running from within a virtual host needs to be able to log into its &quot;ErrorLog&quot; file, if different from the main log. Calling any of the logging methods on the $r and $s objects will do the logging correctly.</p>
<p>If the core warn() is called, it'll be always logged to the main log file. Here is how to make it log into the vhost <i>error_log</i> file. Let's say that we start with the following code:</p>

<pre>  warn &quot;the code is smoking&quot;;
</pre>
<dl> 
<dt>1.</dt> 
<dd>First, we need to use mod_perl's logging function, instead of &quot;CORE::warn&quot; <p>Either replace &quot;warn&quot; with &quot;Apache2::ServerRec::warn&quot;:</p>  <pre>  use Apache2::Log ();
  Apache2::ServerRec::warn(&quot;the code is smoking&quot;);
    </pre> <p>or import it into your code:</p>  <pre>  use Apache2::ServerRec qw(warn); # override warn locally
  warn &quot;the code is smoking&quot;;
    </pre> <p>or override &quot;CORE::warn&quot;:</p>  <pre>  use Apache2::Log ();
  *CORE::GLOBAL::warn = \&amp;Apache2::ServerRec::warn;
  warn &quot;the code is smoking&quot;;
    </pre> <p>Avoid using the latter suggestion, since it'll affect all the code running on the server, which may break things. Of course you can localize that as well:</p>  <pre>  use Apache2::Log ();
  local *CORE::GLOBAL::warn = \&amp;Apache2::ServerRec::warn;
  warn &quot;the code is smoking&quot;;
    </pre> <p>Chances are that you need to make the internal Perl warnings go into the vhost's <i>error_log</i> file as well. Here is how to do that:</p>  <pre>  use Apache2::Log ();
  local $SIG{__WARN__} = \&amp;Apache2::ServerRec::warn;
  eval q[my $x = &quot;aaa&quot; + 1;]; # this issues a warning
    </pre> <p>Notice that it'll override any previous setting you may have had, disabling modules like &quot;CGI::Carp&quot; which also use $SIG{__WARN__}</p> </dd> 
<dt>2.</dt> 
<dd>Next we need to figure out how to get hold of the vhost's server object. <p>Inside HTTP request handlers this is possible via &quot;Apache2-&gt;request&quot;. Which requires either &quot;PerlOptions +GlobalRequest&quot; setting or can be also done at runtime if $r is available:</p>  <pre>  use Apache2::RequestUtil ();
  sub handler {
      my $r = shift;
      Apache2::RequestUtil-&gt;request($r);
      ...
    </pre> <p>Outside HTTP handlers at the moment it is not possible, to get hold of the vhost's <i>error_log</i> file. This shouldn't be a problem for the code that runs only under mod_perl, since the always available $s object can invoke a plethora of methods supplied by &quot;Apache2::Log&quot;. This is only a problem for modules, which are supposed to run outside mod_perl as well.</p> <p>META: To solve this we think to introduce 'PerlOptions +GlobalServer', a big brother for 'PerlOptions +GlobalRequest', which will be set in modperl_hook_pre_connection.</p> </dd>
</dl> <h2>Unsupported API</h2>
<p>&quot;Apache2::Log&quot; also provides auto-generated Perl interface for a few other methods which aren't tested at the moment and therefore their API is a subject to change. These methods will be finalized later as a need arises. If you want to rely on any of the following methods please contact the the mod_perl development mailing list so we can help each other take the steps necessary to shift the method to an officially supported API.</p> <h3>&quot;log_pid&quot;</h3>
<p>META: what is this method good for? it just calls getpid and logs it. In any case it has nothing to do with the logging API. And it uses static variables, it probably shouldn't be in the Apache public API.</p>
<p>Log the current pid</p>

<pre>  Apache2::Log::log_pid($pool, $fname);
</pre>
<dl> 
<dt>obj: $p ( &quot;APR::Pool object&quot; )</dt> 
<dd>The pool to use for logging</dd> 
<dt>arg1: $fname ( file path )</dt> 
<dd>The name of the file to log to</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: subject to change</dt> 

</dl> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>

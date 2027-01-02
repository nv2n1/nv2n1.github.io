---
title: "Apache2::Const(3)"
name: "apache2-const"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-const/"
description: "Apache2::Const – Perl Interface for Apache Constants"
---

<p>Apache2::Const – Perl Interface for Apache Constants</p> <h2>Synopsis</h2>
<pre><code>  # make the constants available but don't import them
  use Apache2::Const -compile =&gt; qw(constant names ...);
  
  # w/o the =&gt; syntax sugar
  use Apache2::Const ("-compile", qw(constant names ...));
  
  # compile and import the constants
  use Apache2::Const qw(constant names ...);</code></pre><h2>Description</h2>
<p>This package contains constants specific to &quot;Apache&quot; features.</p>
<p>mod_perl 2.0 comes with several hundreds of constants, which you don't want to make available to your Perl code by default, due to CPU and memory overhead. Therefore when you want to use a certain constant you need to explicitly ask to make it available.</p>
<p>For example, the code:</p>

<pre>  use Apache2::Const -compile =&gt; qw(FORBIDDEN OK);
</pre>
<p>makes the constants &quot;Apache2::Const::FORBIDDEN&quot; and &quot;Apache2::Const::OK&quot; available to your code, but they aren't imported. In which case you need to use a fully qualified constants, as in:</p>

<pre>  return Apache2::Const::OK;
</pre>
<p>If you drop the argument &quot;-compile&quot; and write:</p>

<pre>  use Apache2::Const qw(FORBIDDEN OK);
</pre>
<p>Then both constants are imported into your code's namespace and can be used standalone like so:</p>

<pre>  return OK;
</pre>
<p>Both, due to the extra memory requirement, when importing symbols, and since there are constants in other namespaces (e.g., &quot;APR::&quot; and &quot;ModPerl::&quot;, and non-mod_perl modules) which may contain the same names, it's not recommended to import constants. I.e. you want to use the &quot;-compile&quot; construct.</p>
<p>Finally, in Perl &quot;=&gt;&quot; is almost the same as the comma operator. It can be used as syntax sugar making it more clear when there is a key-value relation between two arguments, and also it automatically parses its lefthand argument (the key) as a string, so you don't need to quote it.</p>
<p>If you don't want to use that syntax, instead of writing:</p>

<pre> use Apache2::Const -compile =&gt; qw(FORBIDDEN OK);
</pre>
<p>you could write:</p>

<pre> use Apache2::Const &quot;-compile&quot;, qw(FORBIDDEN OK);
</pre>
<p>and for parentheses-lovers:</p>

<pre> use Apache2::Const (&quot;-compile&quot;, qw(FORBIDDEN OK));
</pre> <h2>Constants</h2> <h3>&quot;:cmd_how&quot;</h3>
<pre>  use Apache2::Const -compile =&gt; qw(:cmd_how);
</pre>
<p>The &quot;:cmd_how&quot; constants group is used in Apache2::Module::add() and &quot;$cmds-&gt;args_how&quot;.</p>
<p><i>&quot;Apache2::Const::FLAG&quot;</i><i></i></p>
<p>One of <i>On</i> or <i>Off</i> (full description).</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::ITERATE&quot;</i><i></i></p>
<p>One argument, occurring multiple times (full description).</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::ITERATE2&quot;</i><i></i></p>
<p>Two arguments, the second occurs multiple times (full description).</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::NO_ARGS&quot;</i><i></i></p>
<p>No arguments at all (full description).</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::RAW_ARGS&quot;</i><i></i></p>
<p>The command will parse the command line itself (full description).</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::TAKE1&quot;</i><i></i></p>
<p>One argument only (full description).</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::TAKE12&quot;</i><i></i></p>
<p>One or two arguments (full description).</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::TAKE123&quot;</i><i></i></p>
<p>One, two or three arguments (full description).</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::TAKE13&quot;</i><i></i></p>
<p>One or three arguments (full description).</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::TAKE2&quot;</i><i></i></p>
<p>Two arguments (full description).</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::TAKE23&quot;</i><i></i></p>
<p>Two or three arguments (full description).</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::TAKE3&quot;</i><i></i></p>
<p>Three arguments (full description).</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;:common&quot;</h3>
<pre>  use Apache2::Const -compile =&gt; qw(:common);
</pre>
<p>The &quot;:common&quot; group is for XXX constants.</p>
<p><i>&quot;Apache2::Const::AUTH_REQUIRED&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::DECLINED&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::DONE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::FORBIDDEN&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::NOT_FOUND&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::OK&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::REDIRECT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::SERVER_ERROR&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;:config&quot;</h3>
<pre>  use Apache2::Const -compile =&gt; qw(:config);
</pre>
<p>The &quot;:config&quot; group is for XXX constants.</p>
<p><i>&quot;Apache2::Const::DECLINE_CMD&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;:conn_keepalive&quot;</h3>
<pre>  use Apache2::Const -compile =&gt; qw(:conn_keepalive);
</pre>
<p>The &quot;:conn_keepalive&quot; constants group is used by the (&quot;$c-&gt;keepalive&quot;) method.</p>
<p><i>&quot;Apache2::Const::CONN_CLOSE&quot;</i><i></i></p>
<p>The connection will be closed at the end of the current HTTP request.</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::CONN_KEEPALIVE&quot;</i><i></i></p>
<p>The connection will be kept alive at the end of the current HTTP request.</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::CONN_UNKNOWN&quot;</i><i></i></p>
<p>The connection is at an unknown state, e.g., initialized but not open yet.</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;:context&quot;</h3>
<pre>  use Apache2::Const -compile =&gt; qw(:context);
</pre>
<p>The &quot;:context&quot; group is used by the &quot;$parms-&gt;check_cmd_context&quot; method.</p>
<p><i>&quot;Apache2::Const::NOT_IN_VIRTUALHOST&quot;</i><i></i></p>
<p>The command is not in a &lt;VirtualHost&gt; block.</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::NOT_IN_LIMIT&quot;</i><i></i></p>
<p>The command is not in a &lt;Limit&gt; block.</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::NOT_IN_DIRECTORY&quot;</i><i></i></p>
<p>The command is not in a &lt;Directory&gt; block.</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::NOT_IN_LOCATION&quot;</i><i></i></p>
<p>The command is not in a &lt;Location&gt;/&lt;LocationMatch&gt; block.</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::NOT_IN_FILES&quot;</i><i></i></p>
<p>The command is not in a &lt;Files&gt;/&lt;FilesMatch&gt; block.</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::NOT_IN_DIR_LOC_FILE&quot;</i><i></i></p>
<p>The command is not in a &lt;Files&gt;/&lt;FilesMatch&gt;, &lt;Location&gt;/&lt;LocationMatch&gt; or &lt;Directory&gt; block.</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::GLOBAL_ONLY&quot;</i><i></i></p>
<p>The directive appears outside of any container directives.</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;:filter_type&quot;</h3>
<pre>  use Apache2::Const -compile =&gt; qw(:filter_type);
</pre>
<p>The &quot;:filter_type&quot; group is for XXX constants.</p>
<p><i>&quot;Apache2::Const::FTYPE_CONNECTION&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::FTYPE_CONTENT_SET&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::FTYPE_NETWORK&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::FTYPE_PROTOCOL&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::FTYPE_RESOURCE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::FTYPE_TRANSCODE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;:http&quot;</h3>
<pre>  use Apache2::Const -compile =&gt; qw(:http);
</pre>
<p>The &quot;:http&quot; group is for XXX constants.</p>
<p><i>&quot;Apache2::Const::HTTP_ACCEPTED&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_BAD_GATEWAY&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_BAD_REQUEST&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_CONFLICT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_CONTINUE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_CREATED&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_EXPECTATION_FAILED&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_FAILED_DEPENDENCY&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_FORBIDDEN&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_GATEWAY_TIME_OUT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_GONE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_INSUFFICIENT_STORAGE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_INTERNAL_SERVER_ERROR&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_LENGTH_REQUIRED&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_LOCKED&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_METHOD_NOT_ALLOWED&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_MOVED_PERMANENTLY&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_MOVED_TEMPORARILY&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_MULTIPLE_CHOICES&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_MULTI_STATUS&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_NON_AUTHORITATIVE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_NOT_ACCEPTABLE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_NOT_EXTENDED&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_NOT_FOUND&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_NOT_IMPLEMENTED&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_NOT_MODIFIED&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_NO_CONTENT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_OK&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_PARTIAL_CONTENT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_PAYMENT_REQUIRED&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_PRECONDITION_FAILED&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_PROCESSING&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_PROXY_AUTHENTICATION_REQUIRED&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_RANGE_NOT_SATISFIABLE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_REQUEST_ENTITY_TOO_LARGE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_REQUEST_TIME_OUT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_REQUEST_URI_TOO_LARGE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_RESET_CONTENT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_SEE_OTHER&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_SERVICE_UNAVAILABLE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_SWITCHING_PROTOCOLS&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_TEMPORARY_REDIRECT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_UNAUTHORIZED&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_UNPROCESSABLE_ENTITY&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_UNSUPPORTED_MEDIA_TYPE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_UPGRADE_REQUIRED&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_USE_PROXY&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::HTTP_VARIANT_ALSO_VARIES&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;:input_mode&quot;</h3>
<pre>  use Apache2::Const -compile =&gt; qw(:input_mode);
</pre>
<p>The &quot;:input_mode&quot; group is used by &quot;get_brigade&quot;.</p>
<p><i>&quot;Apache2::Const::MODE_EATCRLF&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See Apache2::Filter::get_brigade().</p>
<p><i>&quot;Apache2::Const::MODE_EXHAUSTIVE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See Apache2::Filter::get_brigade().</p>
<p><i>&quot;Apache2::Const::MODE_GETLINE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See Apache2::Filter::get_brigade().</p>
<p><i>&quot;Apache2::Const::MODE_INIT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See Apache2::Filter::get_brigade().</p>
<p><i>&quot;Apache2::Const::MODE_READBYTES&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See Apache2::Filter::get_brigade().</p>
<p><i>&quot;Apache2::Const::MODE_SPECULATIVE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See Apache2::Filter::get_brigade().</p> <h3>&quot;:log&quot;</h3>
<pre>  use Apache2::Const -compile =&gt; qw(:log);
</pre>
<p>The &quot;:log&quot; group is for constants used by &quot;Apache2::Log&quot;.</p>
<p><i>&quot;Apache2::Const::LOG_ALERT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See &quot;Apache2::Log&quot;.</p>
<p><i>&quot;Apache2::Const::LOG_CRIT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See &quot;Apache2::Log&quot;.</p>
<p><i>&quot;Apache2::Const::LOG_DEBUG&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See &quot;Apache2::Log&quot;.</p>
<p><i>&quot;Apache2::Const::LOG_EMERG&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See &quot;Apache2::Log&quot;.</p>
<p><i>&quot;Apache2::Const::LOG_ERR&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See &quot;Apache2::Log&quot;.</p>
<p><i>&quot;Apache2::Const::LOG_INFO&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See &quot;Apache2::Log&quot;.</p>
<p><i>&quot;Apache2::Const::LOG_LEVELMASK&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See &quot;Apache2::Log&quot;.</p>
<p><i>&quot;Apache2::Const::LOG_NOTICE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See &quot;Apache2::Log&quot;.</p>
<p><i>&quot;Apache2::Const::LOG_STARTUP&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See &quot;Apache2::Log&quot;.</p>
<p><i>&quot;Apache2::Const::LOG_TOCLIENT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See &quot;Apache2::Log&quot;.</p>
<p><i>&quot;Apache2::Const::LOG_WARNING&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See &quot;Apache2::Log&quot;.</p> <h3>&quot;:methods&quot;</h3>
<pre>  use Apache2::Const -compile =&gt; qw(:methods);
</pre>
<p>The &quot;:methods&quot; constants group is used in conjunction with &quot;$r-&gt;method_number&quot;.</p>
<p><i>&quot;Apache2::Const::METHODS&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::M_BASELINE_CONTROL&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::M_CHECKIN&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::M_CHECKOUT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::M_CONNECT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::M_COPY&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::M_DELETE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::M_GET&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>corresponds to the HTTP &quot;GET&quot; method</p>
<p><i>&quot;Apache2::Const::M_INVALID&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::M_LABEL&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::M_LOCK&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::M_MERGE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::M_MKACTIVITY&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::M_MKCOL&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::M_MKWORKSPACE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::M_MOVE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::M_OPTIONS&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::M_PATCH&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::M_POST&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>corresponds to the HTTP &quot;POST&quot; method</p>
<p><i>&quot;Apache2::Const::M_PROPFIND&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::M_PROPPATCH&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::M_PUT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>corresponds to the HTTP &quot;PUT&quot; method</p>
<p><i>&quot;Apache2::Const::M_REPORT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::M_TRACE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::M_UNCHECKOUT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::M_UNLOCK&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::M_UPDATE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::M_VERSION_CONTROL&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;:mpmq&quot;</h3>
<pre>  use Apache2::Const -compile =&gt; qw(:mpmq);
</pre>
<p>The &quot;:mpmq&quot; group is for querying MPM properties.</p>
<p><i>&quot;Apache2::Const::MPMQ_NOT_SUPPORTED&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::MPMQ_STATIC&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::MPMQ_DYNAMIC&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::MPMQ_MAX_DAEMON_USED&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::MPMQ_IS_THREADED&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::MPMQ_IS_FORKED&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::MPMQ_HARD_LIMIT_DAEMONS&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::MPMQ_HARD_LIMIT_THREADS&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::MPMQ_MAX_THREADS&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::MPMQ_MIN_SPARE_DAEMONS&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::MPMQ_MIN_SPARE_THREADS&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::MPMQ_MAX_SPARE_DAEMONS&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::MPMQ_MAX_SPARE_THREADS&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::MPMQ_MAX_REQUESTS_DAEMON&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::MPMQ_MAX_DAEMONS&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;:options&quot;</h3>
<pre>  use Apache2::Const -compile =&gt; qw(:options);
</pre>
<p>The &quot;:options&quot; group contains constants corresponding to the &quot;Options&quot; configuration directive. For examples see: &quot;$r-&gt;allow_options&quot;.</p>
<p><i>&quot;Apache2::Const::OPT_ALL&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::OPT_EXECCGI&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::OPT_INCLUDES&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::OPT_INCNOEXEC&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::OPT_INDEXES&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::OPT_MULTI&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::OPT_NONE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::OPT_SYM_LINKS&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::OPT_SYM_OWNER&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::OPT_UNSET&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;:override&quot;</h3>
<pre>  use Apache2::Const -compile =&gt; qw(:override);
</pre>
<p>The &quot;:override&quot; group contains constants corresponding to the &quot;AllowOverride&quot; configuration directive. For examples see: &quot;$r-&gt;allow_options&quot;.</p>
<p><i>&quot;Apache2::Const::ACCESS_CONF&quot;</i><i></i></p>
<p><i>*.conf</i> inside &quot;&lt;Directory&gt;&quot; or &quot;&lt;Location&gt;&quot;</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::EXEC_ON_READ&quot;</i><i></i></p>
<p>Force directive to execute a command which would modify the configuration (like including another file, or &quot;IFModule&quot;)</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::OR_ALL&quot;</i><i></i></p>
<p>&quot;Apache2::Const::OR_LIMIT&quot; | &quot;Apache2::Const::OR_OPTIONS&quot; | &quot;Apache2::Const::OR_FILEINFO&quot; | &quot;Apache2::Const::OR_AUTHCFG&quot; | &quot;Apache2::Const::OR_INDEXES&quot;</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::OR_AUTHCFG&quot;</i><i></i></p>
<p><i>*.conf</i> inside &quot;&lt;Directory&gt;&quot; or &quot;&lt;Location&gt;&quot; and <i>.htaccess</i> when &quot;AllowOverride AuthConfig&quot;</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::OR_FILEINFO&quot;</i><i></i></p>
<p><i>*.conf</i> anywhere and <i>.htaccess</i> when &quot;AllowOverride FileInfo&quot;</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::OR_INDEXES&quot;</i><i></i></p>
<p><i>*.conf</i> anywhere and <i>.htaccess</i> when &quot;AllowOverride Indexes&quot;</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::OR_LIMIT&quot;</i><i></i></p>
<p><i>*.conf</i> inside &quot;&lt;Directory&gt;&quot; or &quot;&lt;Location&gt;&quot; and <i>.htaccess</i> when &quot;AllowOverride Limit&quot;</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::OR_NONE&quot;</i><i></i></p>
<p><i>*.conf</i> is not available anywhere in this override</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::OR_OPTIONS&quot;</i><i></i></p>
<p><i>*.conf</i> anywhere and <i>.htaccess</i> when &quot;AllowOverride Options&quot;</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::OR_UNSET&quot;</i><i></i></p>
<p>Unset a directive (in &quot;Allow&quot;)</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::RSRC_CONF&quot;</i><i></i></p>
<p><i>*.conf</i> outside &quot;&lt;Directory&gt;&quot; or &quot;&lt;Location&gt;&quot;</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;:platform&quot;</h3>
<pre>  use Apache2::Const -compile =&gt; qw(:platform);
</pre>
<p>The &quot;:platform&quot; group is for constants that may differ from OS to OS.</p>
<p><i>&quot;Apache2::Const::CRLF&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::CR&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::LF&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;:remotehost&quot;</h3>
<pre>  use Apache2::Const -compile =&gt; qw(:remotehost);
</pre>
<p>The &quot;:remotehost&quot; constants group is is used by the &quot;$c-&gt;get_remote_host&quot; method.</p>
<p><i>&quot;Apache2::Const::REMOTE_DOUBLE_REV&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::REMOTE_HOST&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::REMOTE_NAME&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;Apache2::Const::REMOTE_NOLOOKUP&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;:satisfy&quot;</h3>
<pre>  use Apache2::Const -compile =&gt; qw(:satisfy);
</pre>
<p>The &quot;:satisfy&quot; constants group is used in conjunction with &quot;$r-&gt;satisfies&quot;.</p>
<p><i>&quot;Apache2::Const::SATISFY_ALL&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>All of the requirements must be met.</p>
<p><i>&quot;Apache2::Const::SATISFY_ANY&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>any of the requirements must be met.</p>
<p><i>&quot;Apache2::Const::SATISFY_NOSPEC&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>There are no applicable satisfy lines</p> <h3>&quot;:types&quot;</h3>
<pre>  use Apache2::Const -compile =&gt; qw(:types);
</pre>
<p>The &quot;:types&quot; group is for XXX constants.</p>
<p><i>&quot;Apache2::Const::DIR_MAGIC_TYPE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;:proxy&quot;</h3>
<pre>  use Apache2::Const -compile =&gt; qw(:proxy);
</pre>
<p>The &quot;:proxy&quot; constants group is used in conjunction with &quot;$r-&gt;proxyreq&quot;.</p>
<p><i>&quot;Apache2::Const::PROXYREQ_NONE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.2</dt> 

</dl>
<p><i>&quot;Apache2::Const::PROXYREQ_PROXY&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.2</dt> 

</dl>
<p><i>&quot;Apache2::Const::PROXYREQ_REVERSE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.2</dt> 

</dl>
<p><i>&quot;Apache2::Const::PROXYREQ_RESPONSE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.5</dt> 

</dl> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p>
<p>HTTP Status Codes.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>

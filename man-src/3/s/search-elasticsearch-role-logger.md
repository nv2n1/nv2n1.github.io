---
title: "Search::Elasticsearch::Role::Logger(3)"
name: "search-elasticsearch-role-logger"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-role-logger/"
description: "Search::Elasticsearch::Role::Logger – Provides common functionality to Logger implementations"
---

<p>Search::Elasticsearch::Role::Logger – Provides common functionality to Logger implementations</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>DESCRIPTION</h2>
<p>This role provides common functionality to Logger implementations, to enable the logging of events and the tracing of request-response conversations with Elasticsearch nodes.</p>
<p>See Search::Elasticsearch::Logger::LogAny for the default implementation.</p> <h2>CONFIGURATION</h2> <h3>&quot;log_to&quot;</h3>
<p>Parameters passed to &quot;log_to&quot; are used by Search::Elasticsearch::Role::Logger implementations to setup the &quot;<b>log_handle()</b>&quot;. See Search::Elasticsearch::Logger::LogAny for details.</p> <h3>&quot;log_as&quot;</h3>
<p>By default, events emitted by &quot;<b>debug()</b>&quot;, &quot;<b>info()</b>&quot;, &quot;<b>warning()</b>&quot;, &quot;<b>error()</b>&quot; and &quot;<b>critical()</b>&quot; are logged to the &quot;<b>log_handle()</b>&quot; under the category &quot;elasticsearch.event&quot;, which can be configured with &quot;log_as&quot;.</p> <h3>&quot;trace_to&quot;</h3>
<p>Parameters passed to &quot;trace_to&quot; are used by Search::Elasticsearch::Role::Logger implementations to setup the &quot;<b>trace_handle()</b>&quot;. See Search::Elasticsearch::Logger::LogAny for details.</p> <h3>&quot;trace_as&quot;</h3>
<p>By default, trace output emitted by &quot;<b>trace_request()</b>&quot;, &quot;<b>trace_response()</b>&quot;, &quot;<b>trace_error()</b>&quot; and &quot;<b>trace_comment()</b>&quot; are logged under the category &quot;elasticsearch.trace&quot;, which can be configured with &quot;trace_as&quot;.</p> <h3>&quot;deprecate_to&quot;</h3>
<p>Parameters passed to &quot;deprecate_to&quot; are used by Search::Elasticsearch::Role::Logger implementations to setup the &quot;<b>deprecate_handle()</b>&quot;. See Search::Elasticsearch::Logger::LogAny for details.</p> <h3>&quot;deprecate_as&quot;</h3>
<p>By default, events emitted by &quot;<b>deprecation()</b>&quot; are logged to the &quot;<b>deprecate_handle()</b>&quot; under the category &quot;elasticsearch.deprecation&quot;, which can be configured with &quot;deprecate_as&quot;.</p> <h2>METHODS</h2> <h3>log_handle()</h3>
<p>Returns an object which can handle the methods: debug(), debugf(), is_debug(), info(), infof(), is_info(), warning(), warningf(), is_warning(), error(), errorf(), is_error(), critical(), criticalf() and is_critical().</p> <h3>trace_handle()</h3>
<p>Returns an object which can handle the methods: trace(), tracef() and is_trace().</p> <h3>deprecate_handle()</h3>
<p>Returns an object which can handle the warnf() method.</p> <h3>trace_request()</h3>
<pre>    $logger-&gt;trace_request($cxn,\%request);
</pre>
<p>Accepts a Cxn object and request parameters and logs them if tracing is enabled.</p> <h3>trace_response()</h3>
<pre>    $logger-&gt;trace_response($cxn,$code,$response,$took);
</pre>
<p>Logs a successful HTTP response, where $code is the HTTP status code, $response is the HTTP body and $took is the time the request took in seconds</p> <h3>trace_error()</h3>
<pre>    $logger-&gt;trace_error($cxn,$error);
</pre>
<p>Logs a failed HTTP response, where $error is an Search::Elasticsearch::Error object.</p> <h3>trace_comment()</h3>
<pre>    $logger-&gt;trace_comment($comment);
</pre>
<p>Used to insert debugging comments into trace output.</p> <h3>deprecation()</h3>
<pre>    $logger-&gt;deprecation($warning,$request)
</pre>
<p>Issues a deprecation warning to the deprecation logger.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

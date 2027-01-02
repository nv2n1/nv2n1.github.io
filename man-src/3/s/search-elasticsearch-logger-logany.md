---
title: "Search::Elasticsearch::Logger::LogAny(3)"
name: "search-elasticsearch-logger-logany"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-logger-logany/"
description: "Search::Elasticsearch::Logger::LogAny – A Log::Any-based Logger implementation"
---

<p>Search::Elasticsearch::Logger::LogAny – A Log::Any-based Logger implementation</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>DESCRIPTION</h2>
<p>Search::Elasticsearch::Logger::LogAny provides event logging and the tracing of request/response conversations with Elasticsearch nodes via the Log::Any module.</p>
<p><i>Logging</i> refers to log events, such as node failures, pings, sniffs, etc, and should be enabled for monitoring purposes.</p>
<p><i>Tracing</i> refers to the actual HTTP requests and responses sent to Elasticsearch nodes. Tracing can be enabled for debugging purposes, or for generating a pretty-printed &quot;curl&quot; script which can be used for reporting problems.</p>
<p><i>Deprecations</i> refers to deprecation warnings returned by Elasticsearch 5.x and above. Deprecations are logged to STDERR by default.</p> <h2>CONFIGURATION</h2>
<p>Logging and tracing can be enabled using Log::Any::Adapter, or by passing options to &quot;<b>new()</b>&quot; in Search::Elasticsearch.</p> <h3>USING LOG::ANY::ADAPTER</h3>
<p>Send all logging and tracing to &quot;STDERR&quot;:</p>

<pre>    use Log::Any::Adapter qw(Stderr);
    use Search::Elasticsearch;
    my $e = Search::Elasticsearch-&gt;new;
</pre>
<p>Send logging and deprecations to a file, and tracing to Stderr:</p>

<pre>    use Log::Any::Adapter();
    Log::Any::Adapter-&gt;set(
        { category =&gt; 'elasticsearch.event' },
        'File',
        '/path/to/file.log'
    );
    Log::Any::Adapter-&gt;set(
        { category =&gt; 'elasticsearch.trace' },
        'Stderr'
    );
    Log::Any::Adapter-&gt;set(
        { category =&gt; 'elasticsearch.deprecation' },
        'File',
        '/path/to/deprecations.log'
    );
    use Search::Elasticsearch;
    my $e = Search::Elasticsearch-&gt;new;
</pre> <h3>USING &quot;log_to&quot;, &quot;trace_to&quot; AND &quot;deprecate_to&quot;</h3>
<p>Send all logging and tracing to &quot;STDERR&quot;:</p>

<pre>    use Search::Elasticsearch;
    my $e = Search::Elasticsearch-&gt;new(
        log_to   =&gt; 'Stderr',
        trace_to =&gt; 'Stderr',
        deprecate_to =&gt; 'Stderr'  # default
    );
</pre>
<p>Send logging and deprecations to a file, and tracing to Stderr:</p>

<pre>    use Search::Elasticsearch;
    my $e = Search::Elasticsearch-&gt;new(
        log_to       =&gt; ['File', '/path/to/file.log'],
        trace_to     =&gt; 'Stderr',
        deprecate_to =&gt; ['File', '/path/to/deprecations.log'],
    );
</pre>
<p>See Log::Any::Adapter for more.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

---
title: "IO::Async::Metrics(3)"
name: "io-async-metrics"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-metrics/"
description: "\"IO::Async::Metrics\" – report metrics about \"IO::Async\" to \"Metrics::Any\""
---

<p>&quot;IO::Async::Metrics&quot; – report metrics about &quot;IO::Async&quot; to &quot;Metrics::Any&quot;</p> <h2>DESCRIPTION</h2>
<p>This module contains the implementation of metrics-reporting code from &quot;IO::Async&quot; to provide information about its operation into Metrics::Any.</p> <h2>METRICS</h2>
<p>The following metrics are reported:</p> <h3>io_async_forks</h3>
<p>A counter giving the number of times that <a href="/docs/linux/man/2-fork/">fork</a>(2) has been called by the IO::Async::Loop.</p> <h3>io_async_notifiers</h3>
<p>A gauge giving the number of IO::Async::Notifiers currently registered with the Loop.</p> <h3>io_async_processing</h3>
<p>A time distribution giving the amount of time spent processing IO events. This time does not include the time spent blocking on the underlying kernel system call to wait for IO events, but only the time spent in userland afterwards to handle them.</p> <h3>io_async_resolver_lookups</h3>
<p>A labelled counter giving the number of attempted lookups by the IO::Async::Resolver.</p>
<p>This metric has one label, &quot;type&quot;, containing the type of lookup; e.g. &quot;getaddrinfo&quot;.</p> <h3>io_async_resolver_failures</h3>
<p>A labelled counter giving the number of Resolver lookups that failed. This is labelled as for &quot;io_async_resolver_lookups&quot;.</p> <h3>io_async_stream_read</h3>
<p>A counter giving the number of bytes read by IO::Async::Stream instances. Note that for SSL connections, this will only be able to count bytes of plaintext, not ciphertext, and thus will be a slight under-estimate in this case.</p> <h3>io_async_stream_written</h3>
<p>A counter giving the number of bytes written by Stream instances. Note again for SSL connections this will only be able to count bytes of plaintext.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>

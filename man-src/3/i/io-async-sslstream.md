---
title: "IO::Async::SSLStream(3)"
name: "io-async-sslstream"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-sslstream/"
description: "\"IO::Async::SSLStream\" – read and write buffers around an SSL connection"
---

<p>&quot;IO::Async::SSLStream&quot; – read and write buffers around an SSL connection</p> <h2>DESCRIPTION</h2>
<p>This subclass of IO::Async::Stream provides support for using an SSL connection, as created by IO::Async::SSL's &quot;SSL_connect&quot; or &quot;SSL_listen&quot; extension methods. After one of these methods has provided a socket handle, it should be wrapped in an IO::Async::SSLStream object to provide the usual &quot;on_read&quot; callback.</p>
<p>It provides no extra methods and consumes no extra configuration parameters; treat it the same as a regular &quot;IO::Async::Stream&quot; object.</p>
<p>See the main IO::Async::SSL documentation for an example of its use.</p> <h2>BUGS</h2>
<dl> 
<dt>•</dt> 
<dd>Currently, this subclass does not completely handle the &quot;autoflush&quot; configure option. It is possible for the &quot;<a href="/docs/linux/man/3-ssl_write/">SSL_write</a>(3ssl)&quot; call to fail with &quot;EAGAIN&quot; and &quot;SSL_WANT_READ&quot;, indicating that it wishes to read (perhaps to obtain fresh keys from the server). In this case, the subclass will not correctly poll for readability and retry the write operation. This bug does not occur with regular &quot;write&quot; with &quot;autoflush&quot; turned off.</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>

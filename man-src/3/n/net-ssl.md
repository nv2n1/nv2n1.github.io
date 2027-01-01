---
title: "Net::SSL(3)"
name: "net-ssl"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ssl/"
description: "Net::SSL – support for Secure Sockets Layer"
---

<p>Net::SSL – support for Secure Sockets Layer</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Creates a new &quot;Net::SSL&quot; object.</dd> 
<dt>configure</dt> 
<dd>Configures a &quot;Net::SSL&quot; socket for operation.</dd> 
<dt>configure_certs</dt> 
<dd>Sets up a certificate file to use for communicating with on the socket.</dd> 
<dt>connect</dt> 
 
<dt>die_with_error</dt> 
 
<dt>get_cipher</dt> 
 
<dt>get_lwp_object</dt> 
<dd>Walks up the caller stack and looks for something blessed into the &quot;LWP::UserAgent&quot; namespace and returns it. Vaguely deprecated.</dd> 
<dt>get_peer_certificate</dt> 
<dd>Gets the peer certificate from the underlying &quot;Crypt::SSLeay::Conn&quot; object.</dd> 
<dt>get_peer_verify</dt> 
 
<dt>get_shared_ciphers</dt> 
 
<dt>getchunk</dt> 
<dd>Attempts to read up to 32KiB of data from the socket. Returns &quot;undef&quot; if nothing was read, otherwise returns the data as a scalar.</dd> 
<dt>pending</dt> 
<dd>Provides access to OpenSSL's &quot;pending&quot; attribute on the SSL connection object.</dd> 
<dt>getline</dt> 
<dd>Reads one character at a time until a newline is encountered, and returns the line, including the newline. Grossly inefficient.</dd> 
<dt>print</dt> 
<dd>Concatenates the input parameters and writes them to the socket. Does not honour $, nor $/. Returns the number of bytes written.</dd> 
<dt>printf</dt> 
<dd>Performs a &quot;sprintf&quot; of the input parameters (thus, the first parameter must be the format), and writes the result to the socket. Returns the number of bytes written.</dd> 
<dt>proxy</dt> 
<dd>Returns the hostname of an https proxy server, as specified by the &quot;HTTPS_PROXY&quot; environment variable.</dd> 
<dt>proxy_connect_helper</dt> 
<dd>Helps set up a connection through a proxy.</dd> 
<dt>read</dt> 
<dd>Performs a read on the socket and returns the result.</dd> 
<dt>ssl_context</dt> 
 
<dt>sysread</dt> 
<dd>Is an alias of &quot;read&quot;.</dd> 
<dt>timeout</dt> 
<dd>Returns the timeout value of the socket as defined by the implementing class or 60 seconds by default.</dd> 
<dt>blocking</dt> 
<dd>Returns a boolean indicating whether the underlying socket is in blocking mode. By default, Net::SSL sockets are in blocking mode.  <pre>    $sock-&gt;blocking(0); # set to non-blocking mode
    </pre> <p>This method simply calls the underlying &quot;blocking&quot; method of the IO::Socket object.</p> </dd> 
<dt>write</dt> 
<dd>Writes the parameters passed in (thus, a list) to the socket. Returns the number of bytes written.</dd> 
<dt>syswrite</dt> 
<dd>Is an alias of &quot;write&quot;.</dd> 
<dt>accept</dt> 
<dd>Not yet implemented. Will die if called.</dd> 
<dt>getc</dt> 
<dd>Not yet implemented. Will die if called.</dd> 
<dt>getlines</dt> 
<dd>Not yet implemented. Will die if called.</dd> 
<dt>ungetc</dt> 
<dd>Not yet implemented. Will die if called.</dd> 
<dt>send_useragent_to_proxy</dt> 
<dd>By default (as of version 2.80 of &quot;Net::SSL&quot; in the 0.54 distribution of Crypt::SSLeay), the user agent string is no longer sent to the proxy (but will continue to be sent to the remote host). <p>The previous behaviour was of marginal benefit, and could cause fatal errors in certain scenarios (see CPAN bug #4759) and so no longer happens by default.</p> <p>To reinstate the old behaviour, call &quot;Net::SSL::send_useragent_to_proxy&quot; with a true value (usually 1).</p> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<pre>  &quot;no port given for proxy server &lt;proxy&gt;&quot;
</pre>
<p>A proxy was specified for configuring a socket, but no port number was given. Ensure that the proxy is specified as a host:port pair, such as &quot;proxy.example.com:8086&quot;.</p>

<pre>  &quot;configure certs failed: &lt;contents of $@&gt;; &lt;contents of $!&gt;&quot;
  &quot;proxy connect failed: &lt;contents of $@&gt;; &lt;contents of $!&gt;&quot;
  &quot;Connect failed: &lt;contents of $@&gt;; &lt;contents of $!&gt;&quot;
</pre>
<p>During <b>connect()</b>.</p> <h3>SEE ALSO</h3>
<dl> 
<dt>IO::Socket::INET</dt> 
<dd>&quot;Net::SSL&quot; is implemented by subclassing &quot;IO::Socket::INET&quot;, hence methods not specifically overridden are defined by that package.</dd> 
<dt>Net::SSLeay</dt> 
<dd>A package that provides a Perl-level interface to the &quot;openssl&quot; secure sockets layer library.</dd>
</dl>

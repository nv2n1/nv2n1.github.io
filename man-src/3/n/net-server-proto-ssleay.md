---
title: "Net::Server::Proto::SSLEAY(3)"
name: "net-server-proto-ssleay"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-server-proto-ssleay/"
description: "Net::Server::Proto::SSLEAY – Custom Net::Server SSL protocol handler based on Net::SSLeay."
---

<p>Net::Server::Proto::SSLEAY – Custom Net::Server SSL protocol handler based on Net::SSLeay.</p> <h2>SYNOPSIS</h2>
<p>See Net::Server::Proto.</p><pre><code>    use base qw(Net::Server::HTTP);
    main-&gt;run(
        proto =&gt; 'ssleay',
        SSL_key_file  =&gt; "/path/to/my/file.key",
        SSL_cert_file =&gt; "/path/to/my/file.crt",
    );
    # OR
    sub SSL_key_file  { "/path/to/my/file.key" }
    sub SSL_cert_file { "/path/to/my/file.crt" }
    main-&gt;run(proto =&gt; 'ssleay');
    # OR
    main-&gt;run(
        port =&gt; [443, 8443, "80/tcp"],  # bind to two ssleay ports and one tcp
        proto =&gt; "ssleay",    # use ssleay as the default
        ipv  =&gt; "*",          # bind both IPv4 and IPv6 interfaces
        SSL_key_file  =&gt; "/path/to/my/file.key",
        SSL_cert_file =&gt; "/path/to/my/file.crt",
    );
    # OR
    main-&gt;run(port =&gt; [{
        port  =&gt; "443",
        proto =&gt; "ssleay",
        # ipv =&gt; 4, # default - only do IPv4
        SSL_key_file  =&gt; "/path/to/my/file.key",
        SSL_cert_file =&gt; "/path/to/my/file.crt",
    }, {
        port  =&gt; "8443",
        proto =&gt; "ssleay",
        ipv   =&gt; "*", # IPv4 and IPv6
        SSL_key_file  =&gt; "/path/to/my/file2.key", # separate key
        SSL_cert_file =&gt; "/path/to/my/file2.crt", # separate cert
    }]);</code></pre><h2>DESCRIPTION</h2>
<p>This module has reliably been used in situations receiving millions of hits on a single box per day. If anybody has any successes or ideas for improvement under SSLEAY, please email &lt;paul@seamons.com&gt;.</p>
<p>Protocol module for Net::Server. This module implements a secure socket layer over tcp (also known as SSL). See Net::Server::Proto.</p>
<p>If you need more customization of the SSL layer, you may want to investigate using SSL rather than SSLEAY as it uses the venerable(ish) IO::Socket::SSL.</p> <h2>PARAMETERS</h2>
<p>Currently there is support for the following:</p>
<dl> 
<dt>&quot;SSL_cert_file&quot;</dt> 
<dd>Full path to the certificate file to be used for this server. Should be in PEM format.</dd> 
<dt>&quot;SSL_key_file&quot;</dt> 
<dd>Full path to the key file to be used for this server. Should be in PEM format.</dd> 
<dt>&quot;SSL_max_getline_length&quot;</dt> 
<dd>Used during getline to only read until this many bytes are found. Default is undef which means unlimited.</dd> 
<dt>&quot;SSL_error_callback&quot;</dt> 
<dd>Should be a code ref that will be called whenever error conditions are encountered. It passes a source message and an arrayref of the errors.</dd>
</dl> <h2>METHODS</h2>
<p>This module implements most of the common file handle operations. There are some additions though:</p>
<dl> 
<dt>&quot;pending&quot;</dt> 
<dd>Returns how many bytes are in the memory buffer ready to read. This is required in order to be compatible with IO::Select::SSL and avoid infinite waiting for bytes that are already available.</dd> 
<dt>&quot;read_until&quot;</dt> 
<dd> <pre>  my $match = $sock-&gt;read_until($bytes, $end_qr);
    </pre> <p>If $bytes is defined - it will read until that many bytes are found. If $end_qr is defined, it will read until the buffer matches that RegEx. If both are defined, it will read until whichever comes first. If both are undefined, it will read until there is nothing left to read.</p> </dd> 
<dt>&quot;error&quot;</dt> 
<dd>If an error occurred during io, this method will return that error.</dd>
</dl> <h2>BUGS</h2>
<p>There are probably many.</p> <h2>LICENCE</h2>
<p>Distributed under the same terms as Net::Server</p> <h2>THANKS</h2>
<p>Thanks to Bilbo at http://devpit.org/wiki/OpenSSL_with_nonblocking_sockets_%28in_Perl%29 for documenting a more reliable way of accepting and reading SSL connections.</p>

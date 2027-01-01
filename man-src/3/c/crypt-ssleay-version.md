---
title: "Crypt::SSLeay::Version(3)"
name: "crypt-ssleay-version"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-ssleay-version/"
description: "Crypt::SSLeay::Version – Obtain OpenSSL version information"
---

<p>Crypt::SSLeay::Version – Obtain OpenSSL version information</p> <h2>SYNOPSIS</h2>
<pre><code>    use Crypt::SSLeay::Version qw(\
        openssl_built_on
        openssl_cflags
        openssl_dir
        openssl_platform
        openssl_version
        openssl_version_number
    );
    my $version = openssl_version();
    if (openssl_cflags() =~ /DOPENSSL_NO_HEARTBEATS/) {
        print "OpenSSL was compiled without heartbeats\n";
    }</code></pre><h2>SUMMARY</h2>
<p>Exposes information provided by SSLeay_version &lt;https://www.openssl.org/docs/crypto/SSLeay_version.html&gt;.</p> <h2>EXPORTS</h2>
<p>By default, the module exports nothing. You can ask for each subroutine bloew to be exported to your namespace.</p> <h2>SUBROUTINES</h2> <h3>openssl_built_on</h3>
<p>The date of the build process in the form &quot;built on: ...&quot; if available or ``built on: date not available'' otherwise.</p> <h3>openssl_cflags</h3>
<p>The compiler flags set for the compilation process in the form &quot;compiler: ...&quot; if available or &quot;compiler: information not available&quot; otherwise.</p> <h3>openssl_dir</h3>
<p>The &quot;OPENSSLDIR&quot; setting of the library build in the form &quot;OPENSSLDIR: ...&quot; if available or &quot;OPENSSLDIR: N/A&quot; otherwise.</p> <h3>openssl_platform</h3>
<p>The &quot;Configure&quot; target of the library build in the form &quot;platform: ...&quot; if available or &quot;platform: information not available&quot; otherwise.</p> <h3>openssl_version</h3>
<p>The version of the OpenSSL library including the release date.</p> <h3>openssl_version_number</h3>
<p>The value of the &quot;OPENSSL_VERSION_NUMBER&quot; macro as an unsigned integer. This value is more like a string as version information is packed into specific nibbles see &quot;crypto/opensslv.h&quot; in the OpenSSL source and &lt;https://metacpan.org/pod/OpenSSL::Versions|OpenSSL::Versions&gt; for explanation.</p> <h2>AUTHOR</h2>
<p>A. Sinan Unur &quot;&lt;nanis@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014 A. Sinan Unur.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of Artistic License 2.0 &lt;http://www.perlfoundation.org/artistic_license_2_0&gt;.</p>

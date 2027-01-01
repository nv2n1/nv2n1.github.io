---
title: "Crypt::SSLeay(3)"
name: "crypt-ssleay"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-ssleay/"
description: "Crypt::SSLeay – OpenSSL support for LWP"
---

<p>Crypt::SSLeay – OpenSSL support for LWP</p> <h2>HEARTBLEED WARNING</h2>
<p>&quot;perl Makefile.PL&quot; will display a warning if it thinks your OpenSSL might be vulnerable to the Heartbleed Bug &lt;https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2014-0160&gt;. You can, of course, go ahead and install the module, but you should be aware that your system might be exposed to an extremely serious vulnerability. This is just a heuristic based on the version reported by OpenSSL. It is entirely possible that your distrbution actually pushed a patched library, so if you have concerns, you should investigate further.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::SSL;
    use LWP::UserAgent;
    my $ua  = LWP::UserAgent-&gt;new(
        ssl_opts =&gt; { verify_hostname =&gt; 0 },
    );
    my $response = $ua-&gt;get('https://www.example.com/');
    print $response-&gt;content, "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This Perl module provides support for the HTTPS protocol under LWP, to allow an LWP::UserAgent object to perform GET, HEAD, and POST requests over encrypted socket connections. Please see LWP for more information on POST requests.</p>
<p>The &quot;Crypt::SSLeay&quot; package provides &quot;Net::SSL&quot;, which, if requested, is loaded by &quot;LWP::Protocol::https&quot; for https requests and provides the necessary SSL glue.</p>
<p>This distribution also makes following deprecated modules available:</p>

<pre>    Crypt::SSLeay::CTX
    Crypt::SSLeay::Conn
    Crypt::SSLeay::X509
</pre> <h2>DO YOU NEED Crypt::SSLeay?</h2>
<p>Starting with version 6.02 of LWP, &quot;https&quot; support was unbundled into LWP::Protocol::https. This module specifies as one of its prerequisites IO::Socket::SSL which is automatically used by LWP::UserAgent unless this preference is overridden separately. &quot;IO::Socket::SSL&quot; is a more complete implementation, and, crucially, it allows hostname verification. &quot;Crypt::SSLeay&quot; does not support this. At this point, &quot;Crypt::SSLeay&quot; is maintained to support existing software that already depends on it. However, it is possible that your software does not really depend on &quot;Crypt::SSLeay&quot;, only on the ability of &quot;LWP::UserAgent&quot; class to communicate with sites over SSL/TLS.</p>
<p>If are using version &quot;LWP&quot; 6.02 or later, and therefore have installed &quot;LWP::Protocol::https&quot; and its dependencies, and do not explicitly &quot;use&quot; &quot;Net::SSL&quot; before loading &quot;LWP::UserAgent&quot;, or override the default socket class, you are probably using &quot;IO::Socket::SSL&quot; and do not really need &quot;Crypt::SSLeay&quot;.</p>
<p>If you have both &quot;Crypt::SSLeay&quot; and &quot;IO::Socket::SSL&quot; installed, and would like to force &quot;LWP::UserAgent&quot; to use &quot;Crypt::SSLeay&quot;, you can use:</p>

<pre>    use Net::HTTPS;
    $Net::HTTPS::SSL_SOCKET_CLASS = 'Net::SSL';
    use LWP::UserAgent;
</pre>
<p>or</p>

<pre>    local $ENV{PERL_NET_HTTPS_SSL_SOCKET_CLASS} = 'Net::SSL';
    use LWP::UserAgent;
</pre>
<p>or</p>

<pre>    use Net::SSL;
    use LWP::UserAgent;
</pre> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>Specify SSL Socket Class</dt> 
<dd>$ENV{PERL_NET_HTTPS_SSL_SOCKET_CLASS} can be used to instruct &quot;LWP::UserAgent&quot; to use &quot;Net::SSL&quot; for HTTPS support rather than &quot;IO::Socket::SSL&quot;.</dd> 
<dt>Proxy Support</dt> 
<dd> <pre>    $ENV{HTTPS_PROXY} = 'http://proxy_hostname_or_ip:port';
    </pre> </dd> 
<dt>Proxy Basic Authentication</dt> 
<dd> <pre>    $ENV{HTTPS_PROXY_USERNAME} = 'username';
    $ENV{HTTPS_PROXY_PASSWORD} = 'password';
    </pre> </dd> 
<dt>SSL diagnostics and Debugging</dt> 
<dd> <pre>    $ENV{HTTPS_DEBUG} = 1;
    </pre> </dd> 
<dt>Default SSL Version</dt> 
<dd> <pre>    $ENV{HTTPS_VERSION} = '3';
    </pre> </dd> 
<dt>Client Certificate Support</dt> 
<dd> <pre>    $ENV{HTTPS_CERT_FILE} = 'certs/notacacert.pem';
    $ENV{HTTPS_KEY_FILE}  = 'certs/notacakeynopass.pem';
    </pre> </dd> 
<dt>CA cert Peer Verification</dt> 
<dd> <pre>    $ENV{HTTPS_CA_FILE}   = 'certs/ca-bundle.crt';
    $ENV{HTTPS_CA_DIR}    = 'certs/';
    </pre> </dd> 
<dt>Client PKCS12 cert support</dt> 
<dd> <pre>    $ENV{HTTPS_PKCS12_FILE}     = 'certs/pkcs12.pkcs12';
    $ENV{HTTPS_PKCS12_PASSWORD} = 'PKCS12_PASSWORD';
    </pre> </dd>
</dl> <h2>INSTALL</h2> <h3>OpenSSL</h3>
<p>You must have OpenSSL installed before compiling this module. You can get the latest OpenSSL package from &lt;https://www.openssl.org/source/&gt;. We no longer support pre-2000 versions of OpenSSL.</p>
<p>If you are building OpenSSL from source, please follow the directions included in the source package.</p> <h3>Crypt::SSLeay via Makefile.PL</h3>
<p>&quot;Makefile.PL&quot; accepts the following command line arguments:</p>
<dl> 
<dt>&quot;incpath&quot;</dt> 
<dd>Path to OpenSSL headers. Can also be specified via $ENV{OPENSSL_INCLUDE}. If the command line argument is provided, it overrides any value specified via the environment variable. Of course, you can ignore both the command line argument and the environment variable, and just add the path to your compiler specific environment variable such as &quot;CPATH&quot; or &quot;INCLUDE&quot; etc.</dd> 
<dt>&quot;libpath&quot;</dt> 
<dd>Path to OpenSSL libraries. Can also be specified via $ENV{OPENSSL_LIB}. If the command line argument is provided, it overrides any value specified by the environment variable. Of course, you can ignore both the command line argument and the environment variable and just add the path to your compiler specific environment variable such as &quot;LIBRARY_PATH&quot; or &quot;LIB&quot; etc.</dd> 
<dt>&quot;live-tests&quot;</dt> 
<dd>Use &quot;--live-tests&quot; to request tests that try to connect to an external web site, and &quot;--no-live_tests&quot; to prevent such tests from running. If you run &quot;Makefile.PL&quot; interactively, and this argument is not specified on the command line, you will be prompted for a value. <p>Default is false.</p> </dd> 
<dt>&quot;static&quot;</dt> 
<dd>Boolean. Default is false. <b>TODO</b>: Does it work?</dd> 
<dt>&quot;verbose&quot;</dt> 
<dd>Boolean. Default is false. If you pass &quot;--verbose&quot; on the command line, both &quot;Devel::CheckLib&quot; and &quot;ExtUtils::CBuilder&quot; instances will be configured to echo what they are doing.</dd>
</dl>
<p>If everything builds OK, but you get failures when during tests, ensure that &quot;LD_LIBRARY_PATH&quot; points to the location where the correct shared libraries are located.</p>
<p>If you are using a custom OpenSSL build, please keep in mind that &quot;Crypt::SSLeay&quot; must be built using the same compiler and build tools used to build &quot;perl&quot; and OpenSSL. This can be more of an issue on Windows. If you are using Active State Perl, install the MinGW package distributed by them, and build OpenSSL using that before trying to build this module. If you have built your own Perl using Microsoft SDK tools or IDEs, make sure you build OpenSSL using the same tools.</p>
<p>Depending on your OS, pre-built OpenSSL packages may be available. To get the require headers and import libraries, you may need to install a development version of your operating system's OpenSSL library package. The key is that &quot;Crypt::SSLeay&quot; makes calls to the OpenSSL library, and how to do so is specified in the C header files that come with the library. Some systems break out the header files into a separate package from that of the libraries. Once the program has been built, you don't need the headers any more.</p> <h3>Crypt::SSLeay</h3>
<p>The latest Crypt::SSLeay can be found at your nearest CPAN mirror, as well as &lt;https://metacpan.org/pod/Crypt::SSLeay&gt;.</p>
<p>Once you have downloaded it, &quot;Crypt::SSLeay&quot; installs easily using the standard build process:</p>

<pre>    $ perl Makefile.PL
    $ make
    $ make test
    $ make install
</pre>
<p>or</p>

<pre>    $ cpanm Crypt::SSLeay
</pre>
<p>If you have OpenSSL headers and libraries in nonstandard locations, you can use</p>

<pre>    $ perl Makefile.PL --incpath=... --libpath=...
</pre>
<p>If you would like to use &quot;cpanm&quot; with such custom locations, you can do</p>

<pre>    $ OPENSSL_INCLUDE=... OPENSSL_LIB=... cpanm Crypt::SSLeay
</pre>
<p>For example, on OS X (Mac) with Homebrew:</p>

<pre>    $ brew install openssl
    $ OPENSSL_INCLUDE=$(brew --prefix openssl)/include OPENSSL_LIB=$(brew --prefix openssl)/lib cpanm Crypt::SSLeay
</pre>
<p>or, on Windows,</p>

<pre>    &gt; set OPENSSL_INCLUDE=...
    &gt; set OPENSSL_LIB=...
    &gt; cpanm Crypt::SSLeay
</pre>
<p>If you are on Windows, and using a MinGW distribution bundled with ActiveState Perl or Strawberry Perl, you would use &quot;dmake&quot; rather than &quot;make&quot;. If you are using Microsoft's build tools, you would use &quot;nmake&quot;.</p>
<p>For unattended (batch) installations, to be absolutely certain that <i>Makefile.PL</i> does not prompt for questions on STDIN, set the environment variable &quot;PERL_MM_USE_DEFAULT=1&quot; as with any CPAN module built using ExtUtils::MakeMaker.</p>
<p><i>VMS</i></p>
<p>I do not have any experience with VMS. If OpenSSL headers and libraries are not in standard locations searched by your build system by default, please set things up so that they are. If you have generic instructions on how to do it, please open a ticket on RT with the information so I can add it to this document.</p> <h2>PROXY SUPPORT</h2>
<p>LWP::UserAgent and Crypt::SSLeay have their own versions of proxy support. Please read these sections to see which one is appropriate.</p> <h3>LWP::UserAgent proxy support</h3>
<p>&quot;LWP::UserAgent&quot; has its own methods of proxying which may work for you and is likely to be incompatible with &quot;Crypt::SSLeay&quot; proxy support. To use &quot;LWP::UserAgent&quot; proxy support, try something like:</p>

<pre>    my $ua = LWP::UserAgent-&gt;new;
    $ua-&gt;proxy([qw( https http )], &quot;$proxy_ip:$proxy_port&quot;);
</pre>
<p>At the time of this writing, libwww v5.6 seems to proxy https requests fine with an Apache <i>mod_proxy</i> server. It sends a line like:</p>

<pre>    GET https://www.example.com HTTP/1.1
</pre>
<p>to the proxy server, which is not the &quot;CONNECT&quot; request that some proxies would expect, so this may not work with other proxy servers than <i>mod_proxy</i>. The &quot;CONNECT&quot; method is used by &quot;Crypt::SSLeay&quot;'s internal proxy support.</p> <h3>Crypt::SSLeay proxy support</h3>
<p>For native &quot;Crypt::SSLeay&quot; proxy support of https requests, you need to set the environment variable &quot;HTTPS_PROXY&quot; to your proxy server and port, as in:</p>

<pre>    # proxy support
    $ENV{HTTPS_PROXY} = 'http://proxy_hostname_or_ip:port';
    $ENV{HTTPS_PROXY} = '127.0.0.1:8080';
</pre>
<p>Use of the &quot;HTTPS_PROXY&quot; environment variable in this way is similar to &quot;LWP::UserAgent-&quot;<b>env_proxy()</b>&gt; usage, but calling that method will likely override or break the &quot;Crypt::SSLeay&quot; support, so do not mix the two.</p>
<p>Basic auth credentials to the proxy server can be provided this way:</p>

<pre>    # proxy_basic_auth
    $ENV{HTTPS_PROXY_USERNAME} = 'username';
    $ENV{HTTPS_PROXY_PASSWORD} = 'password';
</pre>
<p>For an example of LWP scripting with &quot;Crypt::SSLeay&quot; native proxy support, please look at the <i>eg/lwp-ssl-test</i> script in the &quot;Crypt::SSLeay&quot; distribution.</p> <h2>CLIENT CERTIFICATE SUPPORT</h2>
<p>Client certificates are supported. PEM encoded certificate and private key files may be used like this:</p>

<pre>    $ENV{HTTPS_CERT_FILE} = 'certs/notacacert.pem';
    $ENV{HTTPS_KEY_FILE}  = 'certs/notacakeynopass.pem';
</pre>
<p>You may test your files with the <i>eg/net-ssl-test</i> program, bundled with the distribution, by issuing a command like:</p>

<pre>    perl eg/net-ssl-test -cert=certs/notacacert.pem \
        -key=certs/notacakeynopass.pem -d GET $HOST_NAME
</pre>
<p>Additionally, if you would like to tell the client where the CA file is, you may set these.</p>

<pre>    $ENV{HTTPS_CA_FILE} = &quot;some_file&quot;;
    $ENV{HTTPS_CA_DIR}  = &quot;some_dir&quot;;
</pre>
<p>Note that, if specified, $ENV{HTTPS_CA_FILE} must point to the actual certificate file. That is, $ENV{HTTPS_CA_DIR} is *not* the path were $ENV{HTTPS_CA_FILE} is located.</p>
<p>For certificates in $ENV{HTTPS_CA_DIR} to be picked up, follow the instructions on &lt;http://www.openssl.org/docs/ssl/SSL_CTX_load_verify_locations.html&gt;</p>
<p>There is no sample CA cert file at this time for testing, but you may configure <i>eg/net-ssl-test</i> to use your CA cert with the -CAfile option.</p>
<p>(TODO: then what is the <i>./certs</i> directory in the distribution?)</p> <h3>Creating a test certificate</h3>
<p>To create simple test certificates with OpenSSL, you may run the following command:</p>

<pre>    openssl req -config /usr/local/openssl/openssl.cnf \
        -new -days 365 -newkey rsa:1024 -x509 \
        -keyout notacakey.pem -out notacacert.pem
</pre>
<p>To remove the pass phrase from the key file, run:</p>

<pre>    openssl rsa -in notacakey.pem -out notacakeynopass.pem
</pre> <h3>PKCS12 support</h3>
<p>The directives for enabling use of PKCS12 certificates is:</p>

<pre>    $ENV{HTTPS_PKCS12_FILE}     = 'certs/pkcs12.pkcs12';
    $ENV{HTTPS_PKCS12_PASSWORD} = 'PKCS12_PASSWORD';
</pre>
<p>Use of this type of certificate takes precedence over previous certificate settings described.</p>
<p>(TODO: unclear? Meaning &quot;the presence of this type of certificate&quot;?)</p> <h2>SSL versions</h2>
<p>&quot;Crypt::SSLeay&quot; tries very hard to connect to <i>any</i> SSL web server accommodating servers that are buggy, old or simply not standards-compliant. To this effect, this module will try SSL connections in this order:</p>
<dl> 
<dt>SSL v23</dt> 
<dd>should allow v2 and v3 servers to pick their best type</dd> 
<dt>SSL v3</dt> 
<dd>best connection type</dd> 
<dt>SSL v2</dt> 
<dd>old connection type</dd>
</dl>
<p>Unfortunately, some servers seem not to handle a reconnect to SSL v3 after a failed connect of SSL v23 is tried, so you may set before using LWP or Net::SSL:</p>

<pre>    $ENV{HTTPS_VERSION} = 3;
</pre>
<p>to force a version 3 SSL connection first. At this time only a version 2 SSL connection will be tried after this, as the connection attempt order remains unchanged by this setting.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Many thanks to the following individuals who helped improve &quot;Crypt-SSLeay&quot;:</p>
<p><i>Gisle Aas</i> for writing this module and many others including libwww, for perl. The web will never be the same :)</p>
<p><i>Ben Laurie</i> deserves kudos for his excellent patches for better error handling, SSL information inspection, and random seeding.</p>
<p><i>Dongqiang Bai</i> for host name resolution fix when using a proxy.</p>
<p><i>Stuart Horner</i> of Core Communications, Inc. who found the need for building &quot;--shared&quot; OpenSSL libraries.</p>
<p><i>Pavel Hlavnicka</i> for a patch for freeing memory when using a pkcs12 file, and for inspiring more robust read() behavior.</p>
<p><i>James Woodyatt</i> is a champ for finding a ridiculous memory leak that has been the bane of many a Crypt::SSLeay user.</p>
<p><i>Bryan Hart</i> for his patch adding proxy support, and thanks to <i>Tobias</i> <i>Manthey</i> for submitting another approach.</p>
<p><i>Alex Rhomberg</i> for Alpha linux ccc patch.</p>
<p><i>Tobias Manthey</i> for his patches for client certificate support.</p>
<p><i>Daisuke Kuroda</i> for adding PKCS12 certificate support.</p>
<p><i>Gamid Isayev</i> for CA cert support and insights into error messaging.</p>
<p><i>Jeff Long</i> for working through a tricky CA cert SSLClientVerify issue.</p>
<p><i>Chip Turner</i> for a patch to build under perl 5.8.0.</p>
<p><i>Joshua Chamas</i> for the time he spent maintaining the module.</p>
<p><i>Jeff Lavallee</i> for help with alarms on read failures (CPAN bug #12444).</p>
<p><i>Guenter Knauf</i> for significant improvements in configuring things in Win32 and Netware lands and Jan Dubois for various suggestions for improvements.</p>
<p>and <i>many others</i> who provided bug reports, suggestions, fixes and patches.</p>
<p>If you have reported a bug or provided feedback, and you would like to be mentioned by name in this section, please file request on rt.cpan.org &lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Crypt-SSLeay&gt;.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Net::SSL</dt> 
<dd>If you have downloaded this distribution as of a dependency of another distribution, it's probably due to this module (which is included in this distribution).</dd> 
<dt>Net::SSLeay</dt> 
<dd>Net::SSLeay provides access to the OpenSSL API directly from Perl. See &lt;https://metacpan.org/pod/Net::SSLeay/&gt;.</dd> 
<dt>Building OpenSSL on 64-bit Windows 8.1 Pro using SDK tools</dt> 
<dd>My blog post &lt;http://blog.nu42.com/2014/04/building-openssl-101g-on-64-bit-windows.html&gt; might be helpful.</dd>
</dl> <h2>SUPPORT</h2>
<p>For issues related to using of &quot;Crypt::SSLeay&quot; &amp; &quot;Net::SSL&quot; with Perl's LWP, please send email to &quot;libwww@perl.org&quot;.</p>
<p>For OpenSSL or general SSL support, including issues associated with building and installing OpenSSL on your system, please email the OpenSSL users mailing list at &quot;openssl-users@openssl.org&quot;. See &lt;http://www.openssl.org/support/community.html&gt; for other mailing lists and archives.</p>
<p>Please report all bugs using rt.cpan.org &lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Crypt-SSLeay&gt;.</p> <h2>AUTHORS</h2>
<p>This module was originally written by Gisle Aas, and was subsequently maintained by Joshua Chamas, David Landgren, brian d foy and Sinan Unur.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2010-2014 A. Sinan Unur</p>
<p>Copyright (c) 2006-2007 David Landgren</p>
<p>Copyright (c) 1999-2003 Joshua Chamas</p>
<p>Copyright (c) 1998 Gisle Aas</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of Artistic License 2.0 (see &lt;http://www.perlfoundation.org/artistic_license_2_0&gt;).</p>

---
title: "POE::Filter::SSL(3)"
name: "poe-filter-ssl"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-filter-ssl/"
description: "POE::Filter::SSL – The easiest and flexiblest way to SSL in POE!"
---

<p>POE::Filter::SSL – The easiest and flexiblest way to SSL in POE!</p> <h2>VERSION</h2>
<p>Version 0.41</p> <h2>DESCRIPTION</h2>
<p>This module allows one to secure connections of <i>POE::Wheel::ReadWrite</i> with OpenSSL by a <i>POE::Filter</i> object, and behaves (beside of SSLing) as <i>POE::Filter::Stream</i>.</p>
<p><i>POE::Filter::SSL</i> can be added, switched and removed during runtime, for example if you want to initiate SSL (see the <i>SSL on an established connection</i> example in <i>SYNOPSIS</i>) on an already established connection. You are able to combine <i>POE::Filter::SSL</i> with other filters, for example have a HTTPS server together with <i>POE::Filter::HTTPD</i> (see the <i>HTTPS-Server</i> example in <i>SYNOPSIS</i>).</p>
<p><i>POE::Filter::SSL</i> is based on <i>Net::SSLeay</i>, but got two XS functions which <i>Net::SSLeay</i> is missing.</p>
<dl> 
<dt><b>Features</b></dt> 

</dl> <p>Full non-blocking processing</p><p>No use of sockets at all</p>
<p>Server and client mode</p>
<p>Optional client certificate verification</p>
<p>Allows one to accept connections with invalid or missing client certificate and return custom error data</p>
<p>CRL check of client certificates</p>
<p>Retrieve client certificate details (subject name, issuer name, certificate serial)</p> 
<dl> 
<dt><b>Upcoming Features</b></dt> 

</dl> <p>Direct cipher encryption without SSL or TLS protocol, for example with static AES encryption</p>  <h2>SYNOPSIS</h2>
<p>By default POE::Filter::SSL acts as a SSL server. To use it in client mode you just have to set the client option of new().</p><dl> 
<dt>TCP-Client</dt> 
<dd> <pre>  #!perl
  use warnings;
  use strict;
  use POE qw(Component::Client::TCP Filter::SSL);
  POE::Component::Client::TCP-&gt;new(
    RemoteAddress =&gt; &quot;yahoo.com&quot;,
    RemotePort    =&gt; 443,
    Filter        =&gt; [ &quot;POE::Filter::SSL&quot;, client =&gt; 1 ],
    Connected     =&gt; sub {
      $_[HEAP]{server}-&gt;put(&quot;HEAD /\r\n\r\n&quot;);
    },
    ServerInput   =&gt; sub {
      print &quot;from server: &quot;.$_[ARG0].&quot;\n&quot;;
    },
  );
  POE::Kernel-&gt;run();
  exit;
    </pre> </dd> 
<dt>TCP-Server</dt> 
<dd> <pre>  #!perl
  use warnings;
  use strict;
  use POE qw(Component::Server::TCP);
  POE::Component::Server::TCP-&gt;new(
    Port =&gt; 443,
    ClientFilter =&gt; [ &quot;POE::Filter::SSL&quot;, crt =&gt; 'server.crt', key =&gt; 'server.key' ],
    ClientConnected =&gt; sub {
      print &quot;got a connection from $_[HEAP]{remote_ip}\n&quot;;
      $_[HEAP]{client}-&gt;put(&quot;Smile from the server!\r\n&quot;);
    },
    Alias =&gt; &quot;tcp&quot;,
    ClientInput =&gt; sub {
      my ($kernel, $session, $heap) = @_[KERNEL, SESSION, HEAP];
      $_[HEAP]{client}-&gt;put(&quot;You sent:\r\n&quot;.$_[ARG0]);
      $_[KERNEL]-&gt;yield(&quot;shutdown&quot;);
    },
  );
  POE::Kernel-&gt;run;
  exit;
    </pre> </dd> 
<dt>HTTPS-Server</dt> 
<dd> <pre>  use POE::Filter::SSL::PreFilter
  use POE::Filter::SSL;
  use POE::Component::Server::HTTP;
  use HTTP::Status;
  my $aliases = POE::Component::Server::HTTP-&gt;new(
    Port =&gt; 443,
    ContentHandler =&gt; {
      '/' =&gt; \&amp;handler,
      '/dir/' =&gt; sub { return; },
      '/file' =&gt; sub { return; }
    },
    Headers =&gt; { Server =&gt; 'My Server' },
    PreFilter =&gt; POE::Filter::SSL-&gt;new(
      crt    =&gt; 'server.crt',
      key    =&gt; 'server.key',
      cacrt  =&gt; 'ca.crt'
    )
  );
  sub handler {
    my ($request, $response) = @_;
    $response-&gt;code(RC_OK);
    $response-&gt;content(&quot;Hi, you fetched &quot;. $request-&gt;uri);
    return RC_OK;
  }
  POE::Kernel-&gt;run();
  POE::Kernel-&gt;call($aliases-&gt;{httpd}, &quot;shutdown&quot;);
  # next line isn't really needed
  POE::Kernel-&gt;call($aliases-&gt;{tcp}, &quot;shutdown&quot;);
    </pre> </dd>
</dl><h3>SSL on an established connection</h3><dl> 
<dt>Advanced Example</dt> 
<dd>This example is an IMAP-Relay which forwards the connections to a IMAP server by username. It allows one the unencrypted transfer on port 143, with the option of SSL on the established connection (STARTTLS). On port 993 it allows one to do direct SSL. <p>Tested with Thunderbird version 3.0.5.</p>  <pre>  #!perl
  use warnings;
  use strict;
  use POE qw(Component::Server::TCP Component::Client::TCP Filter::SSL Filter::Stream);
  my $defaultImapServer = &quot;not.existing.de&quot;;
  my $usernameToImapServer = {
    user1 =&gt; 'mailserver1.domain.de',
    user2 =&gt; 'mailserver2.domain.de',
    # ...
  };
  POE::Component::Server::TCP-&gt;new(
    Port =&gt; 143,
    ClientFilter =&gt; &quot;POE::Filter::Stream&quot;,
    ClientDisconnected =&gt; \&amp;disconnect,
    ClientConnected =&gt; \&amp;connected,
    ClientInput =&gt; \&amp;handleInput,
    InlineStates =&gt; {
      send_stuff =&gt; \&amp;send_stuff,
      _child =&gt; \&amp;child
    }
  );
  POE::Component::Server::TCP-&gt;new(
    Port =&gt; 993,
    ClientFilter =&gt; [ &quot;POE::Filter::SSL&quot;, crt =&gt; 'server.crt', key =&gt; 'server.key' ],
    ClientConnected =&gt; \&amp;connected,
    ClientDisconnected =&gt; \&amp;disconnect,
    ClientInput =&gt; \&amp;handleInput,
    InlineStates =&gt; {
      send_stuff =&gt; \&amp;send_stuff,
      _child =&gt; \&amp;child
    }
  );
  sub disconnect {
    my ($kernel, $session, $heap) = @_[KERNEL, SESSION, HEAP];
    logevent('server got disconnect', $session);
    $kernel-&gt;post($heap-&gt;{client_id} =&gt; &quot;shutdown&quot;);
  }
  sub connected {
    my ($kernel, $session, $heap) = @_[KERNEL, SESSION, HEAP];
    logevent(&quot;got a connection from &quot;.$heap-&gt;{remote_ip}, $session);
    $heap-&gt;{client}-&gt;put(&quot;* OK [CAPABILITY IMAP4rev1 UIDPLUS CHILDREN NAMESPACE THREAD=ORDEREDSUBJECT THREAD=REFERENCES SORT QUOTA IDLE ACL ACL2=UNION STARTTLS] IMAP Relay v0.1 ready.\r\n&quot;);
  }
  sub send_stuff {
    my ($heap, $stuff, $session) = @_[HEAP, ARG0, SESSION];
    logevent(&quot;-&gt; &quot;.length($stuff).&quot; Bytes&quot;, $session);
    (defined($heap-&gt;{client})) &amp;&amp; (ref($heap-&gt;{client}) eq &quot;POE::Wheel::ReadWrite&quot;) &amp;&amp;
    $heap-&gt;{client}-&gt;put($stuff);
  }
  sub child {
    my ($heap, $child_op, $child) = @_[HEAP, ARG0, ARG1];
    if ($child_op eq &quot;create&quot;) {
      $heap-&gt;{client_id} = $child-&gt;ID;
    }
  }
  sub handleInput {
    my ($kernel, $session, $heap, $input) = @_[KERNEL, SESSION, HEAP, ARG0];
    if($heap-&gt;{forwarding}) {
      return $kernel-&gt;yield(&quot;shutdown&quot;) unless (defined($heap-&gt;{client_id}));
      $kernel-&gt;post($heap-&gt;{client_id} =&gt; send_stuff =&gt; $input);
    } elsif ($input =~ /^(\d+)\s+STARTTLS[\r\n]+/i) {
      $_[HEAP]{client}-&gt;put($1.&quot; OK Begin SSL/TLS negotiation now.\r\n&quot;);
      logevent(&quot;SSLing now...&quot;, $session);
      $_[HEAP]{client}-&gt;set_filter(POE::Filter::SSL-&gt;new(crt =&gt; 'server.crt', key =&gt; 'server.key'));
    } elsif ($input =~ /^(\d+)\s+CAPABILITY[\r\n]+/i) {
      $_[HEAP]{client}-&gt;put(&quot;* CAPABILITY IMAP4rev1 UIDPLUS CHILDREN NAMESPACE THREAD=ORDEREDSUBJECT THREAD=REFERENCES SORT QUOTA IDLE ACL ACL2=UNION STARTTLS\r\n&quot;);
      $_[HEAP]{client}-&gt;put($1.&quot; OK CAPABILITY completed\r\n&quot;);
    } elsif ($input =~ /^(\d+)\s+login\s+\&quot;(\S+)\&quot;\s+\&quot;(\S+)\&quot;[\r\n]+/i) {
      my $username = $2;
      my $pass = $3;
      logevent(&quot;login of user &quot;.$username, $session);
      spawn_client_side($username, $input);
      $heap-&gt;{forwarding}++;
    } else {
      logevent(&quot;unknown command before login, disconnecting.&quot;, $session);
      return $kernel-&gt;yield(&quot;shutdown&quot;);
    }
  }
  sub spawn_client_side {
    my $username = shift;
    POE::Component::Client::TCP-&gt;new(
      RemoteAddress =&gt; $usernameToImapServer-&gt;{$username} || $defaultImapServer,
      RemotePort    =&gt; 143,
      Filter =&gt; &quot;POE::Filter::Stream&quot;,
      Started       =&gt; sub {
        $_[HEAP]-&gt;{server_id} = $_[SENDER]-&gt;ID;
        $_[HEAP]-&gt;{buf} = $_[ARG0];
        $_[HEAP]-&gt;{skip} = 0;
      },
      Connected =&gt; sub {
        my ($heap, $session) = @_[HEAP, SESSION];
        logevent('client connected', $session);
        $heap-&gt;{server}-&gt;put($heap-&gt;{buf});
        delete $heap-&gt;{buf};
      },
      ServerInput =&gt; sub {
        my ($kernel, $heap, $session, $input) = @_[KERNEL, HEAP, SESSION, ARG0];
        #logevent('client got input', $session, $input);
        $kernel-&gt;post($heap-&gt;{server_id} =&gt; send_stuff =&gt; $input) if ($heap-&gt;{skip}++);
      },
      Disconnected =&gt; sub {
        my ($kernel, $heap, $session) = @_[KERNEL, HEAP, SESSION];
        logevent('client disconnected', $session);
        $kernel-&gt;post($heap-&gt;{server_id} =&gt; 'shutdown');
      },
      InlineStates =&gt; {
        send_stuff =&gt; sub {
          my ($heap, $stuff, $session) = @_[HEAP, ARG0, SESSION];
          logevent(&quot;&lt;- &quot;.length($stuff).&quot; Bytes&quot;, $session);
          (defined($heap-&gt;{server})) &amp;&amp; (ref($heap-&gt;{server}) eq &quot;POE::Wheel::ReadWrite&quot;) &amp;&amp; 
          $heap-&gt;{server}-&gt;put($stuff);
        },
      },
      Args =&gt; [ shift ]
    );
  }
  sub logevent {
    my ($state, $session, $arg) = @_;
    my $id = $session-&gt;ID();
    print &quot;session $id $state &quot;;
    print &quot;: $arg&quot; if (defined $arg);
    print &quot;\n&quot;;
  }
  POE::Kernel-&gt;run;
    </pre> </dd>
</dl><h3>Client certificate verification</h3><dl> 
<dt>Advanced Example</dt> 
<dd>The following example implements a HTTPS server with client certificate verification, which shows details about the verified client certificate.  <pre>  #!perl
  use strict;
  use warnings;
  use Socket;
  use POE qw(
    Wheel::SocketFactory
    Wheel::ReadWrite
    Driver::SysRW
    Filter::SSL
    Filter::Stackable
    Filter::HTTPD
  );
  POE::Session-&gt;create(
    inline_states =&gt; {
      _start       =&gt; sub {
        my $heap = $_[HEAP];
        $heap-&gt;{listener} = POE::Wheel::SocketFactory-&gt;new(
          BindAddress  =&gt; '0.0.0.0',
          BindPort     =&gt; 443,
          Reuse        =&gt; 'yes',
          SuccessEvent =&gt; 'socket_birth',
          FailureEvent =&gt; '_stop',
        );
      },
      _stop =&gt; sub {
        delete $_[HEAP]-&gt;{listener};
      },
      socket_birth =&gt; sub {
        my ($socket) = $_[ARG0];
        POE::Session-&gt;create(
          inline_states =&gt; {
            _start       =&gt; sub {
              my ($heap, $kernel, $connected_socket, $address, $port) = @_[HEAP, KERNEL, ARG0, ARG1, ARG2];
              $heap-&gt;{sslfilter} = POE::Filter::SSL-&gt;new(
                 crt    =&gt; 'server.crt',
                 key    =&gt; 'server.key',
                 cacrt  =&gt; 'ca.crt',
                 cipher =&gt; 'DHE-RSA-AES256-GCM-SHA384:AES256-SHA',
                 #cacrl  =&gt; 'ca.crl', # Uncomment this, if you have a CRL file.
                 debug  =&gt; 1,
                 clientcert =&gt; 1
              );
              $heap-&gt;{socket_wheel} = POE::Wheel::ReadWrite-&gt;new(
                Handle     =&gt; $connected_socket,
                Driver     =&gt; POE::Driver::SysRW-&gt;new(),
                Filter     =&gt; POE::Filter::Stackable-&gt;new(Filters =&gt; [
                  $heap-&gt;{sslfilter},
                  POE::Filter::HTTPD-&gt;new()
                ]),
                InputEvent =&gt; 'socket_input',
                ErrorEvent =&gt; '_stop',
              );
            },
            socket_input =&gt; sub {
              my ($kernel, $heap, $buf) = @_[KERNEL, HEAP, ARG0];
              my (@certid) = ($heap-&gt;{sslfilter}-&gt;clientCertIds());
              my $content = '';
              if ($heap-&gt;{sslfilter}-&gt;clientCertValid()) {
                $content .= &quot;Hello &lt;font color=green&gt;valid&lt;/font&gt; client Certifcate:&quot;;
              } else {
                $content .= &quot;None or &lt;font color=red&gt;invalid&lt;/font&gt; client certificate:&quot;;
              }
              $content .= &quot;&lt;hr&gt;&quot;;
              foreach my $certid (@certid) {
                $certid = $certid ? $certid-&gt;[0].&quot;&lt;br&gt;&quot;.$certid-&gt;[1].&quot;&lt;br&gt;SERIAL=&quot;.$heap-&gt;{sslfilter}-&gt;hexdump($certid-&gt;[2]) : 'No client certificate';
                $content .= $certid.&quot;&lt;hr&gt;&quot;;
              }
              $content .= &quot;Your URL was: &quot;.$buf-&gt;uri.&quot;&lt;hr&gt;&quot;
                if (ref($buf) eq &quot;HTTP::Request&quot;);
              $content .= localtime(time());
              my $response = HTTP::Response-&gt;new(200);
              $response-&gt;push_header('Content-type', 'text/html');
              $response-&gt;content($content);
              $heap-&gt;{socket_wheel}-&gt;put($response);
              $kernel-&gt;delay(_stop =&gt; 1);
            },
            _stop =&gt; sub {
              delete $_[HEAP]-&gt;{socket_wheel};
            }
          },
          args =&gt; [$socket],
        );
      }
    }
  );
  $poe_kernel-&gt;run();
    </pre> </dd>
</dl><h2>FUNCTIONS</h2>
<dl> 
<dt><b>new(option =</b> value, option =&gt; value, option...)&gt;</dt> 
<dd>Returns a new <i>POE::Filter::SSL</i> object. It accepts the following options:</dd>
</dl> <dl> 
<dt>client</dt> 
<dd>By default <i>POE::Filter::SSL</i> acts as a SSL server. To use it in client mode, you have to set this option.</dd> 
<dt>crt{mem}</dt> 
<dd>The certificate file (.crt) for the server, a client certificate in client mode. <p>You are able to pass the already inmemory crt file as scalar via <i>crtmem</i>.</p> </dd> 
<dt>key{mem}</dt> 
<dd>The key file (.key) of the certificate (see <i>crt</i> above). <p>You are able to pass the already inmemory key file as scalar via <i>keymem</i>.</p> </dd> 
<dt>cacrt{mem}</dt> 
<dd>The ca certificate file (ca.crt), which is used to verificate the client certificates against a CA. You can store multiple ca in one file, all of them gets imported. <p>You are able to pass the already inmemory cacrt file as scalar via <i>cacrtmem</i> or as an array ref of scalars, if you have multiple ca.</p> </dd> 
<dt>caverifydepth</dt> 
<dd>By default the ca verify depth is 5, you can override this via this option.</dd> 
<dt>chain</dt> 
<dd>Chain certificate, you need it for example for startssl.org which needs a intermedia certificates. Here you can configure it. You can generate this the following way: <p>cat client.crt intermediate.crt ca.crt &gt; chain.pem</p> <p>In this case, you normalyly have no <i>key</i> and <i>crt</i> option. Currently it is not possible to pass this inmemory, only by file.</p> </dd> 
<dt>cacrl</dt> 
<dd>Configures a CRL (ca.crl) against the client certificate is verified by <b><i>clientCertValid()</i></b><i></i>.</dd> 
<dt>dhcert{mem}</dt> 
<dd>If you want to enable perfect forward secrecy, here you can enable Diffie-Hellman. You just have to create a dhparam file and there here the path to the path/to/FILENAME.pem where your Diffie-Hellman (pem format) stays. <p>openssl dhparam -check -text -5 2048 -out path/to/FILENAME.pem</p> <p>You are able to pass the already inmemory dhparam file as scalar(string) via <i>dhcertmem</i>.</p> </dd> 
<dt>clientcert</dt> 
<dd>Only in server mode: Request during ssl handshake from the client a client certificate. <p><b>WARNING:</b> If the client provides an untrusted or no client certificate, the connection is <b>not</b> failing. You have to ask <b><i>clientCertValid()</i></b><i></i> if the certificate is valid!</p> </dd> 
<dt>sni</dt> 
<dd>Allows one to set the SNI hostname indication in first packet of handshake. See https://de.wikipedia.org/wiki/Server_Name_Indication</dd> 
<dt>tls</dt> 
<dd>Force in the handshake the use of tls, disables support for the obsolete SSL handshake.</dd> 
<dt>tls1_2</dt> 
<dd>Force in the handshake the use of tls in version 1.2, disables support for the obsolete SSL handshake.</dd> 
<dt>nohonor</dt> 
<dd>By default, as server, <i>POE::Filter:SSL</i> sets the option <i>SSL_OP_CIPHER_SERVER_PREFERENCE</i>. For more information you may google the pendant of apache <i>SSLHonorCipherOrder</i>. <p>To flip back to the old behaviour, not setting this option, you can set nohonor.</p> </dd> 
<dt>cipher</dt> 
<dd>Specify which ciphers are allowed for the synchronous encrypted transfer of the data over the ssl connection. <p>Example:</p>  <pre>  cipher =&gt; 'DHE-RSA-AES256-GCM-SHA384:AES256-SHA'
    </pre> </dd> 
<dt>blockbadclientcert</dt> 
<dd>Let OpenSSL deny the connection if there is no client certificate. <p><b>WARNING:</b> If the client is listed in the CRL file or an invalid client certifiate has been sent, the connection will be established! You have to ask <b><i>clientCertValid()</i></b><i></i> if you have the <i>crl</i> option set on <i></i><b><i>new()</i></b><i></i>, otherwise to ask <i></i><b><i>clientCertNotOnCRL()</i></b><i></i> if the certificate is listed on your CRL file!</p> </dd> 
<dt>ignoreVerifyErrors</dt> 
<dd><b>WARNING:</b> Before using this option, you should be realy sure that you know what you are doing! <p>Specify to ignore specific errors on verifying the certificate chain: This is for example useful to be able to fetch the time from via secure and trusted TLS connection. In this case, your time is wrong, so must ignore time errors, which are 9: X509_V_ERR_CERT_NOT_YET_VALID (certificate is not yet valid) and 10: X509_V_ERR_CERT_HAS_EXPIRED (certificate has expired).</p> <p>The list of errors you can ignore can be found on the documentation:</p> <p>&lt;https://wiki.openssl.org/index.php/<b>Manual:Verify</b>(1)&gt;</p> <p>Example:</p>  <pre>  ignoreVerifyErrors =&gt; [ 9, 10, ]
    </pre> </dd>
</dl> 
<dl> 
<dt>handshakeDone(options)</dt> 
<dd>Returns <i>true</i> if the handshake is done and all data for handshake has been written out. It accepts the following options:</dd>
</dl> <dl> 
<dt>ignorebuf</dt> 
<dd>Returns <i>true</i> if OpenSSL has established the connection, regardless if all data has been written out. This is needed if you want to exchange the Filter of <i>POE::Wheel::ReadWrite</i> before the first data comes in. This option have been only used by <b><i>doHandshake()</i></b><i></i> to be able to add new filters before first cleartext data to be processed gets in.</dd>
</dl> 
<dl> 
<dt>clientCertNotOnCRL($file)</dt> 
<dd>Verifies if the serial of the client certificate is not contained in the CRL $file. No file caching is done, each call opens the file again. <p><b>WARNING:</b> If your CRL file is missing, can not be opened is empty or has no blocked certificate at all in it, then every call will get blocked!</p> </dd> 
<dt><b>clientCertIds()</b></dt> 
<dd>Returns an array of every certificate found by OpenSSL. Each element is again a array. The first element is the value of <i>X509_get_subject_name</i>, second is the value of <i>X509_get_issuer_name</i> and third element is the serial of the certificate in binary form. You have to use <b><i>split()</i></b><i></i> and <i></i><b><i>ord()</i></b><i></i>, or the <i></i><b><i>hexdump()</i></b><i></i> function, to convert it to a readable form. <p>Example:</p>  <pre>  my ($certid) = ($heap-&gt;{sslfilter}-&gt;clientCertIds());
  $certid = $certid ? $certid-&gt;[0].&quot;&lt;br&gt;&quot;.$certid-&gt;[1].&quot;&lt;br&gt;SERIAL=&quot;.$heap-&gt;{sslfilter}-&gt;hexdump($certid-&gt;[2]) : 'No client certificate';
    </pre> </dd> 
<dt><b>getCipher()</b></dt> 
<dd>Returns the used cryptographic algorithm and length. <p>Example:</p>  <pre>  $sslfilter-&gt;getCipher()
    </pre> </dd> 
<dt><b>clientCertValid()</b></dt> 
<dd>Returns <i>true</i> if there is a client certificate that is valid. It also tests against the CRL, if you have the <i>cacrl</i> option set on <b><i>new()</i></b><i></i>.</dd> 
<dt>doHandshake($readWrite, $filter, $filter, ...) !!!REMOVED!!!</dt> 
<dd><b>WARNING:</b> POE::Filter:SSL now is able to do the ssh handshake now without any helpers. Because of this, this function has been removed! <p>Allows one to add filters after the ssl handshake. It has to be called in the input handler, and needs the passing of the <i>POE::Wheel::ReadWhile</i> object. If it returns false, you have to return from the input handler.</p> <p>See the <i>HTTPS-Server</i>, <i>SSL on an established connection</i> and <i>Client certificate verification</i> examples in <i>SYNOPSIS</i></p> </dd> 
<dt><b>clientCertExists()</b></dt> 
<dd>Returns <i>true</i> if there is a client certificate, that might be untrusted. <p><b>WARNING:</b> If the client provides an untrusted client certificate a client certificate that is listed in CRL, this function returns <i>true</i>. You have to ask <b><i>clientCertValid()</i></b><i></i> if the certificate is valid!</p> </dd> 
<dt>errorhandler</dt> 
<dd>By default, every ssl error is escalated via carp. You may change this behaviour via this option to:</dd>
</dl> <dl> 
<dt>&quot;ignore&quot;</dt> 
<dd>Do not report any error.</dd> 
<dt><i>CODE</i></dt> 
<dd>Setting errorhandler to a reference of a function allows one to be called it callback function with the following options: <p>ARG1: POE:SSL::Filter instance</p> <p>ARG2: Ref on a Hash with the following keys:</p>  <pre>  ret        The return code of Net::SSLeay::connect (client) or Net::SSLeay::accept (server)
  ssl        The SSL context (SSL_CTX)
  msg        The error message as text, as normally reported via carp
  get_error  The error code of get_error the ssl context
  error      The error code of get_error without context
    </pre> </dd> 
<dt>&quot;carp&quot; (or undef)</dt> 
<dd>Do Carp/carp on error.</dd> 
<dt>&quot;confess&quot;</dt> 
<dd>Do Carp/confess (stacktrace) on error.</dd> 
<dt>&quot;carponetime&quot;</dt> 
<dd>Report carp for one occurrence only one time - over all!</dd>
</dl> 
<dl> 
<dt>debug</dt> 
<dd>Shows debug messages of <b><i>clientCertNotOnCRL()</i></b><i></i>.</dd> 
<dt>hexdump($string)</dt> 
<dd>Returns string data in hex format. <p>Example:</p>  <pre>  perl -e 'use POE::Filter::SSL; print POE::Filter::SSL-&gt;hexdump(&quot;test&quot;).&quot;\n&quot;;'
  74:65:73:74
    </pre> </dd>
</dl> <h3>Internal functions and POE::Filter handler</h3>
<dl> 
<dt><b>VERIFY()</b></dt> 
 
<dt><b>POE_FILTER_X509_get_serialNumber()</b></dt> 
 
<dt><b>POE_FILTER_SSL_CTX_set_tmp_dh()</b></dt> 
 
<dt><b>POE_FILTER_SSL_CTX_set_tmp_rsa()</b></dt> 
 
<dt><b>POE_FILTER_SSL_set_tmp_dh()</b></dt> 
 
<dt><b>clone()</b></dt> 
 
<dt><b>doSSL()</b></dt> 
 
<dt><b>get()</b></dt> 
 
<dt><b>get_one()</b></dt> 
 
<dt><b>get_one_start()</b></dt> 
 
<dt><b>get_pending()</b></dt> 
 
<dt><b>writeToSSLBIO()</b></dt> 
 
<dt><b>writeToSSL()</b></dt> 
 
<dt><b>put()</b></dt> 
 
<dt><b>verify_serial_against_crl_file()</b></dt> 
 
<dt><b>DOSENDBACK()</b></dt> 
 
<dt><b>checkForDoSendback()</b></dt> 
 
<dt><b>CTX_add_client_CA()</b></dt> 
 
<dt>PEMdataToEVP_PKEY</dt> 
 
<dt>PEMdataToX509</dt> 
 
<dt>dataToBio</dt> 

</dl> <h2>AUTHOR</h2>
<p>Markus Schraeder, &quot;&lt;privi at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-poe-filter-ssl at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=POE-Filter-SSL&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc POE::Filter::SSL
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=POE-Filter-SSL&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/POE-Filter-SSL&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/POE-Filter-SSL&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/POE-Filter-SSL&gt;</p> </li>
</ul> <h2>Commercial support</h2>
<p>Commercial support can be gained at &lt;sslsupport at cryptomagic.eu&gt;.</p>
<p>Used in our products, you can find on &lt;https://www.cryptomagic.eu/&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2010-2017 Markus Schraeder, CryptoMagic GmbH, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

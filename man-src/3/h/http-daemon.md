---
title: "HTTP::Daemon(3)"
name: "http-daemon"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-daemon/"
description: "HTTP::Daemon – A simple http server class"
---

<p>HTTP::Daemon – A simple http server class</p> <h2>VERSION</h2>
<p>version 6.17</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTTP::Daemon;
  use HTTP::Status;
  my $d = HTTP::Daemon-&gt;new || die;
  print "Please contact me at: &lt;URL:", $d-&gt;url, "&gt;\n";
  while (my $c = $d-&gt;accept) {
      while (my $r = $c-&gt;get_request) {
      if ($r-&gt;method eq 'GET' and $r-&gt;uri-&gt;path eq "/xyzzy") {
              # remember, this is *not* recommended practice :-)
          $c-&gt;send_file_response("/etc/passwd");
      }
      else {
          $c-&gt;send_error(RC_FORBIDDEN)
      }
      }
      $c-&gt;close;
      undef($c);
  }</code></pre><h2>DESCRIPTION</h2>
<p>Instances of the &quot;HTTP::Daemon&quot; class are HTTP/1.1 servers that listen on a socket for incoming requests. The &quot;HTTP::Daemon&quot; is a subclass of &quot;IO::Socket::IP&quot;, so you can perform socket operations directly on it too.</p>
<p>Please note that &quot;HTTP::Daemon&quot; used to be a subclass of &quot;IO::Socket::INET&quot;. To support IPv6, it switched the parent class to &quot;IO::Socket::IP&quot; at version 6.05. See &quot;IPv6 SUPPORT&quot; for details.</p>
<p>The <b>accept()</b> method will return when a connection from a client is available. The returned value will be an &quot;HTTP::Daemon::ClientConn&quot; object which is another &quot;IO::Socket::IP&quot; subclass. Calling the <b>get_request()</b> method on this object will read data from the client and return an &quot;HTTP::Request&quot; object. The ClientConn object also provide methods to send back various responses.</p>
<p>This HTTP daemon does not <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) for you. Your application, i.e. the user of the &quot;HTTP::Daemon&quot; is responsible for forking if that is desirable. Also note that the user is responsible for generating responses that conform to the HTTP/1.1 protocol.</p>
<p>The following methods of &quot;HTTP::Daemon&quot; are new (or enhanced) relative to the &quot;IO::Socket::IP&quot; base class:</p>
<dl> 
<dt>$d = HTTP::Daemon-&gt;new</dt> 
 
<dt>$d = HTTP::Daemon-&gt;new( %opts )</dt> 
<dd>The constructor method takes the same arguments as the &quot;IO::Socket::IP&quot; constructor, but unlike its base class it can also be called without any arguments. The daemon will then set up a listen queue of 5 connections and allocate some random port number. <p>A server that wants to bind to some specific address on the standard HTTP port will be constructed like this:</p>  <pre>  $d = HTTP::Daemon-&gt;new(
           LocalAddr =&gt; 'www.thisplace.com',
           LocalPort =&gt; 80,
       );
    </pre> <p>See IO::Socket::IP for a description of other arguments that can be used to configure the daemon during construction.</p> </dd> 
<dt>$c = $d-&gt;accept</dt> 
 
<dt>$c = $d-&gt;accept( $pkg )</dt> 
 
<dt>($c, $peer_addr) = $d-&gt;accept</dt> 
<dd>This method works the same as the one provided by the base class, but it returns an &quot;HTTP::Daemon::ClientConn&quot; reference by default. If a package name is provided as argument, then the returned object will be blessed into the given class. It is probably a good idea to make that class a subclass of &quot;HTTP::Daemon::ClientConn&quot;. <p>The accept method will return &quot;undef&quot; if timeouts have been enabled and no connection is made within the given time. The <b>timeout()</b> method is described in IO::Socket::IP.</p> <p>In list context both the client object and the peer address will be returned; see the description of the accept method of IO::Socket for details.</p> </dd> 
<dt>$d-&gt;url</dt> 
<dd>Returns a URL string that can be used to access the server root.</dd> 
<dt>$d-&gt;product_tokens</dt> 
<dd>Returns the name that this server will use to identify itself. This is the string that is sent with the &quot;Server&quot; response header. The main reason to have this method is that subclasses can override it if they want to use another product name. <p>The default is the string &quot;libwww-perl-daemon/#.##&quot; where &quot;#.##&quot; is replaced with the version number of this module.</p> </dd>
</dl>
<p>The &quot;HTTP::Daemon::ClientConn&quot; is a subclass of &quot;IO::Socket::IP&quot;. Instances of this class are returned by the <b>accept()</b> method of &quot;HTTP::Daemon&quot;. The following methods are provided:</p>
<dl> 
<dt>$c-&gt;get_request</dt> 
 
<dt>$c-&gt;get_request( $headers_only )</dt> 
<dd>This method reads data from the client and turns it into an &quot;HTTP::Request&quot; object which is returned. It returns &quot;undef&quot; if reading fails. If it fails, then the &quot;HTTP::Daemon::ClientConn&quot; object ($c) should be discarded, and you should not try to call this method again on it. The $c-&gt;reason method might give you some information about why $c-&gt;get_request failed. <p>The <b>get_request()</b> method will normally not return until the whole request has been received from the client. This might not be what you want if the request is an upload of a large file (and with chunked transfer encoding HTTP can even support infinite request messages - uploading live audio for instance). If you pass a TRUE value as the $headers_only argument, then <b>get_request()</b> will return immediately after parsing the request headers and you are responsible for reading the rest of the request content. If you are going to call $c-&gt;get_request again on the same connection you better read the correct number of bytes.</p> </dd> 
<dt>$c-&gt;read_buffer</dt> 
 
<dt>$c-&gt;read_buffer( $new_value )</dt> 
<dd>Bytes read by $c-&gt;get_request, but not used are placed in the <i>read</i> <i>buffer</i>. The next time $c-&gt;get_request is called it will consume the bytes in this buffer before reading more data from the network connection itself. The read buffer is invalid after $c-&gt;get_request has failed. <p>If you handle the reading of the request content yourself you need to empty this buffer before you read more and you need to place unconsumed bytes here. You also need this buffer if you implement services like <i>101 Switching Protocols</i>.</p> <p>This method always returns the old buffer content and can optionally replace the buffer content if you pass it an argument.</p> </dd> 
<dt>$c-&gt;reason</dt> 
<dd>When $c-&gt;get_request returns &quot;undef&quot; you can obtain a short string describing why it happened by calling $c-&gt;reason.</dd> 
<dt>$c-&gt;proto_ge( $proto )</dt> 
<dd>Return TRUE if the client announced a protocol with version number greater or equal to the given argument. The $proto argument can be a string like &quot;HTTP/1.1&quot; or just &quot;1.1&quot;.</dd> 
<dt>$c-&gt;antique_client</dt> 
<dd>Return TRUE if the client speaks the HTTP/0.9 protocol. No status code and no headers should be returned to such a client. This should be the same as !$c-&gt;proto_ge(&quot;HTTP/1.0&quot;).</dd> 
<dt>$c-&gt;head_request</dt> 
<dd>Return TRUE if the last request was a &quot;HEAD&quot; request. No content body must be generated for these requests.</dd> 
<dt>$c-&gt;force_last_request</dt> 
<dd>Make sure that $c-&gt;get_request will not try to read more requests off this connection. If you generate a response that is not self-delimiting, then you should signal this fact by calling this method. <p>This attribute is turned on automatically if the client announces protocol HTTP/1.0 or worse and does not include a &quot;Connection: Keep-Alive&quot; header. It is also turned on automatically when HTTP/1.1 or better clients send the &quot;Connection: close&quot; request header.</p> </dd> 
<dt>$c-&gt;send_status_line</dt> 
 
<dt>$c-&gt;send_status_line( $code )</dt> 
 
<dt>$c-&gt;send_status_line( $code, $mess )</dt> 
 
<dt>$c-&gt;send_status_line( $code, $mess, $proto )</dt> 
<dd>Send the status line back to the client. If $code is omitted 200 is assumed. If $mess is omitted, then a message corresponding to $code is inserted. If $proto is missing the content of the $HTTP::Daemon::PROTO variable is used.</dd> 
<dt>$c-&gt;send_crlf</dt> 
<dd>Send the CRLF sequence to the client.</dd> 
<dt>$c-&gt;send_basic_header</dt> 
 
<dt>$c-&gt;send_basic_header( $code )</dt> 
 
<dt>$c-&gt;send_basic_header( $code, $mess )</dt> 
 
<dt>$c-&gt;send_basic_header( $code, $mess, $proto )</dt> 
<dd>Send the status line and the &quot;Date:&quot; and &quot;Server:&quot; headers back to the client. This header is assumed to be continued and does not end with an empty CRLF line. <p>See the description of <b>send_status_line()</b> for the description of the accepted arguments.</p> </dd> 
<dt>$c-&gt;send_header( $field, $value )</dt> 
 
<dt>$c-&gt;send_header( $field1, $value1, $field2, $value2, ... )</dt> 
<dd>Send one or more header lines.</dd> 
<dt>$c-&gt;send_response( $res )</dt> 
<dd>Write an &quot;HTTP::Response&quot; object to the client as a response. We try hard to make sure that the response is self-delimiting so that the connection can stay persistent for further request/response exchanges. <p>The content attribute of the &quot;HTTP::Response&quot; object can be a normal string or a subroutine reference. If it is a subroutine, then whatever this callback routine returns is written back to the client as the response content. The routine will be called until it returns an undefined or empty value. If the client is HTTP/1.1 aware then we will use chunked transfer encoding for the response.</p> </dd> 
<dt>$c-&gt;send_redirect( $loc )</dt> 
 
<dt>$c-&gt;send_redirect( $loc, $code )</dt> 
 
<dt>$c-&gt;send_redirect( $loc, $code, $entity_body )</dt> 
<dd>Send a redirect response back to the client. The location ($loc) can be an absolute or relative URL. The $code must be one of the redirect status codes, and defaults to &quot;301 Moved Permanently&quot;</dd> 
<dt>$c-&gt;send_error</dt> 
 
<dt>$c-&gt;send_error( $code )</dt> 
 
<dt>$c-&gt;send_error( $code, $error_message )</dt> 
<dd>Send an error response back to the client. If the $code is missing a &quot;Bad Request&quot; error is reported. The $error_message is a string that is incorporated in the body of the HTML entity.</dd> 
<dt>$c-&gt;send_file_response( $filename )</dt> 
<dd>Send back a response with the specified $filename as content. If the file is a directory we try to generate an HTML index of it.</dd> 
<dt>$c-&gt;send_file( $filename )</dt> 
 
<dt>$c-&gt;send_file( $fd )</dt> 
<dd>Copy the file to the client. The file can be a string (which will be interpreted as a filename) or a reference to an &quot;IO::Handle&quot; or glob. <p>Returns the number of bytes copied on success, or &quot;undef&quot; if the filename form failed to open. An empty file returns the string '0E0' (zero numerically, true in boolean context) so that callers using &quot;send_file or die&quot; can distinguish open failure from a successful zero-byte transfer.</p> <p>The filename form uses Perl's 3-argument &quot;open&quot; with an explicit &quot;&lt;&quot; mode, so the path is no longer interpreted as a 2-argument &quot;open&quot; shell-magic shape such as &quot;| cmd&quot;, &quot;cmd |&quot;, or &quot;&gt; path&quot;. See CVE-2026-8450 &lt;https://www.cve.org/CVERecord?id=CVE-2026-8450&gt; for the prior 2-argument &quot;open&quot; behaviour this replaces.</p> <p>Note that this fix only neutralises 2-argument &quot;open&quot; shell-magic. Callers remain responsible for validating attacker-influenced paths: &quot;send_file&quot; will still happily open symlinks, character/block devices (e.g. &quot;/dev/zero&quot;, &quot;/dev/stdin&quot;), named pipes (which may block the worker), and files outside an intended document root. If $filename can be derived from request input, validate it (canonicalise, reject &quot;..&quot; segments, require &quot;-f _&quot; and a vetted prefix) before passing it in.</p> </dd> 
<dt>$c-&gt;daemon</dt> 
<dd>Return a reference to the corresponding &quot;HTTP::Daemon&quot; object.</dd>
</dl> <h2>IPv6 SUPPORT</h2>
<p>Since version 6.05, &quot;HTTP::Daemon&quot; is a subclass of &quot;IO::Socket::IP&quot; rather than &quot;IO::Socket::INET&quot;, so that it supports IPv6.</p>
<p>For some reasons, you may want to force &quot;HTTP::Daemon&quot; to listen on IPv4 addresses only. Then pass &quot;Family&quot; argument to &quot;HTTP::Daemon-&gt;new&quot;:</p>

<pre>  use HTTP::Daemon;
  use Socket 'AF_INET';
  my $d = HTTP::Daemon-&gt;new(Family =&gt; AF_INET);
</pre> <h2>SEE ALSO</h2>
<p>RFC 2616</p>
<p>IO::Socket::IP, IO::Socket</p> <h2>GIVING THANKS</h2>
<p>If you found this module to be useful, please show your appreciation by adding a +1 in MetaCPAN &lt;https://metacpan.org/dist/HTTP-Daemon&gt; and a star in GitHub &lt;https://github.com/libwww-perl/HTTP-Daemon&gt;.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through &lt;https://github.com/libwww-perl/HTTP-Daemon/issues&gt;.</p>
<p>There is also a mailing list available for users of this distribution, at &lt;mailto:libwww@perl.org&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#lwp&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#lwp&gt;.</p> <h2>AUTHOR</h2>
<p>Gisle Aas &lt;gisle@activestate.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Olaf Alders &lt;olaf@wundersolutions.com&gt;</li> <li>Ville Skyttä &lt;ville.skytta@iki.fi&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>dependabot[bot] &lt;49699333+dependabot[bot]@users.noreply.github.com&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Mark Stosberg &lt;MARKSTOS@cpan.org&gt;</li> <li>Shoichi Kaji &lt;skaji@cpan.org&gt;</li> <li>Chase Whitener &lt;capoeirab@cpan.org&gt;</li> <li>Theo van Hoesel &lt;tvanhoesel@perceptyx.com&gt;</li> <li>Julien Fiegehenn &lt;simbabque@cpan.org&gt;</li> <li>Slaven Rezic &lt;slaven@rezic.de&gt;</li> <li>Petr Písař &lt;ppisar@redhat.com&gt;</li> <li>Zefram &lt;zefram@fysh.org&gt;</li> <li>Alexey Tourbin &lt;at@altlinux.ru&gt;</li> <li>Bron Gondwana &lt;brong@fastmail.fm&gt;</li> <li>Michal Josef Špaček &lt;mspacek@redhat.com&gt;</li> <li>Mike Schilli &lt;mschilli@yahoo-inc.com&gt;</li> <li>Tom Hukins &lt;tom@eborcom.com&gt;</li> <li>Adam Kennedy &lt;adamk@cpan.org&gt;</li> <li>Adam Sjogren &lt;asjo@koldfront.dk&gt;</li> <li>Alex Kapranoff &lt;ka@nadoby.ru&gt;</li> <li>amire80 &lt;amir.aharoni@gmail.com&gt;</li> <li>Andreas J. Koenig &lt;andreas.koenig@anima.de&gt;</li> <li>Bill Mann &lt;wfmann@alum.mit.edu&gt;</li> <li>Daniel Hedlund &lt;Daniel.Hedlund@eprize.com&gt;</li> <li>David E. Wheeler &lt;david@justatheory.com&gt;</li> <li>DAVIDRW &lt;davidrw@cpan.org&gt;</li> <li>Father Chrysostomos &lt;sprout@cpan.org&gt;</li> <li>Ferenc Erki &lt;erkiferenc@gmail.com&gt;</li> <li>FWILES &lt;FWILES@cpan.org&gt;</li> <li>Gavin Peters &lt;gpeters@deepsky.com&gt;</li> <li>Graeme Thompson &lt;Graeme.Thompson@mobilecohesion.com&gt;</li> <li>Hans-H. Froehlich &lt;hfroehlich@co-de-co.de&gt;</li> <li>Ian Kilgore &lt;iank@cpan.org&gt;</li> <li>Jacob J &lt;waif@chaos2.org&gt;</li> <li>jefflee &lt;shaohua@gmail.com&gt;</li> <li>john9art &lt;john9art@yahoo.com&gt;</li> <li>murphy &lt;murphy@genome.chop.edu&gt;</li> <li>Ondrej Hanak &lt;ondrej.hanak@ubs.com&gt;</li> <li>Perlover &lt;perlover@perlover.com&gt;</li> <li>Peter Rabbitson &lt;ribasushi@cpan.org&gt;</li> <li>phrstbrn &lt;phrstbrn@gmail.com&gt;</li> <li>Robert Stone &lt;talby@trap.mtview.ca.us&gt;</li> <li>Rolf Grossmann &lt;rg@progtech.net&gt;</li> <li>ruff &lt;ruff@ukrpost.net&gt;</li> <li>sasao &lt;sasao@yugen.org&gt;</li> <li>Sean M. Burke &lt;sburke@cpan.org&gt;</li> <li>Spiros Denaxas &lt;s.denaxas@gmail.com&gt;</li> <li>Steve Hay &lt;SteveHay@planit.com&gt;</li> <li>Todd Lipcon &lt;todd@amiestreet.com&gt;</li> <li>Tony Finch &lt;dot@dotat.at&gt;</li> <li>Toru Yamaguchi &lt;zigorou@cpan.org&gt;</li> <li>Yuri Karaban &lt;tech@askold.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 1995 by Gisle Aas.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

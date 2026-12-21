---
title: "Authen::SASL(3)"
name: "authen-sasl"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-sasl/"
description: "Authen::SASL – SASL Authentication framework"
---

<p>Authen::SASL – SASL Authentication framework</p> <h2>VERSION</h2>
<p>version 2.2000</p> <h2>SYNOPSIS</h2>
<pre><code> use Authen::SASL;
 $sasl = Authen::SASL-&gt;new(
   mechanism =&gt; 'CRAM-MD5 PLAIN ANONYMOUS',
   callback =&gt; {
     pass =&gt; \&amp;fetch_password,
     user =&gt; $user,
   }
 );</code></pre><h2>DESCRIPTION</h2>
<p>SASL is a generic mechanism for authentication used by several network protocols. <b>Authen::SASL</b> provides an implementation framework that all protocols should be able to share.</p>
<p>The framework allows different implementations of the connection class to be plugged in. At the time of writing there were two such plugins.</p>
<dl> 
<dt>Authen::SASL::Perl</dt> 
<dd>This module implements several mechanisms and is implemented entirely in Perl.</dd> 
<dt>Authen::SASL::XS</dt> 
<dd>This module uses the Cyrus SASL C-library (both version 1 and 2 are supported).</dd> 
<dt>Authen::SASL::Cyrus</dt> 
<dd>This module is the predecessor to Authen::SASL::XS. <p>Until version 2.16, Authen::SASL::Cyrus was loaded as an alternative to Authen::SASL::XS.</p> </dd>
</dl>
<p>By default Authen::SASL tries to load Authen::SASL::XS first, followed by Authen::SASL::Perl on failure. If you want to change the order or want to specifically use one implementation only simply do</p>

<pre> use Authen::SASL qw(Perl);
</pre>
<p>or if you have another plugin module that supports the Authen::SASL API</p>

<pre> use Authen::SASL qw(My::SASL::Plugin);
</pre> <h3>CONTRUCTOR</h3>
<dl> 
<dt>new ( OPTIONS )</dt> 
<dd>The constructor may be called with or without arguments. Passing arguments is just a short cut to calling the &quot;mechanism&quot; and &quot;callback&quot; methods.</dd>
</dl> <dl> 
<dt>callback =&gt; { NAME =&gt; VALUE, NAME =&gt; VALUE, ... }</dt> 
<dd>Set the callbacks. See the callback method for details.</dd> 
<dt>mechanism =&gt; NAMES</dt> 
<dd></dd> 
<dt>mech =&gt; NAMES</dt> 
<dd>Set the list of mechanisms to choose from. See the mechanism method for details.</dd> 
<dt>debug =&gt; VALUE</dt> 
<dd>Set the debug level bit-value to &quot;VALUE&quot; <p>Debug output will be sent to &quot;STDERR&quot;. The bits of this value are:</p>  <pre> 1   Show debug messages in the Perl modules for the mechanisms.
     (Currently only used in GSSAPI)
 4   With security layers in place show information on packages read.
 8   With security layers in place show information on packages written.
    </pre> <p>The default value is 0.</p> </dd>
</dl>  <h3>METHODS</h3>
<dl> 
<dt>mechanism ( )</dt> 
<dd>Returns the current list of mechanisms</dd> 
<dt>mechanism ( NAMES )</dt> 
<dd>Set the list of mechanisms to choose from. &quot;NAMES&quot; should be a space separated string of the names.</dd> 
<dt>callback ( NAME )</dt> 
<dd>Returns the current callback associated with &quot;NAME&quot;.</dd> 
<dt>callback ( NAME =&gt; VALUE, NAME =&gt; VALUE, ... )</dt> 
<dd>Sets the given callbacks to the given values</dd> 
<dt>client_new ( SERVICE, HOST, SECURITY )</dt> 
<dd>Creates and returns a new connection object for a client-side connection.</dd> 
<dt>server_new ( SERVICE, HOST, OPTIONS )</dt> 
<dd>Creates and returns a new connection object for a server-side connection.</dd> 
<dt>error ( )</dt> 
<dd>Returns any error from the last connection</dd>
</dl> <h2>The Connection Class</h2>
<p>The connection class matches the capabilities of the client with those of the server; eg., for a client:</p>

<pre>  my $sasl-&gt;mechanisms( $mechlist );
  my $conn      = $sasl-&gt;client_new( 'smtp', 'smtp.examlpe.com', 'noplaintext noanonymous' );
  my $challenge = $conn-&gt;client_start
    or die &quot;Authentication failure:&quot; . $conn-&gt;error;
  # optionally set connection properties
  while ($conn-&gt;need_step) {
     $sock-&gt;send( $challenge )
        or die &quot;I/O error: $!&quot;;
     my $response = $sock-&gt;read()
        or die &quot;I/O error: $!&quot;;
     $challenge = $conn-&gt;client_step( $response );
     die $conn-&gt;error if $conn-&gt;error;
  }
  if (not $conn-&gt;success()) {
    die &quot;Authentication failed&quot;;
  }
</pre>
<dl> 
<dt>server_start ( CHALLENGE )</dt> 
<dd>server_start begins the authentication using the chosen mechanism. If the mechanism is not supported by the installed SASL it fails. Because for some mechanisms the client has to start the negotiation, you can give the client challenge as a parameter.</dd> 
<dt>server_step ( CHALLENGE )</dt> 
<dd>server_step performs the next step in the negotiation process. The first parameter you give is the clients challenge/response.</dd> 
<dt>client_start ( )</dt> 
<dd>The initial step to be performed. Returns the initial value to pass to the server or an empty list on error.</dd> 
<dt>client_step ( CHALLENGE )</dt> 
<dd>This method is called when a response from the server requires it. CHALLENGE is the value from the server. Returns the next value to pass to the server or an empty list on error.</dd> 
<dt>need_step ( )</dt> 
<dd>Returns true if the selected mechanism requires another step before completion (error or success).</dd> 
<dt>answer ( NAME )</dt> 
<dd>The method will return the value returned from the last call to the callback NAME</dd> 
<dt>property ( NAME )</dt> 
<dd>Returns the property value associated with &quot;NAME&quot;.</dd> 
<dt>property ( NAME =&gt; VALUE, NAME =&gt; VALUE, ... )</dt> 
<dd>Sets the named properties to their associated values.</dd> 
<dt>service ( )</dt> 
<dd>Returns the service argument that was passed to *_new-methods.</dd> 
<dt>host ( )</dt> 
<dd>Returns the host argument that was passed to *_new-methods.</dd> 
<dt>mechanism ( )</dt> 
<dd>Returns the name of the chosen mechanism.</dd> 
<dt>is_success ( )</dt> 
<dd>Once <b>need_step()</b> returns false, then you can check if the authentication succeeded by calling this method which returns a boolean value.</dd>
</dl> <h3>Callbacks</h3>
<p>There are three different ways in which a callback may be passed</p>
<dl> 
<dt>CODEREF</dt> 
<dd>If the value passed is a code reference then, when needed, it will be called and the connection object will be passed as the first argument. In addition some callbacks may be passed additional arguments.</dd> 
<dt>ARRAYREF</dt> 
<dd>If the value passed is an array reference, the first element in the array must be a code reference. When the callback is called the code reference will be called with the connection object passed as the first argument and all other values from the array passed after.</dd> 
<dt>SCALAR</dt> 
<dd>All other values passed will be used directly. ie it is the same as passing an code reference that, when called, returns the value.</dd>
</dl> <h2>The Security Layer</h2>
<p>In addition to negotiating authentication, SASL is also capable of negotiating a security layer: encryption for connections that do not use eg. TLS for encryption. This is supported by the &quot;DIGEST-MD5&quot; and &quot;GSSAPI&quot; mechanisms, of which only GSSAPI isn't deprecated.</p>

<pre>  # optionally set connection parameters
  $conn-&gt;property( minssf =&gt; 56 );
  $conn-&gt;property( maxssf =&gt;  0xFFFF );
  $conn-&gt;property( maxbuf =&gt; 0x10000 );
  # in case of TLS:
  $conn-&gt;property( externalssf =&gt; $tls_key_strength_in_bits );
</pre>
<p>When authentication completes, the &quot;ssf&quot; property indicates whether a security layer has been negotiated or not:</p>

<pre>  my $with_sec_layer = defined $conn-&gt;property( 'ssf' )
                           and $conn-&gt;property( 'ssf' ) &gt; 0;
</pre>
<dl> 
<dt>encode</dt> 
<dd> <pre>  my $len = length( $payload );
  my $idx = 0;
  my $bufsize = $conn-&gt;property( 'maxbuf' );
  while ($len &gt; 0) {
    my $encrypted = $conn-&gt;encode( substr( $payload, $idx, $bufsize ), $len );
    my $output = pack('N', length($encrypted)) . $encrypted;
    $fh-&gt;write( $output, length( $output ) );
    $idx += $bufsize;
    $len -= $bufsize;
  }
    </pre> <p>Encodes $payload. The maximum size of the data being encoded should be taken from &quot;$conn-&gt;property( 'maxbuf' )&quot;. Payloads longer than &quot;maxbuf&quot; need to be split across multiple encoded blocks.</p> </dd> 
<dt>decode</dt> 
<dd> <pre>  my $buf = '';
  $fh-&gt;read( $buf, 4 );
  my $encrypted = '';
  my $len = unpack('N', $buf );
  $fh-&gt;read( $encrypted, $len );
  my $payload = $conn-&gt;decode( $encrypted, $len );
    </pre> <p>Decodes $encrypted. The encrypted block is preseded by a 4-byte unsigned integer in network byte order ('N'). A block of that many bytes must be read from the stream and fed to the &quot;decode&quot; function.</p> </dd> 
<dt>securesocket</dt> 
<dd> <pre>  my $sec_sock_handle = $conn-&gt;securesocket( $sock );
    </pre> <p>Wraps the $sock handle creating a file handle which encrypts written data and decrypts data being read. Wrapping a non-blocking file handle will fail to work correctly.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::SASL::Perl, Authen::SASL::XS, Authen::SASL::Cyrus, Authen::SASL::SCRAM, Authen::SASL::Perl::NTLM</p> <h2>MAINTAINER</h2>
<p>Erik Huelsmann &lt;ehuels@gmail.com&gt;</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;gbarr@pobox.com&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs, or any suggestions, in the GitHub project at &lt;https://github.com/perl-authen-sasl/perl-authen-sasl/issues&gt;.</p> <h2>COPYRIGHT</h2>
<pre>  Copyright (c) 2023-2025 Erik Huelsmann
  Copyright (c) 1998-2005 Graham Barr.
</pre>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

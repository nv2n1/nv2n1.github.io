---
title: "Net::SSH2(3)"
name: "net-ssh2"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ssh2/"
description: "Net::SSH2 – Support for the SSH 2 protocol via libssh2."
---

<p>Net::SSH2 – Support for the SSH 2 protocol via libssh2.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::SSH2;
  my $ssh2 = Net::SSH2-&gt;new();
  $ssh2-&gt;connect('example.com')
    or $ssh2-&gt;die_with_error;
  $ssh2-&gt;check_hostkey('ask')
    or $ssh2-&gt;die_with_error;
  $ssh2-&gt;auth_publickey($ENV{USER}, "$ENV{HOME}/.ssh/id_rsa.pub", "$ENV{HOME}/.ssh/id_rsa")
    or $ssh2-&gt;die_with_error;
  my $chan = $ssh2-&gt;channel()
    or $ssh2-&gt;die_with_error;
  $chan-&gt;exec('ls')
    or $ssh2-&gt;die_with_error;
  print while &lt;$chan&gt;;
  print "EXIT CODE: ", $chan-&gt;exit_status, "\n";
  $chan-&gt;close;
  my $sftp = $ssh2-&gt;sftp()
    or $ssh2-&gt;die_with_error;;
  my $fh = $sftp-&gt;open('/etc/passwd')
    or $sftp-&gt;die_with_error;
  print while &lt;$fh&gt;;</code></pre><h2>DESCRIPTION</h2>
<p>Net::SSH2 is a Perl interface to the libssh2 (&lt;http://www.libssh2.org&gt;) library. It supports the SSH2 protocol (there is no support for SSH1) with all of the key exchanges, ciphers, and compression of libssh2.</p>
<p>Even if the module can be compiled and linked against very old versions of the library, nothing below 1.5.0 should really be used (older versions were quite buggy and unreliable) and version 1.7.0 or later is recommended.</p> <h3>Error handling</h3>
<p>Unless otherwise indicated, methods return a true value on success and &quot;undef&quot; on failure; use the &quot;error&quot; method to get extended error information.</p>
<p><b>Important</b>: methods in Net::SSH2 not backed by libssh2 functions (i.e. &quot;check_hostkey&quot; or SCP related methods) require libssh2 1.7.0 or later in order to set the error state. That means that after any of those methods fails, &quot;error&quot; would not return the real code but just some bogus result when an older version of the library is used.</p> <h3>Typical usage</h3>
<p>The typical usage order is as follows:</p>
<dl> 
<dt>1.</dt> 
<dd>Create the SSH2 object calling &quot;new&quot;.</dd> 
<dt>2.</dt> 
<dd>Configure the session if required. For instance, enabling compression or picking some specific encryption methods.</dd> 
<dt>3.</dt> 
<dd>Establish the SSH connection calling the method &quot;connect&quot;.</dd> 
<dt>4.</dt> 
<dd>Check the remote host public key calling &quot;check_hostkey&quot;.</dd> 
<dt>5.</dt> 
<dd>Authenticate calling the required authentication methods.</dd> 
<dt>6.</dt> 
<dd>Call &quot;channel&quot; and related methods to create new bidirectional communication channels over the SSH connection.</dd> 
<dt>7.</dt> 
<dd>Close the connection letting the Net::SSH2 object go out of scope or calling &quot;disconnect&quot; explicitly.</dd>
</dl> <h2>CONSTANTS</h2>
<p>All the constants defined in libssh2 can be imported from Net::SSH2.</p>
<p>For instance:</p>

<pre>   use Net::SSH2 qw(LIBSSH2_CHANNEL_EXTENDED_DATA_MERGE
                    LIBSSH2_CHANNEL_FLUSH_ALL
                    LIBSSH2_HOSTKEY_POLICY_ASK);
</pre>
<p>Though note that most methods accept the uncommon part of the constant name as a string. For instance the following two method calls are equivalent:</p>

<pre>    $channel-&gt;ext_data(LIBSSH2_CHANNEL_EXTENDED_DATA_MERGE);
    $channel-&gt;ext_data('merge');
</pre>
<p>Tags can be used to import the following constant subsets:</p>

<pre>  callback channel error socket trace hash method
  disconnect policy fx fxf sftp
</pre>
<p>The tag &quot;all&quot; can also be used to import all of them.</p> <h2>METHODS</h2> <h3>new ( %options )</h3>
<p>Create new Net::SSH2 object representing a SSH session.</p>
<p>The accepted options are as follows:</p>
<dl> 
<dt>timeout</dt> 
<dd>Sets the default timeout in milliseconds. See &quot;timeout&quot;.</dd> 
<dt>trace</dt> 
<dd>Sets tracing. See &quot;trace&quot;. <p>Example:</p>  <pre>    my $ssh2 = Net::SSH2-&gt;new(trace =&gt; -1);
    </pre> <p>Note that tracing requires a version of libssh2 compiled with debugging support.</p> </dd> 
<dt>debug</dt> 
<dd>Enable debugging. See &quot;debug&quot;.</dd> 
<dt>compress</dt> 
<dd>Sets flag &quot;LIBSSH2_FLAG_COMPRESS&quot;. See &quot;flag&quot;.</dd> 
<dt>sigpipe</dt> 
<dd>Sets flag &quot;LIBSSH2_FLAG_SIGPIPE&quot;. See &quot;flag&quot;.</dd>
</dl> <h3>banner ( text )</h3>
<p>Set the SSH2 banner text sent to the remote host (prepends required &quot;SSH-2.0-&quot;).</p> <h3>version</h3>
<p>In scalar context, returns libssh2 version/patch e.g. 0.18 or &quot;0.18.0-20071110&quot;. In list context, returns that version plus the numeric version (major, minor, and patch, each encoded as 8 bits, e.g. 0x001200 for version 0.18) and the default banner text (e.g. &quot;SSH-2.0-libssh2_0.18.0-20071110&quot;).</p> <h3>error</h3>
<p>Returns the last error code. In list context, returns (code, error name, error string).</p>
<p>Note that the returned error value is only meaningful after some other method indicates an error by returning false.</p> <h3>die_with_error ( [message] )</h3>
<p>Calls &quot;die&quot; with the given message and the error information from the object appended.</p>
<p>For instance:</p>

<pre>  $ssh2-&gt;connect(&quot;ajhkfhdklfjhklsjhd&quot;, 22)
      or $ssh2-&gt;die_with_error;
  # dies as:
  #    Unable to connect to remote host: Invalid argument (-1 LIBSSH2_ERROR_SOCKET_NONE)
</pre> <h3>sock</h3>
<p>Returns a reference to the underlying IO::Socket object (usually a derived class as IO::Socket::IP or IO::Socket::INET), or &quot;undef&quot; if not yet connected.</p> <h3>trace</h3>
<p>Calls &quot;libssh2_trace&quot; with supplied bitmask. In order to enable all tracing pass -1 as follows:</p>

<pre>    $ssh2-&gt;trace(-1);
</pre>
<p>A version of libssh2 compiled with tracing support is required.</p> <h3>timeout ( timeout_ms )</h3>
<p>Enables a global timeout (in milliseconds) which will affect every action (requires libssh2 1.2.9 or later).</p>
<p>By default, or if you set the timeout to zero, Net::SSH2 has no timeout.</p>
<p>Note that timeout errors may leave the SSH connection in an inconsistent state and further operations may fail or behave incorrectly. Actually, some methods are able to recover after a timeout error and others are not.</p>
<p><i>Don't hesitate to report any issue you encounter related to this so</i> <i>that it can be fixed or at least, documented!</i></p> <h3>method ( type [, values... ] )</h3>
<p>Sets or gets a method preference. For get, pass in the type only; to set, pass in either a list of values or a comma-separated string. Values can only be queried after the session is connected.</p>
<p>The following methods can be set or queried:</p>
<dl> 
<dt>LIBSSH2_METHOD_KEX</dt> 
<dd>Key exchange method names. Supported values:</dd>
</dl> <dl> 
<dt>diffie-hellman-group1-sha1</dt> 
<dd>Diffie-Hellman key exchange with SHA-1 as hash, and Oakley Group 2 (see RFC 2409).</dd> 
<dt>diffie-hellman-group14-sha1</dt> 
<dd>Diffie-Hellman key exchange with SHA-1 as hash, and Oakley Group 14 (see RFC 3526).</dd> 
<dt>diffie-hellman-group-exchange-sha1</dt> 
<dd>Diffie-Hellman key exchange with SHA-1 as hash, using a safe-prime/generator pair (chosen by server) of arbitrary strength (specified by client) (see IETF draft secsh-dh-group-exchange).</dd>
</dl> 
<dl> 
<dt>LIBSSH2_METHOD_HOSTKEY</dt> 
<dd>Public key algorithms. Supported values:</dd>
</dl> <dl> 
<dt>ssh-dss</dt> 
<dd>Based on the Digital Signature Standard (FIPS-186-2).</dd> 
<dt>ssh-rsa</dt> 
<dd>Based on PKCS#1 (RFC 3447).</dd>
</dl> 
<dl> 
<dt>LIBSSH2_METHOD_CRYPT_CS</dt> 
<dd>Encryption algorithm from client to server. Supported algorithms:</dd>
</dl> <dl> 
<dt>aes256-cbc</dt> 
<dd>AES in CBC mode, with 256-bit key.</dd> 
<dt>rijndael-cbc@lysator.liu.se</dt> 
<dd>Alias for aes256-cbc.</dd> 
<dt>aes192-cbc</dt> 
<dd>AES in CBC mode, with 192-bit key.</dd> 
<dt>aes128-cbc</dt> 
<dd>AES in CBC mode, with 128-bit key.</dd> 
<dt>blowfish-cbc</dt> 
<dd>Blowfish in CBC mode.</dd> 
<dt>arcfour</dt> 
<dd>ARCFOUR stream cipher.</dd> 
<dt>cast128-cbc</dt> 
<dd>CAST-128 in CBC mode.</dd> 
<dt>3des-cbc</dt> 
<dd>Three-key 3DES in CBC mode.</dd> 
<dt>none</dt> 
<dd>No encryption.</dd>
</dl> 
<dl> 
<dt>LIBSSH2_METHOD_CRYPT_SC</dt> 
<dd>Encryption algorithm from server to client. See the &quot;LIBSSH2_METHOD_CRYPT_CS&quot; entry above for supported algorithms.</dd> 
<dt>LIBSSH2_METHOD_MAC_CS</dt> 
<dd>Message Authentication Code (MAC) algorithms from client to server. Supported values:</dd>
</dl> <dl> 
<dt>hmac-sha1</dt> 
<dd>SHA-1 with 20-byte digest and key length.</dd> 
<dt>hmac-sha1-96</dt> 
<dd>SHA-1 with 20-byte key length and 12-byte digest length.</dd> 
<dt>hmac-md5</dt> 
<dd>MD5 with 16-byte digest and key length.</dd> 
<dt>hmac-md5-96</dt> 
<dd>MD5 with 16-byte key length and 12-byte digest length.</dd> 
<dt>hmac-ripemd160</dt> 
<dd>RIPEMD-160 algorithm with 20-byte digest length.</dd> 
<dt>hmac-ripemd160@openssh.com</dt> 
<dd>Alias for hmac-ripemd160.</dd> 
<dt>none</dt> 
<dd>No encryption.</dd>
</dl> 
<dl> 
<dt>LIBSSH2_METHOD_MAC_SC</dt> 
<dd>Message Authentication Code (MAC) algorithms from server to client. See LIBSSH2_METHOD_MAC_CS for supported algorithms.</dd> 
<dt>LIBSSH2_METHOD_COMP_CS</dt> 
<dd>Compression methods from client to server. Supported values:</dd>
</dl> <dl> 
<dt>zlib</dt> 
<dd>The &quot;zlib&quot; compression method as described in RFC 1950 and RFC 1951.</dd> 
<dt>none</dt> 
<dd>No compression</dd>
</dl> 
<dl> 
<dt>LIBSSH2_METHOD_COMP_SC</dt> 
<dd>Compression methods from server to client. See LIBSSH2_METHOD_COMP_CS for supported compression methods.</dd>
</dl> <h3>connect ( handle | host [, port])</h3>
<p>The argument combinations accepted are as follows:</p>
<dl> 
<dt>a glob or &quot;IO::*&quot; object reference</dt> 
<dd>Note that tied file handles are not acceptable. The underlying libssh2 requires real file handles.</dd> 
<dt>host [, port]</dt> 
<dd>In order to handle IPv6 addresses the optional module IO::Socket::IP is required. <p>The port number defaults to 22.</p> </dd>
</dl>
<p>This method used to accept a &quot;Timeout&quot; argument. That feature has been replaced by the constructor &quot;timeout&quot; option but note that it takes milliseconds instead of seconds!</p> <h3>disconnect ( [description [, reason [, language]]] )</h3>
<p>Sends a clean disconnect message to the remote server. Default values are empty strings for description and language, and &quot;SSH_DISCONNECT_BY_APPLICATION&quot; for the reason.</p> <h3>hostname</h3>
<p>The name of the remote host given at connect time or retrieved from the TCP layer.</p> <h3>port</h3>
<p>The port number of the remote SSH server.</p> <h3>hostkey_hash ( hash type )</h3>
<p>Returns a hash of the host key; note that the key is raw data and may contain nulls or control characters.</p>
<p>The type may be as follows:</p>
<dl> 
<dt>LIBSSH2_HOSTKEY_HASH_MD5</dt> 
<dd>MD5 hash, 16 bytes long (requires libssh2 compiled with MD5 support).</dd> 
<dt>LIBSSH2_HOSTKEY_HASH_SHA1</dt> 
<dd>SHA1 hash, 20 bytes long.</dd>
</dl>
<p>Note: in previous versions of the module this method was called &quot;hostkey&quot;.</p> <h3>remote_hostkey</h3>
<p>Returns the public key from the remote host and its type which is one of &quot;LIBSSH2_HOSTKEY_TYPE_RSA&quot;, &quot;LIBSSH2_HOSTKEY_TYPE_DSS&quot;, or &quot;LIBSSH2_HOSTKEY_TYPE_UNKNOWN&quot;.</p> <h3>check_hostkey( [policy, [known_hosts_path [, comment] ] ] )</h3>
<p>Looks for the remote host key inside the given known host file (defaults to &quot;~/.ssh/known_hosts&quot;).</p>
<p>On success, this method returns the result of the call done under the hood to &quot;Net::SSH2::KnownHost::check&quot; (i.e. &quot;LIBSSH2_KNOWNHOST_CHECK_MATCH&quot;, &quot;LIBSSH2_KNOWNHOST_CHECK_FAILURE&quot;, &quot;LIBSSH2_KNOWNHOST_CHECK_NOTFOUND&quot; or &quot;LIBSSH2_KNOWNHOST_CHECK_MISMATCH&quot;).</p>
<p>On failure it returns &quot;undef&quot;.</p>
<p>The accepted policies are as follows:</p>
<dl> 
<dt>LIBSSH2_HOSTKEY_POLICY_STRICT</dt> 
<dd>Only host keys already present in the known hosts file are accepted. <p>This is the default policy.</p> </dd> 
<dt>LIBSSH2_HOSTKEY_POLICY_ASK</dt> 
<dd>If the host key is not present in the known hosts file, the user is asked if it should be accepted or not. <p>If accepted, the key is added to the known host file with the given comment.</p> </dd> 
<dt>LIBSSH2_HOSTKEY_POLICY_TOFU</dt> 
<dd>Trust On First Use: if the host key is not present in the known hosts file, it is added there and accepted.</dd> 
<dt>LIBSSH2_HOSTKEY_POLICY_ADVISORY</dt> 
<dd>The key is always accepted, but it is never saved into the known host file.</dd> 
<dt>callback</dt> 
<dd>If a reference to a subroutine is given, it is called when the key is not present in the known hosts file or a different key is found. The arguments passed to the callback are the session object, the matching error (&quot;LIBSSH2_KNOWNHOST_CHECK_FAILURE&quot;, &quot;LIBSSH2_KNOWNHOST_CHECK_NOTFOUND&quot; or &quot;LIBSSH2_KNOWNHOST_CHECK_MISMATCH&quot;) and the comment.</dd>
</dl> <h3>auth_list ( [username] )</h3>
<p>Returns the authentication methods accepted by the server. In scalar context the methods are returned as a comma separated string.</p>
<p>When the server accepted an unauthenticated session for the given username, this method returns &quot;undef&quot; but &quot;auth_ok&quot; returns true.</p> <h3>auth_ok</h3>
<p>Returns true when the session is authenticated.</p> <h3>auth_password ( username [, password [, callback ]] )</h3>
<p>Authenticates using a password.</p>
<p>If the password has expired, if a callback code reference was given, it's called as &quot;callback($self, $username)&quot; and should return a password. If no callback is provided, LIBSSH2_ERROR_PASSWORD_EXPIRED is returned.</p> <h3>auth_password_interact ( username [, callback])</h3>
<p>Prompts the user for the password interactively (requires Term::ReadKey).</p> <h3>auth_publickey ( username, publickey_path, privatekey_path [, passphrase ] )</h3>
<p>Authenticate using the given private key and an optional passphrase.</p>
<p>When libssh2 is compiled using OpenSSL as the crypto backend, passing this method &quot;undef&quot; as the public key argument is acceptable (OpenSSL is able to extract the public key from the private one).</p>
<p>See also &quot;Supported key formats&quot;.</p> <h3>auth_publickey_frommemory ( username, publickey_blob, privatekey_blob [, passphrase ] )</h3>
<p>Authenticate using the given public/private key and an optional passphrase. The keys must be PEM encoded (requires libssh2 1.6.0 or later with the OpenSSL backend).</p> <h3>auth_hostbased ( username, publickey, privatekey, hostname, [, local username [, passphrase ]] )</h3>
<p>Host-based authentication using an optional passphrase. The local username defaults to be the same as the remote username.</p> <h3>auth_keyboard ( username, password | callback )</h3>
<p>Authenticate using &quot;keyboard-interactive&quot;. Takes either a password, or a callback code reference which is invoked as &quot;callback-&gt;(self, username, name, instruction, prompt...)&quot; (where each prompt is a hash with &quot;text&quot; and &quot;echo&quot; keys, signifying the prompt text and whether the user input should be echoed, respectively) which should return an array of responses.</p>
<p>If only a username is provided, the default callback will handle standard interactive responses (requires Term::ReadKey)</p> <h3>auth_agent ( username )</h3>
<p>Try to authenticate using an SSH agent (requires libssh2 1.2.3).</p> <h3>auth ( ... )</h3>
<p>This is a general, prioritizing authentication mechanism that can use any of the previous methods. You provide it some parameters and (optionally) a ranked list of methods you want considered (defaults to all). It will remove any unsupported methods or methods for which it doesn't have parameters (e.g. if you don't give it a public key, it can't use publickey or hostkey), and try the rest, returning whichever one succeeded or &quot;undef&quot; if they all failed. If a parameter is passed with an &quot;undef&quot; value, a default value will be supplied if possible.</p>
<p>The parameters are:</p>
<dl> 
<dt>rank</dt> 
<dd>An optional ranked list of methods to try. The names should be the names of the Net::SSH2 &quot;auth&quot; methods, e.g. &quot;keyboard&quot; or &quot;publickey&quot;, with the addition of &quot;keyboard-auto&quot; for automated &quot;keyboard-interactive&quot; and &quot;password-interact&quot; which prompts the user for the password interactively.</dd> 
<dt>username</dt> 
 
<dt>password</dt> 
 
<dt>publickey</dt> 
 
<dt>privatekey</dt> 
<dd>&quot;privatekey&quot; and &quot;publickey&quot; are file paths.</dd> 
<dt>passphrase</dt> 
 
<dt>hostname</dt> 
 
<dt>local_username</dt> 
 
<dt>interact</dt> 
<dd>If this option is set to a true value, interactive methods will be enabled.</dd> 
<dt>fallback</dt> 
<dd>If a password is given but authentication using it fails, the module will fall back to ask the user for another password if this parameter is set to a true value.</dd> 
<dt>cb_keyboard</dt> 
<dd>auth_keyboard callback.</dd> 
<dt>cb_password</dt> 
<dd>auth_password callback.</dd>
</dl>
<p>For historical reasons and in order to maintain backward compatibility with older versions of the module, when the &quot;password&quot; argument is given, it is also used as the passphrase (and a deprecation warning generated).</p>
<p>In order to avoid that behaviour the &quot;passphrase&quot; argument must be also passed (it could be &quot;undef&quot;). For instance:</p>

<pre>  $ssh2-&gt;auth(username =&gt; $user,
              privatekey =&gt; $privatekey_path,
              publickey =&gt; $publickey_path,
              password =&gt; $password,
              passphrase =&gt; undef);
</pre>
<p>This work around will be removed in a not too distant future version of the module.</p> <h3>flag (key, value)</h3>
<p>Sets the given session flag.</p>
<p>The currently supported flag values are:</p>
<dl> 
<dt>LIBSSH2_FLAG_COMPRESS</dt> 
<dd>If set before the connection negotiation is performed, compression will be negotiated for this connection. <p>Compression can also be enabled passing option &quot;compress&quot; to the constructor new.</p> </dd> 
<dt>LIBSSH2_FLAG_SIGPIPE</dt> 
<dd>if set, Net::SSH2/libssh2 will not attempt to block SIGPIPEs but will let them trigger from the underlying socket layer.</dd>
</dl> <h3>keepalive_config(want_reply, interval)</h3>
<p>Set how often keepalive messages should be sent.</p>
<p>&quot;want_reply&quot; indicates whether the keepalive messages should request a response from the server. &quot;interval&quot; is number of seconds that can pass without any I/O.</p> <h3>keepalive_send</h3>
<p>Send a keepalive message if needed.</p>
<p>On failure returns undef. On success returns how many seconds you can sleep after this call before you need to call it again.</p>
<p>Note that the underlying libssh2 function &quot;libssh2_keepalive_send&quot; can not recover from EAGAIN errors. If this method fails with such error, the SSH connection may become corrupted.</p>
<p>The usage of this function is discouraged.</p> <h3>channel ( [type, [window size, [packet size]]] )</h3>
<p>Creates and returns a new channel object. See Net::SSH2::Channel.</p>
<p>Type, if given, must be &quot;session&quot; (a reminiscence of an old, more generic, but never working wrapping).</p> <h3>tcpip ( host, port [, shost, sport ] )</h3>
<p>Creates a TCP connection from the remote host to the given host:port, returning a new channel.</p>
<p>The &quot;shost&quot; and &quot;sport&quot; arguments are merely informative and passed to the remote SSH server as the origin of the connection. They default to 127.0.0.1:22.</p>
<p>Note that this method does <b>not</b> open a new port on the local machine and forwards incoming connections to the remote side.</p> <h3>listen ( port [, host [, bound port [, queue size ]]] )</h3>
<p>Sets up a TCP listening port on the remote host. Host defaults to 0.0.0.0; if bound port is provided, it should be a scalar reference in which the bound port is returned. Queue size specifies the maximum number of queued connections allowed before the server refuses new connections.</p>
<p>Returns a new Net::SSH2::Listener object.</p> <h3>scp_get ( remote_path [, local_path ] )</h3>
<p>Retrieve a file with SCP. Local path defaults to basename of remote.</p>
<p>Alternatively, &quot;local_path&quot; may be an already open file handle or an IO::Handle object (e.g. IO::File, IO::Scalar).</p> <h3>scp_put ( local_path [, remote_path ] )</h3>
<p>Send a file with SCP. Remote path defaults to same as local.</p>
<p>Alternatively, &quot;local_path&quot; may be an already open file handle or a reference to a IO::Handle object (it must have a valid stat method).</p> <h3>sftp</h3>
<p>Return SecureFTP interface object (see Net::SSH2::SFTP).</p>
<p>Note that SFTP support in libssh2 is pretty rudimentary. You should consider using Net::SFTP::Foreign with the Net::SSH2 backend Net::SFTP::Foreign::Backend::Net_SSH2 instead.</p> <h3>public_key</h3>
<p>Return public key interface object (see Net::SSH2::PublicKey).</p> <h3>known_hosts</h3>
<p>Returns known hosts interface object (see Net::SSH2::KnownHosts).</p> <h3>poll ( timeout, arrayref of hashes )</h3>
<p><b>Deprecated</b>: the poll functionality in libssh2 is deprecated and its usage disregarded. Session methods &quot;sock&quot; and &quot;block_directions&quot; can be used instead to integrate Net::SSH2 inside an external event loop.</p>
<p>Pass in a timeout in milliseconds and an arrayref of hashes with the following keys:</p>
<dl> 
<dt>handle</dt> 
<dd>May be a Net::SSH2::Channel or Net::SSH2::Listener object, integer file descriptor, or perl file handle.</dd> 
<dt>events</dt> 
<dd>Requested events. Combination of LIBSSH2_POLLFD_* constants (with the POLL prefix stripped if present), or an arrayref of the names ('in', 'hup' etc.).</dd> 
<dt>revents</dt> 
<dd>Returned events. Returns a hash with the (lowercased) names of the received events ('in', 'hup', etc.) as keys with true values, and a &quot;value&quot; key with the integer value.</dd>
</dl>
<p>Returns undef on error, or the number of active objects.</p> <h3>block_directions</h3>
<p>Get the blocked direction after some method returns &quot;LIBSSH2_ERROR_EAGAIN&quot;.</p>
<p>Returns &quot;LIBSSH2_SESSION_BLOCK_INBOUND&quot; or/and &quot;LIBSSH2_SESSION_BLOCK_OUTBOUND&quot;.</p> <h3>debug ( state )</h3>
<p>Class method (affects all Net::SSH2 objects).</p>
<p>Pass 1 to enable, 0 to disable. Debug output is sent to &quot;STDERR&quot;.</p> <h3>blocking ( flag )</h3>
<p>Enable or disable blocking.</p>
<p>A good number of the methods in &quot;Net::SSH2&quot;/&quot;libssh2&quot; can not work in non-blocking mode. Some of them may just forcibly enable blocking during its execution. A few may even corrupt the SSH session or crash the program.</p>
<p>The ones that can be safely called are &quot;read&quot; and, with some caveats, &quot;write&quot;. See &quot;write&quot; in Net::SSH2::Channel.</p>
<p><i>Don't hesitate to report any bug you found in that area!</i></p> <h2>INTEROPERABILITY AND OTHER KNOWN ISSUES</h2> <h3>Protocol versions</h3>
<p>The underlying &quot;libssh2&quot; library does support version 2 of the SSH protocol exclusively (hopefully, version 1 usage is almost extinct.)</p>
<p>The SFTP client implements version 3 of the SFTP protocol.</p> <h3>Key formats</h3>
<p>Private and public keys can be generated and stored using different formats and cyphers. Which ones are accepted by &quot;Net::SSH2&quot; depends on the libssh2 version being used and of the underlying crypto backend it was configured to use at build time (OpenSSL &quot;libssl&quot; or &quot;libgcrypt&quot;).</p>
<p>An increasingly common problem is that OpenSSH since version 7.8 (released 2018-8-24) generates keys by default using the format RFC4716 which is not supported by the default crypto backend (&quot;libssl&quot;).</p>
<p>Keys can be converted inplace to the old PEM format using <b><a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a></b>(1) as follows:</p>

<pre>  $ ssh-keygen -p -m PEM -N &quot;&quot; -f ~/.ssh/id_rsa
</pre>
<p>On Windows, PuTTYgen (which is part of the PuTTY distribution) can be used to convert keys.</p>
<p>Another common issue is that in the last years OpenSSH has incorporated several new cyphers that are not supported by any version of &quot;libssh2&quot; yet. Currently the best option from an interoperability standpoint is probably to stick to RSA key usage.</p> <h3>Security</h3>
<p>Nowadays &quot;libssh2&quot; development is not thrilling; new versions (even minor ones) are being released just every two or three years. On the other hand security issues are found and reported far more frequently. That means that &quot;Net::SSH2&quot;/&quot;libssh2&quot; could be an easy attack vector.</p>
<p>So, Net::SSH2 should be used only in trusted environments. More specifically, using it to connect to untrusted third party computers over the Internet is probably a very bad idea!</p> <h2>SEE ALSO</h2>
<p>Net::SSH2::Channel, Net::SSH2::Listener, Net::SSH2::SFTP, Net::SSH2::File, Net::SSH2::Dir.</p>
<p>LibSSH2 documentation at &lt;http://www.libssh2.org&gt;.</p>
<p>IETF Secure Shell (secsh) working group at &lt;http://www.ietf.org/html.charters/secsh-charter.html&gt;.</p>
<p>Net::SSH::Any and Net::SFTP::Foreign integrate nicely with Net::SSH2.</p>
<p>Other Perl modules related to SSH you may find interesting: Net::OpenSSH, Net::SSH::Perl, Net::OpenSSH::Parallel, Net::OpenSSH::Compat.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005 - 2010 by David B. Robins (dbrobins@cpan.org).</p>
<p>Copyright (C) 2010 - 2020 by Rafael Kitover (rkitover@cpan.org).</p>
<p>Copyright (C) 2011 - 2020 by Salvador Fandiño (salva@cpan.org).</p>
<p>All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.0 or, at your option, any later version of Perl 5 you may have available.</p>

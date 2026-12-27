---
title: "SSL_alert_desc_string_long(3)"
name: "ssl_alert_desc_string_long"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_alert_desc_string_long/"
description: "SSL_alert_type_string, SSL_alert_type_string_long, SSL_alert_desc_string, SSL_alert_desc_string_long – get textual description of alert information"
---

<p>SSL_alert_type_string, SSL_alert_type_string_long, SSL_alert_desc_string, SSL_alert_desc_string_long – get textual description of alert information</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 const char *SSL_alert_type_string(int value);
 const char *SSL_alert_type_string_long(int value);
 const char *SSL_alert_desc_string(int value);
 const char *SSL_alert_desc_string_long(int value);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_alert_type_string()</b> returns a one letter string indicating the type of the alert specified by <b>value</b>.</p>
<p><b>SSL_alert_type_string_long()</b> returns a string indicating the type of the alert specified by <b>value</b>.</p>
<p><b>SSL_alert_desc_string()</b> returns a two letter string as a short form describing the reason of the alert specified by <b>value</b>.</p>
<p><b>SSL_alert_desc_string_long()</b> returns a string describing the reason of the alert specified by <b>value</b>.</p> <h2>NOTES</h2>
<p>When one side of an SSL/TLS communication wants to inform the peer about a special situation, it sends an alert. The alert is sent as a special message and does not influence the normal data stream (unless its contents results in the communication being canceled).</p>
<p>A warning alert is sent, when a non-fatal error condition occurs. The &quot;close notify&quot; alert is sent as a warning alert. Other examples for non-fatal errors are certificate errors (&quot;certificate expired&quot;, &quot;unsupported certificate&quot;), for which a warning alert may be sent. (The sending party may however decide to send a fatal error.) The receiving side may cancel the connection on reception of a warning alert on it discretion.</p>
<p>Several alert messages must be sent as fatal alert messages as specified by the TLS RFC. A fatal alert always leads to a connection abort.</p> <h2>RETURN VALUES</h2>
<p>The following strings can occur for <b>SSL_alert_type_string()</b> or <b>SSL_alert_type_string_long()</b>:</p>
<dl> 
<dt>&quot;W&quot;/&quot;warning&quot;</dt> 
 
<dt>&quot;F&quot;/&quot;fatal&quot;</dt> 
 
<dt>&quot;U&quot;/&quot;unknown&quot;</dt> 
<dd>This indicates that no support is available for this alert type. Probably <b>value</b> does not contain a correct alert message.</dd>
</dl>
<p>The following strings can occur for <b>SSL_alert_desc_string()</b> or <b>SSL_alert_desc_string_long()</b>:</p>
<dl> 
<dt>&quot;CN&quot;/&quot;close notify&quot;</dt> 
<dd>The connection shall be closed. This is a warning alert.</dd> 
<dt>&quot;UM&quot;/&quot;unexpected message&quot;</dt> 
<dd>An inappropriate message was received. This alert is always fatal and should never be observed in communication between proper implementations.</dd> 
<dt>&quot;BM&quot;/&quot;bad record mac&quot;</dt> 
<dd>This alert is returned if a record is received with an incorrect MAC. This message is always fatal.</dd> 
<dt>&quot;DF&quot;/&quot;decompression failure&quot;</dt> 
<dd>The decompression function received improper input (e.g. data that would expand to excessive length). This message is always fatal.</dd> 
<dt>&quot;HF&quot;/&quot;handshake failure&quot;</dt> 
<dd>Reception of a handshake_failure alert message indicates that the sender was unable to negotiate an acceptable set of security parameters given the options available. This is a fatal error.</dd> 
<dt>&quot;NC&quot;/&quot;no certificate&quot;</dt> 
<dd>A client, that was asked to send a certificate, does not send a certificate (SSLv3 only).</dd> 
<dt>&quot;BC&quot;/&quot;bad certificate&quot;</dt> 
<dd>A certificate was corrupt, contained signatures that did not verify correctly, etc</dd> 
<dt>&quot;UC&quot;/&quot;unsupported certificate&quot;</dt> 
<dd>A certificate was of an unsupported type.</dd> 
<dt>&quot;CR&quot;/&quot;certificate revoked&quot;</dt> 
<dd>A certificate was revoked by its signer.</dd> 
<dt>&quot;CE&quot;/&quot;certificate expired&quot;</dt> 
<dd>A certificate has expired or is not currently valid.</dd> 
<dt>&quot;CU&quot;/&quot;certificate unknown&quot;</dt> 
<dd>Some other (unspecified) issue arose in processing the certificate, rendering it unacceptable.</dd> 
<dt>&quot;IP&quot;/&quot;illegal parameter&quot;</dt> 
<dd>A field in the handshake was out of range or inconsistent with other fields. This is always fatal.</dd> 
<dt>&quot;DC&quot;/&quot;decryption failed&quot;</dt> 
<dd>A TLSCiphertext decrypted in an invalid way: either it wasn't an even multiple of the block length or its padding values, when checked, weren't correct. This message is always fatal.</dd> 
<dt>&quot;RO&quot;/&quot;record overflow&quot;</dt> 
<dd>A TLSCiphertext record was received which had a length more than 2^14+2048 bytes, or a record decrypted to a TLSCompressed record with more than 2^14+1024 bytes. This message is always fatal.</dd> 
<dt>&quot;CA&quot;/&quot;unknown CA&quot;</dt> 
<dd>A valid certificate chain or partial chain was received, but the certificate was not accepted because the CA certificate could not be located or couldn't be matched with a known, trusted CA. This message is always fatal.</dd> 
<dt>&quot;AD&quot;/&quot;access denied&quot;</dt> 
<dd>A valid certificate was received, but when access control was applied, the sender decided not to proceed with negotiation. This message is always fatal.</dd> 
<dt>&quot;DE&quot;/&quot;decode error&quot;</dt> 
<dd>A message could not be decoded because some field was out of the specified range or the length of the message was incorrect. This message is always fatal.</dd> 
<dt>&quot;CY&quot;/&quot;decrypt error&quot;</dt> 
<dd>A handshake cryptographic operation failed, including being unable to correctly verify a signature, decrypt a key exchange, or validate a finished message.</dd> 
<dt>&quot;ER&quot;/&quot;export restriction&quot;</dt> 
<dd>A negotiation not in compliance with export restrictions was detected; for example, attempting to transfer a 1024 bit ephemeral RSA key for the RSA_EXPORT handshake method. This message is always fatal.</dd> 
<dt>&quot;PV&quot;/&quot;protocol version&quot;</dt> 
<dd>The protocol version the client has attempted to negotiate is recognized, but not supported. (For example, old protocol versions might be avoided for security reasons). This message is always fatal.</dd> 
<dt>&quot;IS&quot;/&quot;insufficient security&quot;</dt> 
<dd>Returned instead of handshake_failure when a negotiation has failed specifically because the server requires ciphers more secure than those supported by the client. This message is always fatal.</dd> 
<dt>&quot;IE&quot;/&quot;internal error&quot;</dt> 
<dd>An internal error unrelated to the peer or the correctness of the protocol makes it impossible to continue (such as a memory allocation failure). This message is always fatal.</dd> 
<dt>&quot;US&quot;/&quot;user canceled&quot;</dt> 
<dd>This handshake is being canceled for some reason unrelated to a protocol failure. If the user cancels an operation after the handshake is complete, just closing the connection by sending a close_notify is more appropriate. This alert should be followed by a close_notify. This message is generally a warning.</dd> 
<dt>&quot;NR&quot;/&quot;no renegotiation&quot;</dt> 
<dd>Sent by the client in response to a hello request or by the server in response to a client hello after initial handshaking. Either of these would normally lead to renegotiation; when that is not appropriate, the recipient should respond with this alert; at that point, the original requester can decide whether to proceed with the connection. One case where this would be appropriate would be where a server has spawned a process to satisfy a request; the process might receive security parameters (key length, authentication, etc.) at startup and it might be difficult to communicate changes to these parameters after that point. This message is always a warning.</dd> 
<dt>&quot;UP&quot;/&quot;unknown PSK identity&quot;</dt> 
<dd>Sent by the server to indicate that it does not recognize a PSK identity or an SRP identity.</dd> 
<dt>&quot;UK&quot;/&quot;unknown&quot;</dt> 
<dd>This indicates that no description is available for this alert type. Probably <b>value</b> does not contain a correct alert message.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CTX_set_info_callback</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

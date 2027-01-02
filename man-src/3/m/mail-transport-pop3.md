---
title: "Mail::Transport::POP3(3)"
name: "mail-transport-pop3"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-transport-pop3/"
description: "Mail::Transport::POP3 – receive messages via POP3"
---

<p>Mail::Transport::POP3 – receive messages via POP3</p> <h2>INHERITANCE</h2>
<pre> Mail::Transport::POP3
   is a Mail::Transport::Receive
   is a Mail::Transport
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $receiver = Mail::Transport::POP3-&gt;new(...);
  my $message = $receiver-&gt;receive($id);</code></pre><h2>DESCRIPTION</h2>
<p>Receive messages via the POP3 protocol from one remote server, as specified in rfc1939. This object hides much of the complications in the protocol and recovers broken connections automatically. Although it is part of the MailBox distribution, this object can be used separately.</p>
<p>You probably should <b>not use this</b> module, but Mail::Box::POP3. This module is the interface to POP3, whereas Mail::Box::POP3 hides the protocol weirdness and works as any other mail folder.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Transport::Receive.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Transport::Receive.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Transport::Receive.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Create a new pop3 server connection. One object can only handle one connection: for a single user to one single server. If the server could not be reached, or when the login fails, this instantiating &quot;new&quot; will return &quot;undef&quot;. Improves base, see &quot;Constructors&quot; in Mail::Reporter  <pre> -Option      --Defined in     --Default
  authenticate                   'AUTO'
  executable    Mail::Transport  undef
  hostname      Mail::Transport  'localhost'
  interval      Mail::Transport  30
  password      Mail::Transport  undef
  port          Mail::Transport  110
  proxy         Mail::Transport  undef
  retry         Mail::Transport  &lt;unlimited&gt;
  ssl_options                    undef
  timeout       Mail::Transport  120
  use_ssl                        false
  username      Mail::Transport  undef
  via           Mail::Transport  'sendmail'
    </pre> </dd>
</dl> <dl> 
<dt>authenticate =&gt; 'LOGIN'|'APOP'|'AUTO'|'OAUTH2'|'OAUTH2_SEP'</dt> 
<dd>Authenthication method. The standard defines two methods, named LOGIN and APOP. The first sends the username and password in plain text to the server to get permission, the latter encrypts this data using MD5. When AUTO is used, first APOP is tried, and then LOGIN. <p>OAUTH* requires the authorization token to be passed as Password. Microsoft Office365 needs &quot;OAUTH2_SEP&quot;, where other oauth2 implementations use &quot;OAUTH2&quot;.</p> </dd> 
<dt>executable =&gt; $file</dt> 
 
<dt>hostname =&gt; $host|\@hosts</dt> 
 
<dt>interval =&gt; $span</dt> 
 
<dt>password =&gt; $password</dt> 
 
<dt>port =&gt; $port</dt> 
 
<dt>proxy =&gt; $path</dt> 
 
<dt>retry =&gt; $count|undef</dt> 
 
<dt>ssl_options =&gt; HASH</dt> 
<dd>Unless overruled, &quot;verify_hostname&quot; will be set to &quot;false&quot; and &quot;SSL_verify_mode&quot; to &quot;SSL_VERIFY_NONE}&quot; <p>You can also set the SSL parameters via IO::Socket::SSL subroutine set_defaults. Connections will get restarted when they are lost: you have to keep the defaults in place during POP actions.</p> </dd> 
<dt>timeout =&gt; $span</dt> 
 
<dt>use_ssl =&gt; BOOLEAN</dt> 
 
<dt>username =&gt; $username</dt> 
 
<dt>via =&gt; CLASS|$name</dt> 

</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Transport::Receive.</p>
<dl> 
<dt>$obj-&gt;<b>SSLOptions</b>()</dt> 
 
<dt>$obj-&gt;<b>supportsUIDL</b>()</dt> 
 
<dt>$obj-&gt;<b>useSSL</b>()</dt> 
<dd>Returns &quot;true&quot; when SSL must be used.</dd>
</dl> <h3>Receiving mail</h3>
<p>Extends &quot;Receiving mail&quot; in Mail::Transport::Receive.</p>
<dl> 
<dt>$obj-&gt;<b>receive</b>( [$unique_message_id] )</dt> 
<dd>Inherited, see &quot;Receiving mail&quot; in Mail::Transport::Receive</dd>
</dl> <h3>Exchanging information</h3>
<dl> 
<dt>$obj-&gt;<b>deleteFetched</b>()</dt> 
<dd>Mark all messages that have been fetched with <b>message()</b> for deletion. See <b>fetched()</b>.</dd> 
<dt>$obj-&gt;<b>deleted</b>(BOOLEAN, @ids)</dt> 
<dd>Either mark the specified message(s) to be deleted on the remote server or unmark them for deletion (if the first parameter is &quot;false&quot;). Deletion of messages will take place <b>only</b> when the connection is specifically disconnected or the last reference to the object goes out of scope.</dd> 
<dt>$obj-&gt;<b>disconnect</b>()</dt> 
<dd>Break contact with the server, if that (still) exists. Returns &quot;true&quot; if successful. Please note that even if the disconnect was not successful, all knowledge of messages etc. will be removed from the object: the object basically has reverted to the state in which it was before anything was done with the mail box.</dd> 
<dt>$obj-&gt;<b>fetched</b>()</dt> 
<dd>Returns a reference to a list of ID's that have been fetched using <b>message()</b>. This can be used to update a database of messages that were fetched (but maybe not yet deleted) from the mailbox. <p>Please note that if the POP3 server did not support the UIDL command, this method will always return &quot;undef&quot; because it is not possibly to reliably identify messages between sessions (other than looking at the contents of the messages themselves).</p> <p>See also <b>deleteFetched()</b>.</p> </dd> 
<dt>$obj-&gt;<b>folderSize</b>()</dt> 
<dd>Returns the total number of octets used by the mailbox on the remote server.</dd> 
<dt>$obj-&gt;<b>header</b>( $id, [$bodylines] )</dt> 
<dd>Returns an ARRAY which contains the header of the message with the specified $id. A &quot;undef&quot; is returned if something has gone wrong. <p>The optional integer $bodylines specifies the number of lines from the body which should be added, by default none.</p> <p>» example:</p>  <pre>  my $ref_lines = $pop3-&gt;header($uidl);
  print @$ref_lines;
    </pre> </dd> 
<dt>$obj-&gt;<b>id2n</b>($id)</dt> 
<dd>Translates the unique $id of a message into a sequence number which represents the message as long a this connection to the POP3 server exists. When the message has been deleted for some reason, &quot;undef&quot; is returned.</dd> 
<dt>$obj-&gt;<b>ids</b>()</dt> 
<dd>Returns a list (in list context) or a reference to a list (in scalar context) of all IDs which are known by the server on this moment.</dd> 
<dt>$obj-&gt;<b>message</b>($id)</dt> 
<dd>Returns a reference to an array which contains the lines of the message with the specified $id. Returns &quot;undef&quot; if something has gone wrong. <p>» example:</p>  <pre>  my $ref_lines = $pop3-&gt;message($uidl);
  print @$ref_lines;
    </pre> </dd> 
<dt>$obj-&gt;<b>messageSize</b>($id)</dt> 
<dd>Returns the size of the message which is indicated by the $id, in octets. If the message has been deleted on the remote server, this will return &quot;undef&quot;.</dd> 
<dt>$obj-&gt;<b>messages</b>()</dt> 
<dd>Returns (in scalar context only) the number of messages that are known to exist in the mailbox.</dd>
</dl> <h3>Protocol internals</h3>
<p>The follow methods handle protocol internals, and should not be used by a normal user of this class.</p>
<dl> 
<dt>$obj-&gt;<b>login</b>()</dt> 
<dd>Establish a new connection to the POP3 server, using username and password.</dd> 
<dt>$obj-&gt;<b>send</b>($socket, $data)</dt> 
<dd>Send $data to the indicated socket and return the first line read from that socket. Logs an error if either writing to or reading from socket failed. <p>This method does <b>not</b> attempt to reconnect or anything: if reading or writing the socket fails, something is very definitely wrong.</p> </dd> 
<dt>$obj-&gt;<b>sendList</b>($socket, $command)</dt> 
<dd>Sends the indicated $command to the specified socket, and retrieves the response. It returns a reference to an array with all the lines that were reveived after the first &quot;+OK&quot; line and before the end-of-message delimiter (a single dot on a line). Returns &quot;undef&quot; whenever something has gone wrong.</dd> 
<dt>$obj-&gt;<b>socket</b>()</dt> 
<dd>Returns a connection to the POP3 server. If there was no connection yet, it will be created transparently. If the connection with the POP3 server was lost, it will be reconnected and the assures that internal state information (STAT and UIDL) is up-to-date in the object. <p>If the contact to the server was still present, or could be established, an IO::Socket::INET object is returned. Else, &quot;undef&quot; is returned and no further actions should be tried on the object.</p> </dd> 
<dt>$obj-&gt;<b>status</b>($socket)</dt> 
<dd>Update the current status of folder on the remote POP3 server.</dd>
</dl> <h3>Server connection</h3>
<p>Extends &quot;Server connection&quot; in Mail::Transport::Receive.</p>
<dl> 
<dt>$obj-&gt;<b>findBinary</b>( $name, [@directories] )</dt> 
<dd>Inherited, see &quot;Server connection&quot; in Mail::Transport</dd> 
<dt>$obj-&gt;<b>remoteHost</b>()</dt> 
<dd>Inherited, see &quot;Server connection&quot; in Mail::Transport</dd> 
<dt>$obj-&gt;<b>retry</b>()</dt> 
<dd>Inherited, see &quot;Server connection&quot; in Mail::Transport</dd> 
<dt>$obj-&gt;<b>url</b>()</dt> 
<dd>Represent this pop3 connection as URL.</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Transport::Receive.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Transport::Receive.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: POP3 Could not do a STAT</dt> 
<dd>For some weird reason, the server does not respond to the STAT call. Cast by status()</dd> 
<dt>Error: POP3 requires a username and password.</dt> 
<dd>No username and/or no password specified for this POP3 folder, although these are obligatory parts in the protocol. Cast by login()</dd> 
<dt>Fault: cannot connect to $service for POP3: $!</dt> 
<dd>Unsuccessful in connecting to the remote POP3 server. Cast by login()</dd> 
<dt>Error: cannot get all messages of pop3 at once via <b>messages()</b>.</dt> 
<dd>It is not possible to retrieve all messages on a remote POP3 folder at once: each shall be taken separately. The POP3 folder will hide this for you. Cast by messages()</dd> 
<dt>Error: cannot re-connect reliably to server which doesn't support UIDL.</dt> 
<dd>The connection to the remote POP3 was lost, and cannot be re-established because the server's protocol implementation lacks the necessary information. Cast by socket()</dd> 
<dt>Fault: cannot read POP3 from socket: $!</dt> 
<dd>It is not possible to read the success status of the previously given POP3 command. Connection lost? Cast by send()</dd> 
<dt>Error: cannot write POP3 to socket: $@</dt> 
<dd>It is not possible to send a protocol command to the POP3 server. Connection lost? Cast by send()</dd> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Error: could not authenticate using '$type' method.</dt> 
<dd>The authenication method to get access to the POP3 server did not result in a connection. Maybe you need a different authentication protocol, or your username with password are invalid. Cast by login()</dd> 
<dt>Error: could not authenticate using any login method.</dt> 
<dd>No authentication method was explicitly prescribed, so both AUTH and APOP were tried. However, both failed. There are other authentication methods, which are not defined by the main POP3 RFC rfc1939. These protocols are not implemented yet. Please contribute your implementation. Cast by login()</dd> 
<dt>Error: server at $service does not seem to be talking POP3.</dt> 
<dd>The remote server did not respond to an initial exchange of messages as is expected by the POP3 protocol. The server has probably a different service on the specified port. Cast by login()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box-POP3 version 4.02, built on April 10, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

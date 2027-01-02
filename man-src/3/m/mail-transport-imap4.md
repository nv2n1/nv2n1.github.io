---
title: "Mail::Transport::IMAP4(3)"
name: "mail-transport-imap4"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-transport-imap4/"
description: "Mail::Transport::IMAP4 – proxy to Mail::IMAPClient"
---

<p>Mail::Transport::IMAP4 – proxy to Mail::IMAPClient</p> <h2>INHERITANCE</h2>
<pre> Mail::Transport::IMAP4
   is a Mail::Transport::Receive
   is a Mail::Transport
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $imap = Mail::Transport::IMAP4-&gt;new(...);
  my $message = $imap-&gt;receive($id);
  $imap-&gt;send($message);
  my Mail::Box::Manager $mgr = Mail::Box::Manager-&gt;new;
  $mgr-&gt;open(
      # Generic folder options
      folder =&gt; 'imaps://...',
      access =&gt; 'rw',
      extract =&gt; 'ALWAYS',
      # Mail::IMAPClient options start with [A-Z]
      IgnoreSizeErrors =&gt; 1,
      Ssl =&gt; 1,
  );</code></pre><h2>DESCRIPTION</h2>
<p>The IMAP4 protocol is quite complicated: it is feature rich and allows various asynchronous actions. The main document describing IMAP is rfc3501 (which obsoleted the original specification of protocol 4r1 in rfc2060 in March 2003).</p>
<p>This package, as part of MailBox, does not implement the actual protocol itself but uses Mail::IMAPClient to do the work. The task for this package is to hide as many differences between that module's interface and the common MailBox folder types. Multiple Mail::Box::IMAP4 folders can share one Mail::Transport::IMAP4 connection.</p>
<p>The Mail::IMAPClient module is the best IMAP4 implementation for Perl5, but is not maintained. There are many known problems with the module, and solving those is outside the scope of MailBox. See &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Mail-IMAPClient&gt; for all the reported bugs.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Transport::Receive.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Transport::Receive.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Transport::Receive.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Create the IMAP connection to the server. IMAP servers can handle multiple folders for a single user, which means that connections may get shared. This is sharing is hidden for the user. <p>When an &quot;imap_client&quot; is specified, then the options &quot;hostname&quot;, &quot;port&quot;, &quot;username&quot;, and &quot;password&quot; are extracted from it.</p> <p>All %options which start with a capital are passed as initiation to Mail::IMAPClient. See that manual about the huge pile of parameters. When talking to Microsoft Exchange, you probabaly need the &quot;IgnoreSizeErros&quot;. Probably, you need &quot;Ssl&quot; or &quot;StartTLS&quot; as well. As feature, you may also pass a HASH to Ssl, where &quot;Mail::IMAPClient&quot; only accepts an ARRAY.</p> <p>For backwards compatibility, &quot;ssl&quot; is an alternative for &quot;Ssl&quot;, and &quot;starttls&quot; for &quot;StartTLS&quot;. Improves base, see &quot;Constructors&quot; in Mail::Reporter</p>  <pre> -Option      --Defined in     --Default
  authenticate                   'AUTO'
  domain                         &lt;server_name&gt;
  executable    Mail::Transport  undef
  hostname      Mail::Transport  'localhost'
  imap_client                    Mail::IMAPClient
  interval      Mail::Transport  30
  password      Mail::Transport  undef
  port          Mail::Transport  143
  proxy         Mail::Transport  undef
  retry         Mail::Transport  &lt;unlimited&gt;
  timeout       Mail::Transport  120
  username      Mail::Transport  undef
  via           Mail::Transport  'imap'
    </pre> </dd>
</dl> <dl> 
<dt>authenticate =&gt; TYPE|ARRAY</dt> 
<dd>Authenthication method to <b>login()</b>, which will be passed to Mail::IMAPClient subroutine authenticate. See the latter method for the available types. You may provide an ARRAY of types.</dd> 
<dt>domain =&gt; WINDOWS_DOMAIN</dt> 
<dd>Used for NTLM authentication.</dd> 
<dt>executable =&gt; $file</dt> 
 
<dt>hostname =&gt; $host|\@hosts</dt> 
 
<dt>imap_client =&gt; OBJECT|CLASS</dt> 
<dd>When an OBJECT is supplied, that client will be used for the implementation of the IMAP4 protocol. Information about server and such are extracted from the OBJECT to have the accessors to produce correct results. The OBJECT shall be a Mail::IMAPClient. <p>When a CLASS is given, an object of that type is created for you. The created object can be retrieved via <b>imapClient()</b>, and than configured as defined by Mail::IMAPClient.</p> </dd> 
<dt>interval =&gt; $span</dt> 
 
<dt>password =&gt; $password</dt> 
 
<dt>port =&gt; $port</dt> 
 
<dt>proxy =&gt; $path</dt> 
 
<dt>retry =&gt; $count|undef</dt> 
 
<dt>timeout =&gt; $span</dt> 
 
<dt>username =&gt; $username</dt> 
 
<dt>via =&gt; CLASS|$name</dt> 

</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Transport::Receive.</p>
<dl> 
<dt>$obj-&gt;<b>authentication</b>( ['AUTO'|$type|$types] )</dt> 
<dd>Returns a LIST of ARRAYS, each describing one possible way to contact the server. Each pair contains a mechanism name and a challenge callback (which may be &quot;undef&quot;). <p>The settings are used by <b>login()</b> to get server access. The initial value origins from new(authenticate), but may be changed later.</p> <p>Available basic $types are &quot;CRAM-MD5&quot;, &quot;NTLM&quot;, and &quot;PLAIN&quot;. With &quot;AUTO&quot;, all available types will be tried. When the Authen::NTLM is not installed, the &quot;NTLM&quot; option will silently be skipped. Be warned that, because of &quot;PLAIN&quot;, erroneous username/password combinations will be passed readible as last attempt!</p> <p>The &quot;NTLM&quot; authentication requires Authen::NTLM to be installed. Other methods may be added later. Besides, you may also specify a CODE reference which implements some authentication.</p> <p>An ARRAY as $type can be used to specify both mechanism as callback. When no array is used, callback of the pair is set to &quot;undef&quot;. See &quot;authenticate&quot; in Mail::IMAPClient for the gory details.</p> <p>» example:</p>  <pre>  $transporter-&gt;authentication('CRAM-MD5', [MY_AUTH =&gt; \&amp;c], 'PLAIN');
  foreach my $pair ($transporter-&gt;authentication)
  {   my ($mechanism, $challenge) = @$pair;
      ...
  }
    </pre> </dd> 
<dt>$obj-&gt;<b>domain</b>( [$domain] )</dt> 
<dd>Used in NTLM authentication to define the Windows domain which is accessed. Initially set by new(domain) and defaults to the server's name.</dd> 
<dt>$obj-&gt;<b>usesSSL</b>()</dt> 
<dd>Returns a boolean.</dd>
</dl> <h3>Receiving mail</h3>
<p>Extends &quot;Receiving mail&quot; in Mail::Transport::Receive.</p>
<dl> 
<dt>$obj-&gt;<b>receive</b>( [$unique_message_id] )</dt> 
<dd>Inherited, see &quot;Receiving mail&quot; in Mail::Transport::Receive</dd>
</dl> <h3>Server connection</h3>
<p>Extends &quot;Server connection&quot; in Mail::Transport::Receive.</p>
<dl> 
<dt>$obj-&gt;<b>findBinary</b>( $name, [@directories] )</dt> 
<dd>Inherited, see &quot;Server connection&quot; in Mail::Transport</dd> 
<dt>$obj-&gt;<b>remoteHost</b>()</dt> 
<dd>Inherited, see &quot;Server connection&quot; in Mail::Transport</dd> 
<dt>$obj-&gt;<b>retry</b>()</dt> 
<dd>Inherited, see &quot;Server connection&quot; in Mail::Transport</dd>
</dl> <h3>Exchanging Information</h3> <h3>Protocol [internals]</h3>
<p>The follow methods handle protocol internals, and should not be used by a normal user of this class.</p>
<dl> 
<dt>$obj-&gt;<b>appendMessage</b>( $message, $foldername, [$date] )</dt> 
<dd>Write the message to the server. The optional DATA can be a RFC-822 date or a timestamp.</dd> 
<dt>$obj-&gt;<b>createFolder</b>($name)</dt> 
<dd>Add a folder.</dd> 
<dt>$obj-&gt;<b>createImapClient</b>($class, %options)</dt> 
<dd>Create an object of $class, which extends Mail::IMAPClient.</dd> 
<dt>$obj-&gt;<b>currentFolder</b>( [$foldername] )</dt> 
<dd>Be sure that the specific FOLDER is the current one selected. If the folder is already selected, no IMAP traffic will be produced. <p>The boolean return value indicates whether the folder is selectable. It will return &quot;undef&quot; if it does not exist.</p> </dd> 
<dt>$obj-&gt;<b>deleteFolder</b>($name)</dt> 
<dd>Remove one folder.</dd> 
<dt>$obj-&gt;<b>destroyDeleted</b>($folder)</dt> 
<dd>Command the server to delete for real all messages which are flagged to be deleted.</dd> 
<dt>$obj-&gt;<b>fetch</b>(\@messages, $info)</dt> 
<dd>Get some $info about the @messages from the server. The specified messages shall extend Mail::Box::Net::Message, Returned is a list of hashes, each info about one result. The contents of the hash differs per $info, but at least a &quot;message&quot; field will be present, to relate to the message in question. <p>The right folder should be selected before this method is called. When the connection was lost, &quot;undef&quot; is returned. Without any messages, and empty array is returned. The retrieval is done by Mail::IMAPClient method fetch(), which is then parsed.</p> </dd> 
<dt>$any-&gt;<b>flagsToLabels</b>($what, @flags)</dt> 
<dd>In SCALAR context, a hash with labels is returned. In LIST context, pairs are returned. <p>The $what parameter can be 'SET', 'CLEAR', or 'REPLACE'. With the latter, all standard imap flags which do not appear in the list will be ignored: their value may either by set or cleared. See <b>getFlags()</b></p> <p>Unknown flags in @flags are stripped from their backslash and lower-cased. For instance, '\SomeWeirdFlag' will become `someweirdflag =&gt; 1'. It will be set to '1' for &quot;SET&quot;, and '0' in case of &quot;CLEAR&quot;.</p> <p>» example: translating IMAP4 flags into MailBox flags</p>  <pre>  my @flags  = ('\Seen', '\Flagged');
  my $labels = Mail::Transport::IMAP4-&gt;flags2labels(SET =&gt; @flags);
    </pre> </dd> 
<dt>$obj-&gt;<b>folders</b>( [$foldername] )</dt> 
<dd>Returns a list of folder names which are sub-folders of the specified $foldername. Without $foldername, the top-level foldernames are returned.</dd> 
<dt>$obj-&gt;<b>getFields</b>( $uid, $name, [$name, ...] )</dt> 
<dd>Get the records with the specified NAMES from the header. The header fields are returned as list of Mail::Message::Field::Fast objects. When the name is &quot;ALL&quot;, the whole header is returned.</dd> 
<dt>$obj-&gt;<b>getFlags</b>($folder, $id)</dt> 
<dd>Returns the values of all flags which are related to the message with the specified $id. These flags are translated into the names which are standard for the MailBox suite. <p>A HASH is returned. Names which do not appear will also provide a value in the returned: the negative for the value is it was present.</p> </dd> 
<dt>$obj-&gt;<b>getMessageAsString</b>($message|$uid)</dt> 
<dd>Returns the whole text of the specified message: the head and the body.</dd> 
<dt>$obj-&gt;<b>ids</b>()</dt> 
<dd>Returns a list of UIDs which are defined by the IMAP server.</dd> 
<dt>$obj-&gt;<b>imapClient</b>()</dt> 
<dd>Returns the object which implements the IMAP4 protocol, an instance of a Mail::IMAPClient, which is logged-in and ready to use. <p>If the contact to the server was still present or could be established, an Mail::IMAPClient object is returned. Else, &quot;undef&quot; is returned and no further actions should be tried on the object.</p> </dd> 
<dt>$any-&gt;<b>labelsToFlags</b>(HASH|PAIRS)</dt> 
<dd>Convert MailBox labels into IMAP flags. Returned is a string. Unsupported labels are ignored.</dd> 
<dt>$obj-&gt;<b>listFlags</b>()</dt> 
<dd>Returns all predefined flags as list.</dd> 
<dt>$obj-&gt;<b>login</b>()</dt> 
<dd>Establish a new connection to the IMAP4 server, using username and password.</dd> 
<dt>$obj-&gt;<b>setFlags</b>($id, $label, $value, [$label, $value], ...)</dt> 
<dd>Change the flags on the message which are represented by the label. The value which can be related to the label will be lost, because IMAP only defines a boolean value, where MailBox labels can contain strings. <p>Returned is a list of ($label =&gt; $value) pairs which could not be send to the IMAP server. These values may be cached in a different way.</p> </dd>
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
<dd>The connection is cleanly terminated when the program is terminated. Improves base, see &quot;Cleanup&quot; in Mail::Reporter</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Notice: IMAP4 authenication $type to $service successful</dt> 
<dd>Cast by login()</dd> 
<dt>Error: IMAP4 cannot connect to $service: $@</dt> 
<dd>Cast by login()</dd> 
<dt>Error: IMAP4 requires a username and password</dt> 
<dd>Cast by login()</dd> 
<dt>Error: IMAP4 username $user requires a password</dt> 
<dd>Cast by login()</dd> 
<dt>Error: cannot create imap client: {error}</dt> 
<dd>Cast by createImapClient()</dd> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Error: couldn't contact to IMAP4 $service</dt> 
<dd>Cast by login()</dd> 
<dt>Notice: couldn't select folder $name but it does exist.</dt> 
<dd>Cast by currentFolder()</dd> 
<dt>Warning: failed attempt to login $user, retrying $retries times.</dt> 
<dd>Cast by login()</dd> 
<dt>Notice: folder $name does not exist!</dt> 
<dd>Cast by currentFolder()</dd> 
<dt>Notice: selected IMAP4 folder $name.</dt> 
<dd>Cast by currentFolder()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box-IMAP4 version 4.01, built on December 13, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

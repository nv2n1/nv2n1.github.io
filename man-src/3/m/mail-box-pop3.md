---
title: "Mail::Box::POP3(3)"
name: "mail-box-pop3"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-pop3/"
description: "Mail::Box::POP3 – handle POP3 folders as client"
---

<p>Mail::Box::POP3 – handle POP3 folders as client</p> <h2>INHERITANCE</h2>
<pre> Mail::Box::POP3
   is a Mail::Box::Net
   is a Mail::Box
   is a Mail::Reporter
 Mail::Box::POP3 is extended by
   Mail::Box::POP3s
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::Box::POP3;
  my $folder = Mail::Box::POP3-&gt;new(folder =&gt; $ENV{MAIL}, ...);</code></pre><h2>DESCRIPTION</h2>
<p>Maintain a folder which has its messages stored on a remote server. The communication between the client application and the server is implemented using the POP3 protocol. This class uses Mail::Transport::POP3 to hide the transport of information, and focusses solely on the correct handling of messages within a POP3 folder.</p>
<p><b>Be aware:</b> This module versions 4.0 and up is not fully compatible with older releases: mainly the exception handling has changed. When you need to upgrade, please read <i>https://github.com/markov2/perl5-Mail-Box/wiki/</i> <b>Version 3 is still maintained</b> and may see new releases as well.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Box::Net.</p> <h2>OVERLOADED</h2>
<p>Extends &quot;OVERLOADED&quot; in Mail::Box::Net.</p>
<dl> 
<dt>overload: <b>'&quot;&quot;'</b> stringification</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Box</dd> 
<dt>overload: <b>'@{}'</b> use as ARRAY</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Box</dd> 
<dt>overload: <b>cmp</b> string comparison</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Box</dd>
</dl> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Box::Net.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Box::Net.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>For authentications, you have three choices: specify a foldername which resembles an URL, or specify a pop-client object, or separate options for user, password, pop-server and server-port. Improves base, see &quot;Constructors&quot; in Mail::Box  <pre> -Option           --Defined in     --Default
  access             Mail::Box        'r'
  authenticate                        'AUTO'
  body_delayed_type  Mail::Box        Mail::Message::Body::Delayed
  body_type          Mail::Box        Mail::Message::Body::Lines
  coerce_options     Mail::Box        +[]
  create             Mail::Box        &lt;not applicable&gt;
  extract            Mail::Box        10240
  field_type         Mail::Box        undef
  fix_headers        Mail::Box        false
  folder             Mail::Box        &lt;not applicable&gt;
  folderdir          Mail::Box        &lt;network location&gt;
  head_delayed_type  Mail::Box        Mail::Message::Head::Delayed
  head_type          Mail::Box        Mail::Message::Head::Complete
  keep_dups          Mail::Box        false
  lock_file          Mail::Box        undef
  lock_timeout       Mail::Box        1 hour
  lock_type          Mail::Box        'NONE'
  lock_wait          Mail::Box        10 seconds
  locker             Mail::Box        undef
  manager            Mail::Box        undef
  message_type       Mail::Box        Mail::Box::POP3::Message
  multipart_type     Mail::Box        Mail::Message::Body::Multipart
  password           Mail::Box::Net   undef
  pop_client                          undef
  remove_when_empty  Mail::Box        &lt;false&gt;
  save_on_exit       Mail::Box        true
  server_name        Mail::Box::Net   undef
  server_port        Mail::Box::Net   110
  ssl_options                         undef
  trusted            Mail::Box        &lt;false&gt;
  use_ssl                             false
  username           Mail::Box::Net   undef
    </pre> </dd>
</dl> <dl> 
<dt>access =&gt; $mode</dt> 
 
<dt>authenticate =&gt; 'LOGIN'|'APOP'|'AUTO'|'OUATH2'|'OAUTH2_SEP'</dt> 
<dd>POP3 can use two methods of authentication: the old LOGIN protocol, which transmits a username and password in plain text, and the newer APOP protocol which uses MD5 encryption. APOP is therefore much better, however not always supported by the server. With AUTO, first APOP is tried and if that fails LOGIN. <p>OAUTH* requires the authorization token to be passed as Password. Microsoft Office365 needs &quot;OAUTH2_SEP&quot;, where other oauth2 implementations use &quot;OAUTH2&quot;.</p> </dd> 
<dt>body_delayed_type =&gt; CLASS</dt> 
 
<dt>body_type =&gt; CLASS|CODE</dt> 
 
<dt>coerce_options =&gt; ARRAY</dt> 
 
<dt>create =&gt; BOOLEAN</dt> 
 
<dt>extract =&gt; INTEGER|CODE|METHOD|'LAZY'|'ALWAYS'</dt> 
 
<dt>field_type =&gt; $class</dt> 
 
<dt>fix_headers =&gt; BOOLEAN</dt> 
 
<dt>folder =&gt; $name</dt> 
 
<dt>folderdir =&gt; $directory</dt> 
 
<dt>head_delayed_type =&gt; $class</dt> 
 
<dt>head_type =&gt; $class</dt> 
 
<dt>keep_dups =&gt; BOOLEAN</dt> 
 
<dt>lock_file =&gt; $file</dt> 
 
<dt>lock_timeout =&gt; $seconds</dt> 
 
<dt>lock_type =&gt; $class|$name|\@names</dt> 
 
<dt>lock_wait =&gt; $seconds</dt> 
 
<dt>locker =&gt; $locker</dt> 
 
<dt>manager =&gt; $manager</dt> 
 
<dt>message_type =&gt; $class</dt> 
 
<dt>multipart_type =&gt; CLASS</dt> 
 
<dt>password =&gt; $password</dt> 
 
<dt>pop_client =&gt; OBJECT</dt> 
<dd>You may want to specify your own pop-client object. The object which is passed must extend Mail::Transport::POP3.</dd> 
<dt>remove_when_empty =&gt; BOOLEAN</dt> 
 
<dt>save_on_exit =&gt; BOOLEAN</dt> 
 
<dt>server_name =&gt; $host</dt> 
 
<dt>server_port =&gt; $number</dt> 
 
<dt>ssl_options =&gt; HASH</dt> 
 
<dt>trusted =&gt; BOOLEAN</dt> 
 
<dt>use_ssl =&gt; BOOLEAN</dt> 
 
<dt>username =&gt; $username</dt> 

</dl> <p>» example:</p>

<pre>  my $url = 'pop3://user:password@pop.xs4all.nl'
  my $pop = Mail::Box::POP3-&gt;new($url);
  my $pop = $mgr-&gt;open(type =&gt; 'pop3',
     username =&gt; 'myname', password =&gt; 'mypassword',
     server_name =&gt; 'pop.xs4all.nl'
  );
</pre> <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Box::Net.</p>
<dl> 
<dt>$obj-&gt;<b>fixHeaders</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>folderdir</b>( [$directory] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>isTrusted</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>name</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>removeEmpty</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>type</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box</dd>
</dl> <h3>The folder</h3>
<p>Extends &quot;The folder&quot; in Mail::Box::Net.</p>
<dl> 
<dt>$obj-&gt;<b>addMessage</b>($message)</dt> 
<dd>It is impossible to write messages to the average POP3 server. There are extensions to the protocol which do permit it, however these are not implemented (yet, patches welcome). <p>&quot;undef&quot; is returned, and an error displayed. However, no complaint is given when the $message is &quot;undef&quot; itself. Improves base, see &quot;The folder&quot; in Mail::Box</p>  <pre> -Option--Defined in--Default
  share   Mail::Box   &lt;not used&gt;
    </pre> </dd>
</dl> <dl> 
<dt>share =&gt; BOOLEAN</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>addMessages</b>($messages)</dt> 
<dd>As useless as <b>addMessage()</b>. The only acceptable call to this method is without any message. Improves base, see &quot;The folder&quot; in Mail::Box</dd> 
<dt>$class-&gt;<b>appendMessages</b>(%options)</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>close</b>(%options)</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>copyTo</b>($folder, %options)</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>delete</b>(%options)</dt> 
<dd>It is not possible to delete a POP3 folder remotely: the best we can do is remove all the messages in it... which is the action implemented here. A notice is logged about this. Improves base, see &quot;The folder&quot; in Mail::Box  <pre> -Option   --Defined in--Default
  recursive  Mail::Box   &lt;not used&gt;
    </pre> </dd>
</dl> <dl> 
<dt>recursive =&gt; BOOLEAN</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>organization</b>()</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>size</b>()</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>update</b>()</dt> 
<dd>NOT IMPLEMENTED YET Improves base, see &quot;The folder&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>url</b>()</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd>
</dl> <h3>Folder flags</h3>
<p>Extends &quot;Folder flags&quot; in Mail::Box::Net.</p>
<dl> 
<dt>$obj-&gt;<b>access</b>()</dt> 
<dd>Inherited, see &quot;Folder flags&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>isModified</b>()</dt> 
<dd>Inherited, see &quot;Folder flags&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>modified</b>( [BOOLEAN] )</dt> 
<dd>Inherited, see &quot;Folder flags&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>writable</b>()</dt> 
<dd>Inherited, see &quot;Folder flags&quot; in Mail::Box</dd>
</dl> <h3>The messages</h3>
<p>Extends &quot;The messages&quot; in Mail::Box::Net.</p>
<dl> 
<dt>$obj-&gt;<b>current</b>( [$number|$message|$message_id] )</dt> 
<dd>Inherited, see &quot;The messages&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>find</b>($message_id)</dt> 
<dd>Inherited, see &quot;The messages&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>findFirstLabeled</b>( $label, [BOOLEAN, [\@msgs]] )</dt> 
<dd>Inherited, see &quot;The messages&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>message</b>( $index, [$message] )</dt> 
<dd>Inherited, see &quot;The messages&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>messageId</b>( $message_id, [$message] )</dt> 
<dd>Inherited, see &quot;The messages&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>messageIds</b>()</dt> 
<dd>Inherited, see &quot;The messages&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>messages</b>( &lt;'ALL'|$range|'ACTIVE'|'DELETED'|$label| !$label|$filter&gt; )</dt> 
<dd>Inherited, see &quot;The messages&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>nrMessages</b>(%options)</dt> 
<dd>Inherited, see &quot;The messages&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>scanForMessages</b>($message, $message_ids, $timespan, $window)</dt> 
<dd>Inherited, see &quot;The messages&quot; in Mail::Box</dd>
</dl> <h3>Sub-folders</h3>
<p>Extends &quot;Sub-folders&quot; in Mail::Box::Net.</p>
<dl> 
<dt>$any-&gt;<b>listSubFolders</b>(%options)</dt> 
<dd>The standard POP3 protocol does not support sub-folders, so an empty list will be returned in any case. Improves base, see &quot;Sub-folders&quot; in Mail::Box  <pre> -Option    --Defined in     --Default
  check       Mail::Box        false
  folder      Mail::Box        &lt;from calling object&gt;
  folderdir   Mail::Box        &lt;from folder&gt;
  skip_empty  Mail::Box        false
    </pre> </dd>
</dl> <dl> 
<dt>check =&gt; BOOLEAN</dt> 
 
<dt>folder =&gt; $name</dt> 
 
<dt>folderdir =&gt; $dir</dt> 
 
<dt>skip_empty =&gt; BOOL</dt> 

</dl> 
<dl> 
<dt>$any-&gt;<b>nameOfSubFolder</b>( $subname, [$parentname] )</dt> 
<dd>Inherited, see &quot;Sub-folders&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>openRelatedFolder</b>(%options)</dt> 
<dd>Inherited, see &quot;Sub-folders&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>openSubFolder</b>(%options)</dt> 
<dd>It is not possible to open a sub-folder for a POP3 folder, because that is not supported by the official POP3 protocol. In any case, &quot;undef&quot; is returned to indicate a failure. Improves base, see &quot;Sub-folders&quot; in Mail::Box</dd> 
<dt>$any-&gt;<b>topFolderWithMessages</b>()</dt> 
<dd>Inherited, see &quot;Sub-folders&quot; in Mail::Box</dd>
</dl> <h3>Internals</h3>
<p>Extends &quot;Internals&quot; in Mail::Box::Net.</p>
<dl> 
<dt>$obj-&gt;<b>coerce</b>($message, %options)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$any-&gt;<b>create</b>($folder, %options)</dt> 
<dd>It is not possible to create a new folder on a POP3 server. This method will always return &quot;false&quot;. Improves base, see &quot;METHODS&quot; in Mail::Box::Net  <pre> -Option   --Defined in--Default
  folderdir  Mail::Box   undef
    </pre> </dd>
</dl> <dl> 
<dt>folderdir =&gt; $directory</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>determineBodyType</b>($message, $head)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$class-&gt;<b>foundIn</b>( [$foldername], %options )</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>getHead</b>($message)</dt> 
<dd>Read the header for the specified message from the remote server.</dd> 
<dt>$obj-&gt;<b>getHeadAndBody</b>($message)</dt> 
<dd>Read all data for the specified message from the remote server.</dd> 
<dt>$obj-&gt;<b>lineSeparator</b>( [&lt;STRING|'CR'|'LF'|'CRLF'&gt;] )</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>locker</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>popClient</b>(%options)</dt> 
<dd>Returns the pop client object. This does not establish the connection.  <pre> -Option     --Default
  ssl_options  &lt;from new(ssl_options)&gt;
  use_ssl      &lt;from new(use_ssl)&gt;
    </pre> </dd>
</dl> <dl> 
<dt>ssl_options =&gt; HASH</dt> 
 
<dt>use_ssl =&gt; BOOLEAN</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>read</b>(%options)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>readMessages</b>(%options)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>storeMessage</b>($message)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>toBeThreaded</b>($messages)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>toBeUnthreaded</b>($messages)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>updateMessages</b>(%options)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>write</b>(%options)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>writeMessages</b>(%options)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box  <pre> -Option  --Defined in--Default
  messages  Mail::Box   &lt;required&gt;
    </pre> </dd>
</dl> <dl> 
<dt>messages =&gt; ARRAY</dt> 

</dl>  <h3>Other methods</h3>
<p>Extends &quot;Other methods&quot; in Mail::Box::Net.</p>
<dl> 
<dt>$any-&gt;<b>timespan2seconds</b>($time)</dt> 
<dd>Inherited, see &quot;Other methods&quot; in Mail::Box</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Box::Net.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Box::Net.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Box</dd>
</dl> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in Mail::Box::Net.</p> <h3>Different kinds of folders</h3>
<p>Extends &quot;Different kinds of folders&quot; in Mail::Box::Net.</p> <h3>Available folder types</h3>
<p>Extends &quot;Available folder types&quot; in Mail::Box::Net.</p> <h3>Folder class implementation</h3>
<p>Extends &quot;Folder class implementation&quot; in Mail::Box::Net.</p> <h3>How POP3 folders work</h3>
<p>Rfc1939 defines how POP3 works. POP3 is a really simple protocol to receive messages from a server to a user's client. POP3 is also really limited: it can only be used to fetch messages, but has not many ways to limit the amount of network traffic, like the IMAP4 protocol has.</p>
<p>One POP3 account represents only one folder: there is no way of sub-folders in POP3. POP3 doesn't support writing (except for some message status flags).</p> <h3>This implementation</h3>
<p>The protocol specifics are implemented in Mail::Transport::POP3, written by Liz Mattijsen. That module does not use any of the other POP3 modules available on CPAN for the reason that MailBox tries to be smarter: it is capable of re-establishing broken POP3 connection when the server supports UIDs.</p>
<p>The implementation has shown to work with many different POP servers. In the test directory of the distribution, you will find a small server implementation, which is used to test the client.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: Cannot find head back for $id on POP3 server $name.</dt> 
<dd>The server told to have this message, but when asked for its headers, no single line was returned. Did the message get destroyed? Cast by getHeadAndBody()</dd> 
<dt>Error: Cannot read body for $id on POP3 server $name.</dt> 
<dd>The message's headers are retrieved from the server, but the body seems to be lost. Did the message get destroyed between reading the header and reading the body? Cast by getHeadAndBody()</dd> 
<dt>Error: Folder $name is opened read-only</dt> 
<dd>You can not write to this folder unless you have opened the folder to write or append with new(access), or the &quot;force&quot; option is set &quot;true&quot;. Cast by write()</dd> 
<dt>Warning: Message $id on POP3 server $name disappeared.</dt> 
<dd>The server indicated the existence of this message before, however it has no information about the message anymore. Cast by getHeadAndBody()</dd> 
<dt>Warning: POP3 folders cannot be deleted.</dt> 
<dd>Each user has only one POP3 folder on a server. This folder is created and deleted by the server's administrator only. Cast by delete()</dd> 
<dt>Error: cannot create POP3 client for $name.</dt> 
<dd>The connection to the POP3 server cannot be established. You may see more, related, error messages about the failure. Cast by popClient()</dd> 
<dt>Warning: changes not written to read-only folder $name.</dt> 
<dd>You have opened the folder read-only --which is the default set by new(access)--, made modifications, and now want to close it. Set close(force) if you want to overrule the access mode, or close the folder with close(write) set to &quot;NEVER&quot;. Cast by close()</dd> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Error: copying failed for one message.</dt> 
<dd>For some reason, for instance disk full, removed by external process, or read-protection, it is impossible to copy one of the messages. Copying will proceed for the other messages. Cast by copyTo()</dd> 
<dt>Error: destination folder $name is not writable.</dt> 
<dd>The folder where the messages are copied to is not opened with write access (see new(access)). This has no relation with write permission to the folder which is controlled by your operating system. Cast by copyTo()</dd> 
<dt>Warning: different messages with id $msgid.</dt> 
<dd>The message id is discovered more than once within the same folder, but the content of the message seems to be different. This should not be possible: each message must be unique. Cast by messageId()</dd> 
<dt>Error: invalid timespan '$span'.</dt> 
<dd>The string does not follow the strict rules of the time span syntax which is permitted as parameter. Cast by timespan2seconds()</dd> 
<dt>Warning: message $id disappeared from POP3 server $name.</dt> 
<dd>Cast by getHead()</dd> 
<dt>Warning: message-id '$msgid' does not contain a domain.</dt> 
<dd>According to the RFCs, message-ids need to contain a unique random part, then an &quot;@&quot;, and then a domain name. This is made to avoid the creation of two messages with the same id. The warning emerges when the &quot;@&quot; is missing from the string. Cast by messageId()</dd> 
<dt>Error: unknown value to folder-&gt;close(write =&gt; $when).</dt> 
<dd>Cast by close()</dd> 
<dt>Warning: update of $count messages ignored for POP3 folder $name.</dt> 
<dd>The standard POP3 implementation does not support writing from client back to the server. Therefore, modifications may be lost. Cast by writeMessages()</dd> 
<dt>Error: you cannot write a message to a pop server (yet)</dt> 
<dd>Some extensions to the POP3 protocol do permit writing messages to the server, but the standard protocol only implements retreival. Feel invited to extend our implementation with writing. Cast by addMessage()</dd> 
<dt>Error: you cannot write messages to a pop server (yet)</dt> 
<dd>Cast by addMessages()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box-POP3 version 4.02, built on April 10, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

---
title: "Mail::Box::Net(3)"
name: "mail-box-net"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-net/"
description: "Mail::Box::Net – handle folders which are stored remote."
---

<p>Mail::Box::Net – handle folders which are stored remote.</p> <h2>INHERITANCE</h2>
<pre> Mail::Box::Net
   is a Mail::Box
   is a Mail::Reporter
 Mail::Box::Net is extended by
   Mail::Box::IMAP4
   Mail::Box::POP3
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # Do not instantiate this object directly</code></pre><h2>DESCRIPTION</h2>
<p>At the moment, this object is extended by</p>
<ul> <li>Mail::Box::POP3 <p>Implements the POP3 protocol.</p> </li> <li>Mail::Box::IMAP4 <p>Implements the IMAP4 protocol.</p> </li>
</ul>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Box.</p> <h2>OVERLOADED</h2>
<p>Extends &quot;OVERLOADED&quot; in Mail::Box.</p>
<dl> 
<dt>overload: <b>'&quot;&quot;'</b> stringification</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Box</dd> 
<dt>overload: <b>'@{}'</b> use as ARRAY</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Box</dd> 
<dt>overload: <b>cmp</b> string comparison</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Box</dd>
</dl> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Box.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Box.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Box  <pre> -Option           --Defined in     --Default
  access             Mail::Box        'r'
  body_delayed_type  Mail::Box        Mail::Message::Body::Delayed
  body_type          Mail::Box        Mail::Message::Body::Lines
  coerce_options     Mail::Box        +[]
  create             Mail::Box        false
  extract            Mail::Box        10240
  field_type         Mail::Box        undef
  fix_headers        Mail::Box        false
  folder             Mail::Box        '/'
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
  message_type       Mail::Box        &lt;folder-class&gt;::Message
  multipart_type     Mail::Box        Mail::Message::Body::Multipart
  password                            undef
  remove_when_empty  Mail::Box        &lt;false&gt;
  save_on_exit       Mail::Box        true
  server_name                         undef
  server_port                         undef
  trusted            Mail::Box        &lt;false&gt;
  username                            undef
    </pre> </dd>
</dl> <dl> 
<dt>access =&gt; $mode</dt> 
 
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
<dd>The $password which is required to contact the remote server.</dd> 
<dt>remove_when_empty =&gt; BOOLEAN</dt> 
 
<dt>save_on_exit =&gt; BOOLEAN</dt> 
 
<dt>server_name =&gt; $host</dt> 
<dd>The name of the $host which contains the remote mail server.</dd> 
<dt>server_port =&gt; $number</dt> 
<dd>Port $number in use by the server application.</dd> 
<dt>trusted =&gt; BOOLEAN</dt> 
 
<dt>username =&gt; $username</dt> 
<dd>The username which is to be used for the remote server.</dd>
</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Box.</p>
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
<p>Extends &quot;The folder&quot; in Mail::Box.</p>
<dl> 
<dt>$obj-&gt;<b>addMessage</b>($message, %options)</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>addMessages</b>(@messages)</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd> 
<dt>$class-&gt;<b>appendMessages</b>(%options)</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>close</b>(%options)</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>copyTo</b>($folder, %options)</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>delete</b>(%options)</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>organization</b>()</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>size</b>()</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>update</b>(%options)</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>url</b>()</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd>
</dl> <h3>Folder flags</h3>
<p>Extends &quot;Folder flags&quot; in Mail::Box.</p>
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
<p>Extends &quot;The messages&quot; in Mail::Box.</p>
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
<p>Extends &quot;Sub-folders&quot; in Mail::Box.</p>
<dl> 
<dt>$any-&gt;<b>listSubFolders</b>(%options)</dt> 
<dd>Inherited, see &quot;Sub-folders&quot; in Mail::Box</dd> 
<dt>$any-&gt;<b>nameOfSubFolder</b>( $subname, [$parentname] )</dt> 
<dd>Inherited, see &quot;Sub-folders&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>openRelatedFolder</b>(%options)</dt> 
<dd>Inherited, see &quot;Sub-folders&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>openSubFolder</b>($subname, %options)</dt> 
<dd>Inherited, see &quot;Sub-folders&quot; in Mail::Box</dd> 
<dt>$any-&gt;<b>topFolderWithMessages</b>()</dt> 
<dd>Inherited, see &quot;Sub-folders&quot; in Mail::Box</dd>
</dl> <h3>Internals</h3>
<p>Extends &quot;Internals&quot; in Mail::Box.</p>
<dl> 
<dt>$obj-&gt;<b>coerce</b>($message, %options)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$any-&gt;<b>create</b>($folder, %options)</dt> 
<dd>Create a new folder on the remote server. Improves base, see &quot;Internals&quot; in Mail::Box  <pre> -Option   --Defined in--Default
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
<dt>$obj-&gt;<b>lineSeparator</b>( [&lt;STRING|'CR'|'LF'|'CRLF'&gt;] )</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>locker</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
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
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd>
</dl> <h3>Other methods</h3>
<p>Extends &quot;Other methods&quot; in Mail::Box.</p>
<dl> 
<dt>$any-&gt;<b>timespan2seconds</b>($time)</dt> 
<dd>Inherited, see &quot;Other methods&quot; in Mail::Box</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Box.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Box.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Box</dd>
</dl> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in Mail::Box.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: Folder $name is opened read-only</dt> 
<dd>You can not write to this folder unless you have opened the folder to write or append with new(access), or the &quot;force&quot; option is set &quot;true&quot;. Cast by write()</dd> 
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
<dt>Warning: folder $name not deleted: not writable.</dt> 
<dd>The folder must be opened with write access via new(access), otherwise removing it will be refused. So, you may have write-access according to the operating system, but that will not automatically mean that this &quot;delete&quot; method permits you to. The reverse remark is valid as well. Cast by delete()</dd> 
<dt>Error: invalid timespan '$span'.</dt> 
<dd>The string does not follow the strict rules of the time span syntax which is permitted as parameter. Cast by timespan2seconds()</dd> 
<dt>Warning: message-id '$msgid' does not contain a domain.</dt> 
<dd>According to the RFCs, message-ids need to contain a unique random part, then an &quot;@&quot;, and then a domain name. This is made to avoid the creation of two messages with the same id. The warning emerges when the &quot;@&quot; is missing from the string. Cast by messageId()</dd> 
<dt>Warning: the term 'hostname' is confusing wrt folder. You probably need 'server_name'.</dt> 
<dd>Cast by new()</dd> 
<dt>Error: unknown value to folder-&gt;close(write =&gt; $when).</dt> 
<dd>Cast by close()</dd> 
<dt>Error: you cannot add a message which is already part of a folder to a new one. Please use moveTo or copyTo.</dt> 
<dd>Cast by addMessage()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box version 4.02, built on April 10, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

---
title: "Mail::Box::Maildir(3)"
name: "mail-box-maildir"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-maildir/"
description: "Mail::Box::Maildir – handle Maildir folders"
---

<p>Mail::Box::Maildir – handle Maildir folders</p> <h2>INHERITANCE</h2>
<pre> Mail::Box::Maildir
   is a Mail::Box::Dir
   is a Mail::Box
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::Box::Maildir;
  my $folder = Mail::Box::Maildir-&gt;new(folder =&gt; $ENV{MAIL}, ...);</code></pre><h2>DESCRIPTION</h2>
<p>This documentation describes how Maildir mailboxes work, and what you can do with the Maildir folder object &quot;Mail::Box::Maildir&quot;.</p>
<p>Maildir is <b>not supported for Windows</b>, because it create filenames which are not accepted by the Windows system.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Box::Dir.</p> <h2>OVERLOADED</h2>
<p>Extends &quot;OVERLOADED&quot; in Mail::Box::Dir.</p>
<dl> 
<dt>overload: <b>'&quot;&quot;'</b> stringification</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Box</dd> 
<dt>overload: <b>'@{}'</b> use as ARRAY</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Box</dd> 
<dt>overload: <b>cmp</b> string comparison</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Box</dd>
</dl> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Box::Dir.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Box::Dir.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Box  <pre> -Option           --Defined in     --Default
  accept_new                          false
  access             Mail::Box        'r'
  body_delayed_type  Mail::Box        Mail::Message::Body::Delayed
  body_type          Mail::Box        Mail::Message::Body::Lines
  coerce_options     Mail::Box        +[]
  create             Mail::Box        false
  directory          Mail::Box::Dir   &lt;derived from folder name&gt;
  extract            Mail::Box        10240
  field_type         Mail::Box        undef
  fix_headers        Mail::Box        false
  folder             Mail::Box        $ENV{MAIL}
  folderdir          Mail::Box        $ENV{HOME}/.maildir
  head_delayed_type  Mail::Box        Mail::Message::Head::Delayed
  head_type          Mail::Box        Mail::Message::Head::Complete
  keep_dups          Mail::Box        false
  lock_file          Mail::Box        &lt;not used&gt;
  lock_timeout       Mail::Box        &lt;not used&gt;
  lock_type          Mail::Box        'NONE' (constant)
  lock_wait          Mail::Box        &lt;not used&gt;
  locker             Mail::Box        undef
  manager            Mail::Box        undef
  message_type       Mail::Box        &lt;folder-class&gt;::Message
  multipart_type     Mail::Box        Mail::Message::Body::Multipart
  remove_when_empty  Mail::Box        true
  save_on_exit       Mail::Box        true
  trusted            Mail::Box        &lt;depends on folder location&gt;
    </pre> </dd>
</dl> <dl> 
<dt>accept_new =&gt; BOOLEAN</dt> 
<dd>When the folder is open, some messages may be stored in the &quot;new&quot; sub-directory. By default, these messages are immediately moved to the &quot;cur&quot; directory when the folder is opened. Otherwise, you have to call <b>acceptMessages()</b> or <b>Mail::Box::Maildir::Message::accept()</b>.</dd> 
<dt>access =&gt; $mode</dt> 
 
<dt>body_delayed_type =&gt; CLASS</dt> 
 
<dt>body_type =&gt; CLASS|CODE</dt> 
 
<dt>coerce_options =&gt; ARRAY</dt> 
 
<dt>create =&gt; BOOLEAN</dt> 
 
<dt>directory =&gt; $directory</dt> 
 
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
 
<dt>remove_when_empty =&gt; BOOLEAN</dt> 
 
<dt>save_on_exit =&gt; BOOLEAN</dt> 
 
<dt>trusted =&gt; BOOLEAN</dt> 

</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Box::Dir.</p>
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
<p>Extends &quot;The folder&quot; in Mail::Box::Dir.</p>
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
<dt>$obj-&gt;<b>directory</b>()</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box::Dir</dd> 
<dt>$obj-&gt;<b>organization</b>()</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>size</b>()</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>update</b>(%options)</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>url</b>()</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd>
</dl> <h3>Folder flags</h3>
<p>Extends &quot;Folder flags&quot; in Mail::Box::Dir.</p>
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
<p>Extends &quot;The messages&quot; in Mail::Box::Dir.</p>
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
<p>Extends &quot;Sub-folders&quot; in Mail::Box::Dir.</p>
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
<p>Extends &quot;Internals&quot; in Mail::Box::Dir.</p>
<dl> 
<dt>$obj-&gt;<b>acceptMessages</b>()</dt> 
<dd>Accept all messages which are waiting in the &quot;new&quot; directory to be moved to the &quot;cur&quot; directory. This will not rescan the directory for newly arrived messages, because that's a task for <b>update()</b>.</dd> 
<dt>$class-&gt;<b>appendMessage</b>(%options)</dt> 
 
<dt>$obj-&gt;<b>coerce</b>($message, %options)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$any-&gt;<b>create</b>($foldername, %options)</dt> 
<dd>[4.000] Returns the created directory. Improves base, see &quot;Internals&quot; in Mail::Box  <pre> -Option   --Defined in--Default
  folderdir  Mail::Box   undef
    </pre> </dd>
</dl> <dl> 
<dt>folderdir =&gt; $directory</dt> 

</dl> 
<dl> 
<dt>$any-&gt;<b>createDirs</b>($folderdir)</dt> 
<dd>The $folderdir contains the absolute path of the location where the messages are kept. Maildir folders contain a &quot;tmp&quot;, &quot;new&quot;, and &quot;cur&quot; sub-directory within that folder directory as well. This method will ensure that all directories exist. Returns &quot;false&quot; on failure.</dd> 
<dt>$obj-&gt;<b>determineBodyType</b>($message, $head)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$any-&gt;<b>folderIsEmpty</b>($folderdir)</dt> 
<dd>Checks whether the folder whose directory is specified as absolute $folderdir is empty or not. A folder is empty when the &quot;tmp&quot;, &quot;new&quot;, and &quot;cur&quot; subdirectories are empty and some files which are left there by application programs. The maildir spec explicitly states: &quot;.qmail&quot;, &quot;bulletintime&quot;, &quot;bulletinlock&quot; and &quot;seriallock&quot;. If any other files are found, the directory is considered not-empty.</dd> 
<dt>$obj-&gt;<b>folderToDirectory</b>($foldername, $folderdir)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box::Dir</dd> 
<dt>$class-&gt;<b>foundIn</b>( [$foldername], %options )</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>lineSeparator</b>( [&lt;STRING|'CR'|'LF'|'CRLF'&gt;] )</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>locker</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>messageInFile</b>($filename)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box::Dir</dd> 
<dt>$obj-&gt;<b>read</b>(%options)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>readMessageFilenames</b>($directory)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box::Dir</dd> 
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
<dt>$obj-&gt;<b>writeMessages</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box  <pre> -Option  --Defined in--Default
  messages  Mail::Box   &lt;required&gt;
    </pre> </dd>
</dl> <dl> 
<dt>messages =&gt; ARRAY</dt> 

</dl>  <h3>Other methods</h3>
<p>Extends &quot;Other methods&quot; in Mail::Box::Dir.</p>
<dl> 
<dt>$any-&gt;<b>timespan2seconds</b>($time)</dt> 
<dd>Inherited, see &quot;Other methods&quot; in Mail::Box</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Box::Dir.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Box::Dir.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Box</dd>
</dl> <h2>DETAILS</h2>
<p>The explanation is complicated, but for normal use you should bother yourself with all details.</p>
<p>Extends &quot;DETAILS&quot; in Mail::Box::Dir.</p> <h3>Different kinds of folders</h3>
<p>Extends &quot;Different kinds of folders&quot; in Mail::Box::Dir.</p> <h3>Available folder types</h3>
<p>Extends &quot;Available folder types&quot; in Mail::Box::Dir.</p> <h3>Folder class implementation</h3>
<p>Extends &quot;Folder class implementation&quot; in Mail::Box::Dir.</p> <h3>How MAILDIR folders work</h3>
<p>Maildir-type folders use a directory to store the messages of one folder. Each message is stored in a separate file. This seems useful, because changes in a folder change only a few of these small files, in contrast with file-based folders where changes in a folder cause rewrites of huge folder-files.</p>
<p>However, Maildir based folders perform very bad if you need header information of all messages. For instance, if you want to have full knowledge about all message-threads (see Mail::Box::Thread::Manager) in the folder, it requires to read all header lines in all message files. And usually, reading your messages as threads is desired. Maildir maintains a tiny amount of info visible in the filename, which may make it perform just a little bit faster than MH.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: Cannot append Maildir message in $new to folder $self.</dt> 
<dd>The message (or messages) could not be stored in the right directories for the Maildir folder. Cast by appendMessage()</dd> 
<dt>Error: Cannot create Maildir message file $new.</dt> 
<dd>A message is converted from some other message format into a Maildir format by writing it to a file with a name which contains the status flags of the message. Apparently, creating this file failed. Cast by coerce()</dd> 
<dt>Fault: Cannot create directory $dir: $!</dt> 
<dd>Cast by appendMessage()</dd> 
<dt>Error: Folder $name is opened read-only</dt> 
<dd>You can not write to this folder unless you have opened the folder to write or append with new(access), or the &quot;force&quot; option is set &quot;true&quot;. Cast by write()</dd> 
<dt>Fault: cannot create Maildir directory $dir: $!</dt> 
<dd>A Maildir folder is represented by a directory, with some sub-directories. The top folder directory could not be created for the reason indicated. Cast by createDirs()</dd> 
<dt>Fault: cannot create Maildir subdir $dir: $!</dt> 
<dd>Each Maildir folder has three sub-directories for administration: &quot;new&quot;, &quot;tmp&quot;, and &quot;cur&quot;. The mentioned directory could not be created for the indicated reason. Cast by createDirs()</dd> 
<dt>Fault: cannot create directory $dir: $!</dt> 
<dd>Cast by writeMessages()</dd> 
<dt>Fault: cannot create file $file: $!</dt> 
<dd>Cast by writeMessages()</dd> 
<dt>Fault: cannot rename $from to $to: $!</dt> 
<dd>Cast by writeMessages()</dd> 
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
<dt>Error: no locking possible for maildir folders.</dt> 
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

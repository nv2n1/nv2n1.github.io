---
title: "Mail::Box::Mbox(3)"
name: "mail-box-mbox"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-mbox/"
description: "Mail::Box::Mbox – handle folders in Mbox format"
---

<p>Mail::Box::Mbox – handle folders in Mbox format</p> <h2>INHERITANCE</h2>
<pre> Mail::Box::Mbox
   is a Mail::Box::File
   is a Mail::Box
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::Box::Mbox;
  my $folder = Mail::Box::Mbox-&gt;new(folder =&gt; $ENV{MAIL}, ...);</code></pre><h2>DESCRIPTION</h2>
<p>This documentation describes how Mbox mailboxes work, and also describes what you can do with the Mbox folder object Mail::Box::Mbox.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Box::File.</p> <h2>OVERLOADED</h2>
<p>Extends &quot;OVERLOADED&quot; in Mail::Box::File.</p>
<dl> 
<dt>overload: <b>'&quot;&quot;'</b> stringification</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Box</dd> 
<dt>overload: <b>'@{}'</b> use as ARRAY</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Box</dd> 
<dt>overload: <b>cmp</b> string comparison</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Box</dd>
</dl> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Box::File.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Box::File.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Box  <pre> -Option             --Defined in     --Default
  access               Mail::Box        'r'
  body_delayed_type    Mail::Box        Mail::Message::Body::Delayed
  body_type            Mail::Box::File  &lt;see description&gt;
  coerce_options       Mail::Box        +[]
  create               Mail::Box        false
  extract              Mail::Box        10240
  field_type           Mail::Box        undef
  fix_headers          Mail::Box        false
  folder               Mail::Box        $ENV{MAIL}
  folderdir            Mail::Box        $ENV{HOME}.'/Mail'
  head_delayed_type    Mail::Box        Mail::Message::Head::Delayed
  head_type            Mail::Box        Mail::Message::Head::Complete
  keep_dups            Mail::Box        false
  lock_extension       Mail::Box::File  '.lock'
  lock_file            Mail::Box        &lt;foldername&gt;&lt;lock-extension&gt;
  lock_timeout         Mail::Box        1 hour
  lock_type            Mail::Box        Mail::Box::Locker::DotLock
  lock_wait            Mail::Box        10 seconds
  locker               Mail::Box        undef
  manager              Mail::Box        undef
  message_type         Mail::Box        Mail::Box::Mbox::Message
  multipart_type       Mail::Box        Mail::Message::Body::Multipart
  remove_when_empty    Mail::Box        true
  save_on_exit         Mail::Box        true
  subfolder_extension                   '.d'
  trusted              Mail::Box        &lt;depends on folder location&gt;
  write_policy         Mail::Box::File  undef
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
 
<dt>lock_extension =&gt; $file|STRING</dt> 
 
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
 
<dt>subfolder_extension =&gt; STRING</dt> 
<dd>Mbox folders do not support sub-folders. However, this module can simulate sub-directories if the user wants it to. When a subfolder of folder &quot;xyz&quot; is created, we create a directory which is called &quot;xyz.d&quot; to contain them. This extension &quot;.d&quot; can be changed using this option.</dd> 
<dt>trusted =&gt; BOOLEAN</dt> 
 
<dt>write_policy =&gt; 'REPLACE'|'INPLACE'|undef</dt> 

</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Box::File.</p>
<dl> 
<dt>$obj-&gt;<b>filename</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::File</dd> 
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
<dt>$obj-&gt;<b>subfolderExtension</b>()</dt> 
 
<dt>$obj-&gt;<b>type</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box</dd>
</dl> <h3>The folder</h3>
<p>Extends &quot;The folder&quot; in Mail::Box::File.</p>
<dl> 
<dt>$obj-&gt;<b>addMessage</b>($message, %options)</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>addMessages</b>(@messages)</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd> 
<dt>$class-&gt;<b>appendMessages</b>(%options)</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box::File</dd> 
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
<p>Extends &quot;Folder flags&quot; in Mail::Box::File.</p>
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
<p>Extends &quot;The messages&quot; in Mail::Box::File.</p>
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
<p>Extends &quot;Sub-folders&quot; in Mail::Box::File.</p>
<dl> 
<dt>$any-&gt;<b>listSubFolders</b>(%options)</dt> 
<dd>Inherited, see &quot;Sub-folders&quot; in Mail::Box  <pre> -Option             --Defined in     --Default
  check                Mail::Box        false
  folder               Mail::Box        &lt;from calling object&gt;
  folderdir            Mail::Box        &lt;from folder&gt;
  skip_empty           Mail::Box        false
  subfolder_extension                   &lt;from object&gt;
    </pre> </dd>
</dl> <dl> 
<dt>check =&gt; BOOLEAN</dt> 
 
<dt>folder =&gt; $name</dt> 
 
<dt>folderdir =&gt; $dir</dt> 
 
<dt>skip_empty =&gt; BOOL</dt> 
 
<dt>subfolder_extension =&gt; STRING</dt> 
<dd>When the method is called on an open folder, the extension defined by it is used to detect sub-folders by default. Otherwise, '.d' is taken.</dd>
</dl> 
<dl> 
<dt>$any-&gt;<b>nameOfSubFolder</b>( $subname, [$parentname] )</dt> 
<dd>Inherited, see &quot;Sub-folders&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>openRelatedFolder</b>(%options)</dt> 
<dd>Inherited, see &quot;Sub-folders&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>openSubFolder</b>($subname, %options)</dt> 
<dd>Inherited, see &quot;Sub-folders&quot; in Mail::Box</dd> 
<dt>$any-&gt;<b>topFolderWithMessages</b>()</dt> 
<dd>Inherited, see &quot;Sub-folders&quot; in Mail::Box</dd>
</dl> <h3>Internals</h3>
<p>Extends &quot;Internals&quot; in Mail::Box::File.</p>
<dl> 
<dt>$obj-&gt;<b>coerce</b>($message, %options)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$any-&gt;<b>create</b>($foldername, %options)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box  <pre> -Option             --Defined in     --Default
  folderdir            Mail::Box        undef
  subfolder_extension                   undef
    </pre> </dd>
</dl> <dl> 
<dt>folderdir =&gt; $directory</dt> 
 
<dt>subfolder_extension =&gt; STRING</dt> 
<dd>If a directory is found on the location of the folder to be created, this STRING is used to extend that directory name with. This will cause the directory to be seen as sub-folder for the created folder. This argument is passed to <b>folderToFilename()</b>.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>determineBodyType</b>($message, $head)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$any-&gt;<b>folderToFilename</b>( $foldername, $folderdir, [$extension] )</dt> 
<dd>Translate a folder name into a filename, using the $folderdir value to replace a leading “&quot;=&quot;”. If no $extension is specified and this method is called as instance method, new(subfolder_extension) is used. Otherwise, the extension default to “&quot;.d&quot;”. Improves base, see &quot;Internals&quot; in Mail::Box::File</dd> 
<dt>$class-&gt;<b>foundIn</b>( [$foldername], %options )</dt> 
<dd>If no $foldername is specified, then the value of the &quot;folder&quot; option is taken. A mbox folder is a file which starts with a separator line: a line with “&quot;From␣&quot;” as first characters. Blank lines which start the file are ignored, which is not for all MUA's acceptable. Improves base, see &quot;Internals&quot; in Mail::Box  <pre> -Option             --Defined in     --Default
  folder                                undef
  folderdir            Mail::Box        undef
  subfolder_extension                   &lt;from object&gt;
    </pre> </dd>
</dl> <dl> 
<dt>folder =&gt; $name</dt> 
 
<dt>folderdir =&gt; $directory</dt> 
 
<dt>subfolder_extension =&gt; STRING</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>lineSeparator</b>( [&lt;STRING|'CR'|'LF'|'CRLF'&gt;] )</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>locker</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>messageCreateOptions</b>( [$type, $config] )</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box::File</dd> 
<dt>$obj-&gt;<b>moveAwaySubFolder</b>($directory, $extension)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box::File</dd> 
<dt>$obj-&gt;<b>parser</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box::File</dd> 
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
<dd>Inherited, see &quot;Internals&quot; in Mail::Box::File</dd> 
<dt>$obj-&gt;<b>write</b>(%options)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box::File</dd> 
<dt>$obj-&gt;<b>writeMessages</b>(%options)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd>
</dl> <h3>Other methods</h3>
<p>Extends &quot;Other methods&quot; in Mail::Box::File.</p>
<dl> 
<dt>$any-&gt;<b>timespan2seconds</b>($time)</dt> 
<dd>Inherited, see &quot;Other methods&quot; in Mail::Box</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Box::File.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Box::File.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Box</dd>
</dl> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in Mail::Box::File.</p> <h3>Different kinds of folders</h3>
<p>Extends &quot;Different kinds of folders&quot; in Mail::Box::File.</p> <h3>Available folder types</h3>
<p>Extends &quot;Available folder types&quot; in Mail::Box::File.</p> <h3>Folder class implementation</h3>
<p>Extends &quot;Folder class implementation&quot; in Mail::Box::File.</p> <h3>File based folders</h3>
<p>Extends &quot;File based folders&quot; in Mail::Box::File.</p> <h3>How MBOX folders work</h3>
<p>MBOX folders store many messages in one file. Each message begins with a line which starts with the string &quot;From &quot;. Lines inside a message which accidentally start with &quot;From&quot; are, in the file, preceded by `&gt;'. This character is stripped when the message is read.</p>
<p>In this respect must be noted that the format of the MBOX files is not strictly defined. The exact content of the separator lines differ between Mail User Agents (MUA's). Besides, some MUAs (like mutt) forget to encode the &quot;From &quot; lines within message bodies, breaking other parsers....</p> <h3>Simulation of sub-folders</h3>
<p>MBOX folders do not have a sub-folder concept as directory based folders do, but this MBOX module tries to simulate them. In this implementation a directory like</p>

<pre>  Mail/subject1/
</pre>
<p>is taken as an empty folder &quot;Mail/subject1&quot;, with the folders in that directory as sub-folders for it. You may also use</p>

<pre>  Mail/subject1
  Mail/subject1.d/
</pre>
<p>where &quot;Mail/subject1&quot; is the folder, and the folders in the &quot;Mail/subject1.d&quot; directory are used as sub-folders. If your situation is similar to the first example and you want to put messages in that empty folder, the directory is automatically (and transparently) renamed, so that the second situation is reached.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: cannot append messages to folder file $file: $!</dt> 
<dd>Appending messages to a not-opened file-organized folder may fail when the operating system does not allow write access to the file at hand. Cast by appendMessages()</dd> 
<dt>Fault: cannot move away sub-folder $dir: $!</dt> 
<dd>Cast by moveAwaySubFolder()</dd> 
<dt>Warning: cannot remove folder $name file $filename: $!</dt> 
<dd>Writing an empty folder will usually cause that folder to be removed, which fails for the indicated reason. new(remove_when_empty) controls whether the empty folder will removed; setting it to &quot;false&quot; (0) may be needed to avoid this message. Cast by write()</dd> 
<dt>Fault: cannot replace $to by $from to update folder $name: $!</dt> 
<dd>The replace policy wrote a new folder file to update the existing, but was unable to give the final touch: replacing the old version of the folder file for the indicated reason. Cast by write()</dd> 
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
<dt>Error: file $name too short to get write message $msgnr ($size &lt; $expect)</dt> 
<dd>Mail::Box is lazy: it tries to leave messages in the folders until they are used, which saves time and memory usage. When this message appears, something is terribly wrong: some lazy message are needed for updating the folder, but they cannot be retrieved from the original file anymore. In this case, messages can be lost. <p>This message does appear regularly on Windows systems when using the 'replace' write policy. Please help to find the cause, probably something to do with Windows incorrectly handling multiple filehandles open in the same file. Cast by write()</p> </dd> 
<dt>Warning: folder $name not deleted: not writable.</dt> 
<dd>The folder must be opened with write access via new(access), otherwise removing it will be refused. So, you may have write-access according to the operating system, but that will not automatically mean that this &quot;delete&quot; method permits you to. The reverse remark is valid as well. Cast by delete()</dd> 
<dt>Error: invalid timespan '$span'.</dt> 
<dd>The string does not follow the strict rules of the time span syntax which is permitted as parameter. Cast by timespan2seconds()</dd> 
<dt>Warning: message-id '$msgid' does not contain a domain.</dt> 
<dd>According to the RFCs, message-ids need to contain a unique random part, then an &quot;@&quot;, and then a domain name. This is made to avoid the creation of two messages with the same id. The warning emerges when the &quot;@&quot; is missing from the string. Cast by messageId()</dd> 
<dt>Error: unable to update folder $name.</dt> 
<dd>When a folder is to be written, both replace and inplace write policies are tried, If both fail, the whole update fails. You may see other, related, error messages to indicate the real problem. Cast by write()</dd> 
<dt>Error: unknown value to folder-&gt;close(write =&gt; $when).</dt> 
<dd>Cast by close()</dd> 
<dt>Error: you cannot add a message which is already part of a folder to a new one. Please use moveTo or copyTo.</dt> 
<dd>Cast by addMessage()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box version 4.02, built on April 10, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

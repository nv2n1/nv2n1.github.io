---
title: "Mail::Box::File(3)"
name: "mail-box-file"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-file/"
description: "Mail::Box::File – handle file-based folders"
---

<p>Mail::Box::File – handle file-based folders</p> <h2>INHERITANCE</h2>
<pre> Mail::Box::File
   is a Mail::Box
   is a Mail::Reporter
 Mail::Box::File is extended by
   Mail::Box::Mbox
</pre>  <h2>DESCRIPTION</h2>
<p>&quot;Mail::Box::File&quot; is the base-class for all file-based folders: folders which bundle multiple messages into one single file. Usually, these messages are separated by a special line which indicates the start of the next one.</p>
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
  body_type                           &lt;see description&gt;
  coerce_options     Mail::Box        +[]
  create             Mail::Box        false
  extract            Mail::Box        10240
  field_type         Mail::Box        undef
  fix_headers        Mail::Box        false
  folder             Mail::Box        $ENV{MAIL}
  folderdir          Mail::Box        $ENV{HOME}.'/Mail'
  head_delayed_type  Mail::Box        Mail::Message::Head::Delayed
  head_type          Mail::Box        Mail::Message::Head::Complete
  keep_dups          Mail::Box        false
  lock_extension                      '.lock'
  lock_file          Mail::Box        &lt;foldername&gt;&lt;lock-extension&gt;
  lock_timeout       Mail::Box        1 hour
  lock_type          Mail::Box        Mail::Box::Locker::DotLock
  lock_wait          Mail::Box        10 seconds
  locker             Mail::Box        undef
  manager            Mail::Box        undef
  message_type       Mail::Box        Mail::Box::File::Message
  multipart_type     Mail::Box        Mail::Message::Body::Multipart
  remove_when_empty  Mail::Box        true
  save_on_exit       Mail::Box        true
  trusted            Mail::Box        &lt;depends on folder location&gt;
  write_policy                        undef
    </pre> </dd>
</dl> <dl> 
<dt>access =&gt; $mode</dt> 
 
<dt>body_delayed_type =&gt; CLASS</dt> 
 
<dt>body_type =&gt; CLASS|CODE</dt> 
<dd>The default &quot;body_type&quot; option for &quot;File&quot; folders, which will cause messages larger than 10kB to be stored in files and smaller files in memory, is implemented like this:  <pre>  sub determine_body_type($$)
  {   my $head = shift;
      my $size = shift || 0;
      'Mail::Message::Body::' . ($size &gt; 10000 ? 'File' : 'Lines');
  }
    </pre> </dd> 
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
<dd>When the dotlock locking mechanism is used, the lock is created with a hardlink to the folder file. For &quot;Mail::Box::File&quot; type of folders, this filename is by default named as the folder-file itself followed by &quot;.lock&quot;. For example: the &quot;Mail/inbox&quot; folder file will have a hardlink made as &quot;Mail/inbox.lock&quot;. <p>You may specify an absolute $file, a relative (to the folder's directory) filename, or an extension (preceded by a dot). So valid examples are:</p>  <pre>  .lock                  # appended to the folder's filename
  my_own_lockfile.test   # full filename, same dir
  /etc/passwd            # somewhere else
    </pre> <p>When the program runs with less privileges (as normal user), often the default inbox folder can not be locked with the lockfile name which is produced by default.</p> </dd> 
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
 
<dt>write_policy =&gt; 'REPLACE'|'INPLACE'|undef</dt> 
<dd>Sets the default write policy, as default for a later call to write(policy). With &quot;undef&quot;, the best policy is autodetected.</dd>
</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Box.</p>
<dl> 
<dt>$obj-&gt;<b>filename</b>()</dt> 
<dd>Returns the filename for this folder, which may be an absolute or relative path to the file. <p>» example:</p>  <pre>  print $folder-&gt;filename;
    </pre> </dd> 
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
<dd>Appending messages to a file based folder which is not opened is a little risky. In practice, this is often done without locking the folder. So, another application may write to the folder at the same time... :( Hopefully, all goes fast enough that the chance on collision is small. <p>All %options of <b>Mail::Box::Mbox::new()</b> can be supplied. Improves base, see &quot;The folder&quot; in Mail::Box</p>  <pre> -Option   --Defined in     --Default
  folder     Mail::Box        &lt;required&gt;
  lock_type                   NONE
  message    Mail::Box        undef
  messages   Mail::Box        undef
  share      Mail::Box        false
    </pre> </dd>
</dl> <dl> 
<dt>folder =&gt; $name</dt> 
 
<dt>lock_type =&gt; ...</dt> 
<dd>See Mail::Box::new(lock_type) for possible values.</dd> 
<dt>message =&gt; $message</dt> 
 
<dt>messages =&gt; $message|\@messages</dt> 
 
<dt>share =&gt; BOOLEAN</dt> 

</dl> 
<dl> 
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
<dt>$any-&gt;<b>create</b>($foldername, %options)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box  <pre> -Option   --Defined in--Default
  folderdir  Mail::Box   undef
    </pre> </dd>
</dl> <dl> 
<dt>folderdir =&gt; $directory</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>determineBodyType</b>($message, $head)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$any-&gt;<b>folderToFilename</b>( $foldername, $folderdir, [$subext] )</dt> 
<dd>Translate a $foldername into a filename, using the $folderdir value to replace a leading “&quot;&lt;= &quot;&gt;”. The optional $subext is only used for MBOX folders.</dd> 
<dt>$class-&gt;<b>foundIn</b>( [$foldername], %options )</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>lineSeparator</b>( [&lt;STRING|'CR'|'LF'|'CRLF'&gt;] )</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>locker</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>messageCreateOptions</b>( [$type, $config] )</dt> 
<dd>Returns a key-value list of options to be used each time a new message is read from a file. The list is preceded by the $type of message which has to be created. <p>This data is used by <b>readMessages()</b> and <b>updateMessages()</b>. With $type and $config, a new configuration is set.</p> </dd> 
<dt>$obj-&gt;<b>moveAwaySubFolder</b>($directory, $extension)</dt> 
<dd>The $directory is renamed by appending the $extension, which defaults to “&quot;.d&quot;”, to make place for a folder file on that specific location. &quot;false&quot; is returned if this failed.</dd> 
<dt>$obj-&gt;<b>parser</b>()</dt> 
<dd>Create a parser for this mailbox. The parser stays alive as long as the folder is open.</dd> 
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
<dd>For file based folders, the file handle stays open until the folder is closed. Update is therefore rather simple: move to the end of the last known message, and continue reading... Improves base, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>write</b>(%options)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box  <pre> -Option      --Defined in     --Default
  force         Mail::Box        false
  policy                         undef
  save_deleted  Mail::Box        false
    </pre> </dd>
</dl> <dl> 
<dt>force =&gt; BOOLEAN</dt> 
 
<dt>policy =&gt; 'REPLACE'|'INPLACE'|undef</dt> 
<dd>In what way will the mail folder be updated. If not specified during the write, the value of the new(write_policy) at folder creation is taken. <p>Valid values:</p> </dd>
</dl> <ul> <li>&quot;REPLACE&quot; <p>First a new folder is written in the same directory as the folder which has to be updated, and then a call to move will throw away the old immediately replacing it by the new.</p> <p>Writing in &quot;REPLACE&quot; module is slightly optimized: messages which are not modified are copied from file to file, byte by byte. This is much faster than printing the data which is will be done for modified messages.</p> </li> <li>&quot;INPLACE&quot; <p>The original folder file will be opened read/write. All message which where not changed will be left untouched, until the first deleted or modified message is detected. All further messages are printed again.</p> </li> <li>&quot;undef&quot; <p>As default, or when &quot;undef&quot; is explicitly specified, first &quot;REPLACE&quot; mode is tried. Only when that fails, an &quot;INPLACE&quot; update is performed.</p> </li>
</ul> <p>&quot;INPLACE&quot; will be much faster than &quot;REPLACE&quot; when applied on large folders, however requires the &quot;truncate&quot; function to be implemented on your operating system (at least available for recent versions of Linux, Solaris, Tru64, HPUX). It is also dangerous: when the program is interrupted during the update process, the folder is corrupted. Data may be lost.</p>
<p>However, in some cases it is not possible to write the folder with &quot;REPLACE&quot;. For instance, the usual incoming mail folder on UNIX is stored in a directory where a user can not write. Of course, the &quot;root&quot; and &quot;mail&quot; users can, but if you want to use this Perl module with permission of a normal user, you can only get it to work in &quot;INPLACE&quot; mode. Be warned that in this case folder locking via a lockfile is not possible as well.</p> <dl> 
<dt>save_deleted =&gt; BOOLEAN</dt> 

</dl> 
<dl> 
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
<p>Extends &quot;DETAILS&quot; in Mail::Box.</p> <h3>Different kinds of folders</h3>
<p>Extends &quot;Different kinds of folders&quot; in Mail::Box.</p> <h3>Available folder types</h3>
<p>Extends &quot;Available folder types&quot; in Mail::Box.</p> <h3>Folder class implementation</h3>
<p>Extends &quot;Folder class implementation&quot; in Mail::Box.</p> <h3>File based folders</h3>
<p>File based folders maintain a folder (a set of messages) in one single file. The advantage is that your folder has only one single name, which speeds-up access to all messages at once.</p>
<p>The disadvantage over directory based folder (see Mail::Box::Dir) is that you have to construct some means to keep all message apart, for instance by adding a message separator, and this will cause problems. Where access to all messages at once is faster in file based folders, access to a single message is (much) slower, because the whole folder must be read.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: cannot append messages to folder file $file: $!</dt> 
<dd>Appending messages to a not-opened file-organized folder may fail when the operating system does not allow write access to the file at hand. Cast by appendMessages()</dd> 
<dt>Fault: cannot create directory $dir for folder $name: $!</dt> 
<dd>While creating a file-organized folder, at most one level of directories is created above it. Apparently, more levels of directories are needed, or the operating system does not allow you to create the directory. Cast by create()</dd> 
<dt>Fault: cannot create folder file $file: $!</dt> 
<dd>The file-organized folder file cannot be created for the indicated reason. In common cases, the operating system does not grant you write access to the directory where the folder file should be stored. Cast by create()</dd> 
<dt>Error: cannot get a lock on $type folder $name.</dt> 
<dd>Cast by new()</dd> 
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
<dt>Warning: folder $name file $file is write-protected.</dt> 
<dd>The folder is opened writable or for appending via new(access), but the operating system does not permit writing to the $file. The folder will be opened read-only. Cast by new()</dd> 
<dt>Warning: folder $name not deleted: not writable.</dt> 
<dd>The folder must be opened with write access via new(access), otherwise removing it will be refused. So, you may have write-access according to the operating system, but that will not automatically mean that this &quot;delete&quot; method permits you to. The reverse remark is valid as well. Cast by delete()</dd> 
<dt>Error: folder file $name does not exist.</dt> 
<dd>Cast by new()</dd> 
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

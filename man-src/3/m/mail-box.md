---
title: "Mail::Box(3)"
name: "mail-box"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box/"
description: "Mail::Box – manage a mailbox, a folder with messages"
---

<p>Mail::Box – manage a mailbox, a folder with messages</p> <h2>INHERITANCE</h2>
<pre> Mail::Box
   is a Mail::Reporter
 Mail::Box is extended by
   Mail::Box::Dir
   Mail::Box::File
   Mail::Box::Net
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::Mbox::Mbox ();
  my $emails = Mail::Mbox::Mbox-&gt;new(folder =&gt; $ENV{MAIL});
  print $folder-&gt;name;
  print $folder-&gt;message(0);    # get the first message.
  $folder-&gt;message(3)-&gt;delete;  # delete the third message
  say "Folder size = ", $folder-&gt;nrMessages;
  # Iterate over the messages.
  foreach my $msg ($folder-&gt;messages) {...} # all messages
  foreach my $msg (@$folder) {...}          # all messages
  $folder-&gt;addMessage(Mail::Message-&gt;new(...));</code></pre><p>Managing multiple mailboxes:</p><pre><code>  use Mail::Box::Manager;
  my $mgr    = Mail::Box::Manager-&gt;new;
  my $folder = $mgr-&gt;open(folder =&gt; $ENV{MAIL}, ...);</code></pre><p>Tied-interface:</p><pre><code>  tie my(@inbox), 'Mail::Box::Tie::ARRAY', $folder;
  tie my(%inbox), 'Mail::Box::Tie::HASH', $inbox;
  # Four times the same:
  $inbox[3]-&gt;print;                 # tied
  $folder-&gt;[3]-&gt;print;              # overloaded folder
  $folder-&gt;message(3)-&gt;print;       # usual
  print $folder-&gt;[3];               # overloaded message
  # Twice times the same
  $inbox{$msgid}-&gt;print;            # tied
  $folder-&gt;messageId($msgid)-&gt;print;# usual</code></pre><h2>DESCRIPTION</h2>
<p>A Mail::Box::Manager creates &quot;Mail::Box&quot; objects. But you already knew, because you started with the Mail::Box-Overview manual page. That page is obligatory reading, sorry!</p>
<p><b>Be aware:</b> This module versions 4.0 and up is not fully compatible with older releases: mainly the exception handling has changed. When you need to upgrade, please read the wiki &lt;https://github.com/markov2/perl5-Mail-Box/wiki/&gt;. <b>Version 3 is still maintained</b> and may see new releases as well.</p>
<p>&quot;Mail::Box&quot; is the base class for accessing various types of mailboxes (folders) in a uniform manner. The various folder types vary on how they store their messages, but when some effort those differences could be hidden behind a general API. For example, some folders store many messages in one single file, where other store each message in a separate file within the same directory.</p>
<p>No object in your program will be of type &quot;Mail::Box&quot;: it is only used as base class for the real folder types. &quot;Mail::Box&quot; is extended by file, directory, and remote folder types. See &quot;Different kinds of folders&quot;</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Reporter.</p> <h2>OVERLOADED</h2>
<dl> 
<dt>overload: <b>'&quot;&quot;'</b> stringification</dt> 
<dd>The folder objects stringify to their name. This simplifies especially print statements and sorting a lot. <p>» example: use overloaded folder as string</p>  <pre>  # Three lines with overloading: resp. cmp, @{}, and &quot;&quot;
  foreach my $folder (sort @folders)
  {   my $msgcount = @$folder;
      print &quot;$folder contains $msgcount messages\n&quot;;
  }
    </pre> </dd> 
<dt>overload: <b>'@{}'</b> use as ARRAY</dt> 
<dd>When the folder is used as if it is a reference to an array, it will show the messages, like <b>messages()</b> and <b>message()</b> would do. <p>» example: use overloaded folder as array</p>  <pre>  my $msg = $folder-&gt;[3];
  my $msg = $folder-&gt;message(3);          # same
  foreach my $msg (@$folder) ...
  foreach my $msg ($folder-&gt;messages) ... # same
    </pre> </dd> 
<dt>overload: <b>cmp</b> string comparison</dt> 
<dd>Folders are compared based on their name. The sort rules are those of the build-in &quot;cmp&quot;.</dd>
</dl> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Reporter.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Reporter.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Open a new folder. A list of labeled %options for the mailbox can be supplied. Some options pertain to Mail::Box, and others are added by sub-classes. <p>To control delay-loading of messages, as well the headers as the bodies, a set of *_type options are available. &quot;extract&quot; determines whether we want delay-loading. Improves base, see &quot;Constructors&quot; in Mail::Reporter</p>  <pre> -Option           --Default
  access             'r'
  body_delayed_type  Mail::Message::Body::Delayed
  body_type          &lt;folder specific&gt;
  coerce_options     +[]
  create             false
  extract            10240
  field_type         undef
  fix_headers        false
  folder             $ENV{MAIL}
  folderdir          undef
  head_delayed_type  Mail::Message::Head::Delayed
  head_type          Mail::Message::Head::Complete
  keep_dups          false
  lock_file          undef
  lock_timeout       1 hour
  lock_type          Mail::Box::Locker::DotLock
  lock_wait          10 seconds
  locker             undef
  manager            undef
  message_type       &lt;folder-class&gt;::Message
  multipart_type     Mail::Message::Body::Multipart
  remove_when_empty  true
  save_on_exit       true
  trusted            &lt;depends on folder location&gt;
    </pre> </dd>
</dl> <dl> 
<dt>access =&gt; $mode</dt> 
<dd>Access-rights to the folder. Folders are opened for read-only (which means write-protected) by default! The $mode can be 'r' (read-only, default), 'a' (append only), 'rw' (read-write), and 'd' (delete only). <p>This $mode describes the abstract folder access: how the underlaying files are really accessed depends on the action which needs to take place.</p> <p>Be warned: writing a MBOX type folder may create a new file to replace the old folder. The permissions and owner of the file may get changed by this.</p> </dd> 
<dt>body_delayed_type =&gt; CLASS</dt> 
<dd>The bodies which are delayed: which will be read from file when it is needed, but not before.</dd> 
<dt>body_type =&gt; CLASS|CODE</dt> 
<dd>When messages are read from a folder-file, the headers will be stored in a &quot;head_type&quot; object. For the body, however, there is a range of choices about type, which are all described in Mail::Message::Body. <p>Specify a CODE-reference which produces the body-type to be created, or a CLASS of the body which is used when the body is not a multipart or nested. In case of a code reference, the header structure is passed as first argument to the routine.</p> <p>Do <i>not</i> return a delayed body-type (like &quot;::Delayed&quot;), because that is determined by the &quot;extract&quot; option while the folder is opened. Even delayed message will require some real body type when they get parsed eventually. Multiparts and nested messages are also outside your control.</p> <p>For instance:</p>  <pre>  $mgr-&gt;open('InBox', body_type =&gt; \&amp;which_body);
  sub which_body($) {
      my $head = shift;
      my $size = $head-&gt;guessBodySize || 0;
      my $type = $size &gt; 100000 ? 'File' : 'Lines';
      &quot;Mail::Message::Body::$type&quot;;
  }
    </pre> <p>The default depends on the mail-folder type, although the general default is Mail::Message::Body::Lines. Please check the applicable manual pages.</p> </dd> 
<dt>coerce_options =&gt; ARRAY</dt> 
<dd>Keep configuration information for messages which are coerced into the specified folder type, starting with a different folder type (or even no folder at all). Messages which are coerced are always fully read, so this kind of information does not need to be kept here.</dd> 
<dt>create =&gt; BOOLEAN</dt> 
<dd>Automatically create the folder when it does not exist yet. This will only work when access is granted for writing or appending to the folder. <p>Be careful: you may create a different folder type than you expect unless you explicitly specify Mail::Box::Manager::open(type).</p> </dd> 
<dt>extract =&gt; INTEGER|CODE|METHOD|'LAZY'|'ALWAYS'</dt> 
<dd>Defines when to parse (process) the content of the message. When the header of a message is read, you may want to postpone the reading of the body: header information is more often needed than the body data, so why parse it always together? The cost of delaying is not too high, and with some luck you may never need parsing the body. <p>If you supply an INTEGER to this option, bodies of those messages with a total size less than that number will be extracted from the folder only when necessary. Messages where the size (in the &quot;Content-Length&quot; field) is not included in the header, like often the case for multiparts and nested messages, will not be extracted by default.</p> <p>If you supply a CODE reference, that subroutine is called every time that the extraction mechanism wants to determine whether to parse the body or not. The subroutine is called with the following arguments:</p>  <pre>  CODE-&gt;(FOLDER, HEAD)
    </pre> <p>where FOLDER is a reference to the folder we are reading. HEAD refers to the Mail::Message::Head::Complete head of the message at hand. The routine must return a &quot;true&quot; value (extract now) or a &quot;false&quot; value (be lazy, do not parse yet). Think about using the <b>Mail::Message::Head::guessBodySize()</b> and <b>Mail::Message::guessTimestamp()</b> on the header to determine your choice.</p> <p>The third possibility is to specify the NAME of a method. In that case, for each message is called:</p>  <pre>  FOLDER-&gt;NAME(HEAD)
    </pre> <p>Where each component has the same meaning as described above.</p> <p>The fourth way to use this option involves constants: with &quot;LAZY&quot; all messages will be delayed. With &quot;ALWAYS&quot; you enforce unconditional parsing, no delaying will take place. The latter is usuful when you are sure you always need all the messages in the folder.</p>  <pre>  $folder-&gt;new(extract =&gt; 'LAZY');  # Very lazy
  $folder-&gt;new(extract =&gt; 10000);   # Less than 10kB
  # same, but implemented yourself
  $folder-&gt;new(extract =&gt; &amp;large);
  sub large($) {
     my ($f, $head) = @_;
     my $size = $head-&gt;guessBodySize;
     defined $size ? $size &lt; 10000 : 1
  };
  # method call by name, useful for Mail::Box
  # extensions. The example selects all messages
  # sent by you to be loaded without delay.
  # Other messages will be delayed.
  $folder-&gt;new(extract =&gt; 'sent_by_me');
  sub Mail::Box::send_by_me($) {
      my ($self, $header) = @_;
      $header-&gt;get('from') =~ m/\bmy\@example.com\b/i;
  }
    </pre> </dd> 
<dt>field_type =&gt; $class</dt> 
<dd>The type of the fields to be used in a header. Must extend Mail::Message::Field.</dd> 
<dt>fix_headers =&gt; BOOLEAN</dt> 
<dd>Broken MIME headers usually stop the parser: all lines not parsed are added to the body of the message. With this flag set, the erroneous line is added to the previous header field and parsing is continued. See Mail::Box::Parser::Perl::new(fix_header_errors).</dd> 
<dt>folder =&gt; $name</dt> 
<dd>Which folder to open (for reading or writing). When used for reading (the &quot;access&quot; option set to “&quot;r&quot;” or “&quot;a&quot;”) the mailbox should already exist and must be readable. The file or directory of the mailbox need not exist if it is opened for reading and writing (“&quot;rw&quot;”). Write-permission is checked when opening an existing mailbox. <p>The folder name can be preceded by a “&quot;=&quot;”, to indicate that it is named relative to the directory specified in new(folderdir). Otherwise, it is taken as relative or absolute path.</p> </dd> 
<dt>folderdir =&gt; $directory</dt> 
<dd>Where are folders to be found by default? A folder-name may be preceded by a equals-sign (“&quot;=&quot;”, a &quot;mutt&quot; convension) to explicitly state that the folder is located below the default directory. For example: in case “&quot;folderdir =&gt; '/tmp'&gt;&gt;” and “&quot;folder =&gt; '=abc'&quot;”, the name of the folder-file is '/tmp/abc'. Each folder type has already some default set.&quot;</dd> 
<dt>head_delayed_type =&gt; $class</dt> 
<dd>The headers which are delayed: which will be read from file when it is needed, but not before.</dd> 
<dt>head_type =&gt; $class</dt> 
<dd>The type of header which contains all header information. Must extend Mail::Message::Head::Complete.</dd> 
<dt>keep_dups =&gt; BOOLEAN</dt> 
<dd>Indicates whether or not duplicate messages within the folder should be retained. A message is considered to be a duplicate if its message-id is the same as a previously parsed message within the same folder. If this option is &quot;false&quot; (the default) such messages are automatically deleted, because it is considered useless to store the same message twice.</dd> 
<dt>lock_file =&gt; $file</dt> 
<dd>The name of the $file which is used to lock. This must be specified when locking is to be used.</dd> 
<dt>lock_timeout =&gt; $seconds</dt> 
<dd>When the lock file is older than the specified number of $seconds, it is considered a mistake. The original lock is released, and accepted for this folder.</dd> 
<dt>lock_type =&gt; $class|$name|\@names</dt> 
<dd>The type of the locker object. This may be a $class which extends Mail::Box::Locker, or one of the known locker types by $name: &quot;DotLock&quot;, &quot;Flock&quot;, &quot;FcntlLock&quot;, &quot;Mutt&quot;, &quot;NFS&quot;, &quot;POSIX&quot;, or &quot;NONE&quot;. If an ARRAY is specified, then a Multi locker is built which uses the specified list of locker @names.</dd> 
<dt>lock_wait =&gt; $seconds</dt> 
<dd>How many $seconds to wait before failing on opening this folder.</dd> 
<dt>locker =&gt; $locker</dt> 
<dd>An object which extends Mail::Box::Locker, and will handle folder locking replacing the default lock behavior.</dd> 
<dt>manager =&gt; $manager</dt> 
<dd>A reference to the object which manages this folder -- typically an Mail::Box::Manager instance.</dd> 
<dt>message_type =&gt; $class</dt> 
<dd>What kind of message objects are stored in this type of folder. The default is constructed from the folder class followed by &quot;::Message&quot;. For instance, the message type for Mail::Box::POP3 is Mail::Box::POP3::Message.</dd> 
<dt>multipart_type =&gt; CLASS</dt> 
<dd>The default type of objects which are to be created for multipart message bodies.</dd> 
<dt>remove_when_empty =&gt; BOOLEAN</dt> 
<dd>Determines whether to remove the folder file or directory automatically when the write would result in a folder without messages nor sub-folders.</dd> 
<dt>save_on_exit =&gt; BOOLEAN</dt> 
<dd>Sets the policy for saving the folder when it is closed. A folder can be closed manually (see <b>close()</b>) or in a number of implicit ways, including on the moment the program is terminated.</dd> 
<dt>trusted =&gt; BOOLEAN</dt> 
<dd>Flags whether to trust the data in the folder or not. Folders which reside in your &quot;folderdir&quot; will be trusted by default (even when the names if not specified staring with “&quot;=&quot;”). Folders which are outside the folderdir or read from STDIN (<b>Mail::Message::Construct::read()</b>) are not trused by default, and require some extra checking. <p>If you do not check encodings of received messages, you may print binary data to the screen, which is a security risk.</p> </dd>
</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>fixHeaders</b>()</dt> 
 
<dt>$obj-&gt;<b>folderdir</b>( [$directory] )</dt> 
<dd>Get or set the $directory which is used to store mail-folders by default. <p>» example:</p>  <pre>  print $folder-&gt;folderdir;
  $folder-&gt;folderdir(&quot;$ENV{HOME}/nsmail&quot;);
    </pre> </dd> 
<dt>$obj-&gt;<b>isTrusted</b>()</dt> 
 
<dt>$obj-&gt;<b>name</b>()</dt> 
<dd>Returns the name of the folder. What the name represents depends on the actual type of mailbox used. <p>» example:</p>  <pre>  print $folder-&gt;name;
  print &quot;$folder&quot;;       # overloaded stringification
    </pre> </dd> 
<dt>$obj-&gt;<b>removeEmpty</b>()</dt> 
 
<dt>$obj-&gt;<b>type</b>()</dt> 
<dd>Returns a name for the type of mail box. This can be &quot;mbox&quot;, &quot;mh&quot;, &quot;maildir&quot;, or &quot;pop3&quot;.</dd>
</dl> <h3>The folder</h3>
<dl> 
<dt>$obj-&gt;<b>addMessage</b>($message, %options)</dt> 
<dd>Add a message to the folder. A message is usually a Mail::Box::Message object or a sub-class thereof. The message shall not be in an other folder, when you use this method. In case it is, use <b>Mail::Box::Manager::moveMessage()</b> or <b>Mail::Box::Manager::copyMessage()</b> via the manager. <p>Messages with id's which already exist in this folder are not added.</p> <p>BE WARNED that message labels may get lost when a message is moved from one folder type to an other. An attempt is made to translate labels, but there are many differences in interpretation by applications.</p>  <pre> -Option--Default
  share   &lt;not used&gt;
    </pre> </dd>
</dl> <dl> 
<dt>share =&gt; BOOLEAN</dt> 
<dd>Try to share the physical resource of the current message with the indicated message. It is sometimes possible to share messages between different folder types. When the sharing is not possible, than this option is simply ignored. <p>Sharing the resource is quite dangerous, and only available for a limited number of folder types, at the moment only some Mail::Box::Dir folders; these file-based messages can be hardlinked (on platforms that support it). The link may get broken when one message is modified in one of the folders.... but maybe not, depending on the folder types involved.</p> </dd>
</dl> <p>» example:</p>

<pre>  $folder-&gt;addMessage($msg);
  $folder-&gt;addMessages($msg1, $msg2, ...);
</pre> <dl> 
<dt>$obj-&gt;<b>addMessages</b>(@messages)</dt> 
<dd>Adds a set of message objects to the open folder at once. For some folder types this may be faster than adding them one at a time. <p>» example:</p>  <pre>  $folder-&gt;addMessages($msg1, $msg2, ...);
    </pre> </dd> 
<dt>$class-&gt;<b>appendMessages</b>(%options)</dt> 
<dd>Append one or more messages to an unopened folder. Usually, this method is called by the <b>Mail::Box::Manager::appendMessage()</b>, in which case the correctness of the folder type is checked. <p>For some folder types it is required to open the folder before it can be used for appending. This can be fast, but this can also be very slow (depends on the implementation). All %options passed will also be used to open the folder, if needed.</p>  <pre> -Option  --Default
  folder    &lt;required&gt;
  message   undef
  messages  undef
  share     false
    </pre> </dd>
</dl> <dl> 
<dt>folder =&gt; $name</dt> 
<dd>The $name of the folder to which the messages are to be appended. The folder implementation will avoid opening the folder when possible, because this is resource consuming.</dd> 
<dt>message =&gt; $message</dt> 
 
<dt>messages =&gt; $message|\@messages</dt> 
<dd>One reference to one $message or an ARRAY of @messages, which may be of any type. The messages will be first coerced into the correct message type to fit in the folder, and then will be added to it.</dd> 
<dt>share =&gt; BOOLEAN</dt> 
<dd>Try to share physical storage of the message. Only available for a limited number of folder types, otherwise no-op.</dd>
</dl> <p>» example:</p>

<pre>  my $message = Mail::Message-&gt;new(...);
  Mail::Box::Mbox-&gt;appendMessages(
    folder    =&gt; '=xyz',
    message   =&gt; $message,
    folderdir =&gt; $ENV{FOLDERS},
   );
</pre>
<p>better:</p>

<pre>  my Mail::Box::Manager $mgr;
  $mgr-&gt;appendMessages($message, folder =&gt; '=xyz');
</pre> <dl> 
<dt>$obj-&gt;<b>close</b>(%options)</dt> 
<dd>Close the folder, which usually implies writing the changes. This will return &quot;false&quot; when writing is required but fails. Please do check this result. <p>WARNING: When moving messages from one folder to another, be sure to write the destination folder before writing and closing the source folder. Otherwise you may lose data if the system crashes or if there are software problems.</p>  <pre> -Option      --Default
  force         false
  save_deleted  false
  write         'MODIFIED'
    </pre> </dd>
</dl> <dl> 
<dt>force =&gt; BOOLEAN</dt> 
<dd>Override the new(access) setting which was specified when the folder was opened. This option only has an effect if its value is TRUE. NOTE: Writing to the folder may not be permitted by the operating system, in which case even &quot;force&quot; will not help.</dd> 
<dt>save_deleted =&gt; BOOLEAN</dt> 
<dd>Do also write messages which where flagged to be deleted to their folder. The flag for deletion is conserved (when possible), which means that a re-open of the folder may remove the messages for real. See write(save_deleted).</dd> 
<dt>write =&gt; 'ALWAYS'|'NEVER'|'MODIFIED'</dt> 
<dd>Specifies whether the folder should be written. As could be expected, &quot;ALWAYS&quot; means always (even if there are no changes), &quot;NEVER&quot; means that changes to the folder will be lost, and &quot;MODIFIED&quot; only saves the folder if there are any changes.</dd>
</dl> <p>» example:</p>

<pre>  my $f = $mgr-&gt;open('spam', access =&gt; 'rw')
      or die &quot;Cannot open spam: $!\n&quot;;
  $f-&gt;message(0)-&gt;delete
      if $f-&gt;messages;
  $f-&gt;close
      or die &quot;Couldn't write $f: $!\n&quot;;
</pre> <dl> 
<dt>$obj-&gt;<b>copyTo</b>($folder, %options)</dt> 
<dd>Copy the folder's messages to a new folder. The new folder may be of a different type.  <pre> -Option       --Default
  delete_copied  &lt;C&lt;false&gt;&gt;
  select         'ACTIVE'
  share          &lt;not used&gt;
  subfolders     &lt;folder type dependent&gt;
    </pre> </dd>
</dl> <dl> 
<dt>delete_copied =&gt; BOOLEAN</dt> 
<dd>Flag the messages from the source folder to be deleted, just after it was copied. The deletion will only take effect when the originating folder is closed.</dd> 
<dt>select =&gt; 'ACTIVE'|'DELETED'|'ALL'|LABEL|!LABEL|FILTER</dt> 
<dd>Which messages are to be copied. See the description of <b>messages()</b> about how this works.</dd> 
<dt>share =&gt; BOOLEAN</dt> 
<dd>Try to share the message between the folders. Some Mail::Box::Dir folder types do support it by creating a hardlink (on UNIX/Linux).</dd> 
<dt>subfolders =&gt; BOOLEAN|'FLATTEN'|'RECURSE'</dt> 
<dd>How to handle sub-folders. When &quot;false&quot; (0 or &quot;undef&quot;), sub-folders are simply ignored. With &quot;FLATTEN&quot;, messages from sub-folders are included in the main copy. &quot;RECURSE&quot; recursively copies the sub-folders as well. By default, when the destination folder supports sub-folders &quot;RECURSE&quot; is used, otherwise &quot;FLATTEN&quot;. A value of &quot;true&quot; will select the default.</dd>
</dl> <p>» example:</p>

<pre>  my $mgr  = Mail::Box::Manager-&gt;new;
  my $imap = $mgr-&gt;open(type =&gt; 'imap', host =&gt; ...);
  my $mh   = $mgr-&gt;open(type =&gt; 'mh', folder =&gt; '/tmp/mh',
      create =&gt; 1, access =&gt; 'w');
  $imap-&gt;copyTo($mh, delete_copied =&gt; 1);
  $mh-&gt;close; $imap-&gt;close;
</pre> <dl> 
<dt>$obj-&gt;<b>delete</b>(%options)</dt> 
<dd>Remove the specified folder file or folder directory (depending on the type of folder) from disk. Of course, THIS IS DANGEROUS: you &quot;may&quot; lose data. Returns a &quot;true&quot; value on success. <p>WARNING: When moving messages from one folder to another, be sure to write the destination folder before deleting the source folder. Otherwise you may lose data if the system crashes or if there are software problems.</p>  <pre> -Option   --Default
  recursive  true
    </pre> </dd>
</dl> <dl> 
<dt>recursive =&gt; BOOLEAN</dt> 

</dl> <p>» example: removing an open folder</p>

<pre>  my $folder = Mail::Box::Mbox-&gt;new(folder =&gt; 'InBox', access =&gt; 'rw');
  ... some other code ...
  $folder-&gt;delete;
</pre>
<p>» example: removing an closed folder</p>

<pre>  my $folder = Mail::Box::Mbox-&gt;new(folder =&gt; 'INBOX', access =&gt; 'd');
  $folder-&gt;delete;
</pre> <dl> 
<dt>$obj-&gt;<b>organization</b>()</dt> 
<dd>Returns how the folder is organized: as one &quot;FILE&quot; with many messages, a &quot;DIRECTORY&quot; with one message per file, or by a &quot;REMOTE&quot; server.</dd> 
<dt>$obj-&gt;<b>size</b>()</dt> 
<dd>Returns the size of the folder in bytes, not counting in the deleted messages. The error in the presented result may be as large as 10%, because the in-memory representation of messages is not always the same as the size when they are written.</dd> 
<dt>$obj-&gt;<b>update</b>(%options)</dt> 
<dd>Read new messages from the folder, which where received after opening it. This is quite dangerous and shouldn't be possible: folders which are open are locked. However, some applications do not use locks or the wrong kind of locks. This method reads the changes (not always failsafe) and incorporates them in the open folder administration. <p>The %options are extra values which are passed to the <b>updateMessages()</b> method which is doing the actual work here.</p> </dd> 
<dt>$obj-&gt;<b>url</b>()</dt> 
<dd>Represent the folder as a URL (Universal Resource Locator) string. You may pass such a URL as folder name to <b>Mail::Box::Manager::open()</b>. <p>» example:</p>  <pre>  print $folder-&gt;url;
  # may result in
  #   mbox:/var/mail/markov   or
  #   pop3://user:password@pop.aol.com:101
    </pre> </dd>
</dl> <h3>Folder flags</h3>
<dl> 
<dt>$obj-&gt;<b>access</b>()</dt> 
<dd>Returns the access mode of the folder, as set by new(access)</dd> 
<dt>$obj-&gt;<b>isModified</b>()</dt> 
<dd>Checks if the folder, as stored in memory, is modified. A &quot;true&quot; value is returned when any of the messages is to be deleted, has changed, or messages were added after the folder was read from file. <p>WARNING: this flag is not related to an external change to the folder structure on disk. Have a look at <b>update()</b> for that.</p> </dd> 
<dt>$obj-&gt;<b>modified</b>( [BOOLEAN] )</dt> 
<dd>Sets whether the folder is modified or not.</dd> 
<dt>$obj-&gt;<b>writable</b>()</dt> 
<dd>Checks whether the current folder is writable. <p>» example:</p>  <pre>  $folder-&gt;addMessage($msg) if $folder-&gt;writable;
    </pre> </dd>
</dl> <h3>The messages</h3>
<dl> 
<dt>$obj-&gt;<b>current</b>( [$number|$message|$message_id] )</dt> 
<dd>Some mail-readers keep the <i>current</i> message, which represents the last used message. This method returns [after setting] the current message. You may specify a $number, to specify that that message number is to be selected as current, or a $message/$message_id (as long as you are sure that the header is already loaded, otherwise they are not recognized). <p>» example:</p>  <pre>  $folder-&gt;current(0);
  $folder-&gt;current($message);
    </pre> </dd> 
<dt>$obj-&gt;<b>find</b>($message_id)</dt> 
<dd>Like <b>messageId()</b>, this method searches for a message with the $message_id, returning the corresponding message object. However, &quot;find&quot; will cause unparsed message in the folder to be parsed until the message-id is found. The folder will be scanned back to front.</dd> 
<dt>$obj-&gt;<b>findFirstLabeled</b>( $label, [BOOLEAN, [\@msgs]] )</dt> 
<dd>Find the first message which has this $label with the correct setting. The &quot;BOOLEAN&quot; indicates whether any &quot;true&quot; value or any &quot;false&quot; value is to be found in the ARRAY of @msgs. By default, a &quot;true&quot; value is searched for. When a message does not have the requested label, it is taken as &quot;false&quot;. <p>» example: looking for a labeled message</p>  <pre>  my $current = $folder-&gt;findFirstLabeled('current');
  my $first   = $folder-&gt;findFirstLabeled(seen =&gt; 0);
  my $last    = $folder-&gt;findFirstLabeled(seen =&gt; 0,
    [ reverse $self-&gt;messages('ACTIVE') ] )
    </pre> </dd> 
<dt>$obj-&gt;<b>message</b>( $index, [$message] )</dt> 
<dd>Get or set a message with on a certain index. Messages which are flagged for deletion are counted. Negative indexes start at the end of the folder. <p>» example:</p>  <pre>  my $msg = $folder-&gt;message(3);
  $folder-&gt;message(3)-&gt;delete;   # status changes to `deleted'
  $folder-&gt;message(3, $msg);
  print $folder-&gt;message(-1);    # last message.
    </pre> </dd> 
<dt>$obj-&gt;<b>messageId</b>( $message_id, [$message] )</dt> 
<dd>With one argument, returns the message in the folder with the specified $message_id. If a reference to a message object is passed as the optional second argument, the message is first stored in the folder, replacing any existing message whose message ID is $message_id. (The message ID of $message need not match $message_id.) <p>!!WARNING!!: when the message headers are delay-parsed, the message might be in the folder but not yet parsed into memory. In this case, use <b>find()</b> instead of messageId() if you really need a thorough search. This is especially the case for directory organized folders without special indexi, like Mail::Box::MH.</p> <p>The $message_id may still be in angles, which will be stripped. In that case blanks (which origin from header line folding) are removed too. Other info around the angles will be removed too.</p> <p>» example:</p>  <pre>  my $msg = $folder-&gt;messageId('&lt;complex-message.id&gt;');
  $folder-&gt;messageId(&quot;&lt;complex-message\n.id&gt;&quot;, $msg);
  my $msg = $folder-&gt;messageId('complex-message.id');
  my $msg = $folder-&gt;messageId('garbage &lt;complex-message.id&gt; trash');
    </pre> </dd> 
<dt>$obj-&gt;<b>messageIds</b>()</dt> 
<dd>Returns a list of <i>all</i> message-ids in the folder, including those of messages which are to be deleted. <p>For some folder-types (like MH), this method may cause all message-files to be read. See their respective manual pages.</p> <p>» example:</p>  <pre>  foreach my $id ($folder-&gt;messageIds) {
     $folder-&gt;messageId($id)-&gt;print;
  }
    </pre> </dd> 
<dt>$obj-&gt;<b>messages</b>( &lt;'ALL'|$range|'ACTIVE'|'DELETED'|$label| !$label|$filter&gt; )</dt> 
<dd>Returns multiple messages from the folder. The default is &quot;ALL&quot; which will return (as expected maybe) all the messages in the folder. The &quot;ACTIVE&quot; flag will return the messages not flagged for deletion. This is the opposite of &quot;DELETED&quot;, which returns all messages from the folder which will be deleted when the folder is closed. <p>You may also specify a $range: two numbers specifying begin and end index in the array of messages. Negative indexes count from the end of the folder. When an index is out-of-range, the returned list will be shorter without complaints.</p> <p>Everything else than the predefined names is seen as labels. The messages which have that label set will be returned. When the sequence starts with an exclamation mark (!), the search result is reversed.</p> <p>For more complex searches, you can specify a $filter, which is simply a code reference. The message is passed as only argument.</p> <p>» example:</p>  <pre>  foreach my $message ($folder-&gt;messages) {...}
  foreach my $message (@$folder) {...}
  # twice the same
  my @messages   = $folder-&gt;messages;
  my @messages   = $folder-&gt;messages('ALL');
  # Selection based on a range (begin, end)
  my $subset     = $folder-&gt;messages(10,-8);
  # twice the same:
  my @not_deleted= grep {not $_-&gt;isDeleted}
                      $folder-&gt;messages;
  my @not_deleted= $folder-&gt;messages('ACTIVE');
  # scalar context the number of messages
  my $nr_of_msgs = $folder-&gt;messages;
  # third message, via overloading
  $folder-&gt;[2];
  # Selection based on labels
  $mgr-&gt;moveMessages($spam, $inbox-&gt;message('spam'));
  $mgr-&gt;moveMessages($archive, $inbox-&gt;message('seen'));
    </pre> </dd> 
<dt>$obj-&gt;<b>nrMessages</b>(%options)</dt> 
<dd>Simply calls <b>messages()</b> in scalar context to return a count instead of the messages itself. Some people seem to understand this better. Note that <b>nrMessages()</b> will default to returning a count of &quot;ALL&quot; messages in the folder, including both &quot;ACTIVE&quot; and &quot;DELETED&quot;. <p>The %options are passed to (and explained in) <b>messages()</b>.</p> </dd> 
<dt>$obj-&gt;<b>scanForMessages</b>($message, $message_ids, $timespan, $window)</dt> 
<dd>You start with a $message, and are looking for a set of messages which are related to it. For instance, messages which appear in the 'In-Reply-To' and 'Reference' header fields of that message. These messages are known by their $message_ids and you want to find them in the folder. <p>When all message-ids are known, then looking-up messages is simple: they are found in a plain hash using <b>messageId()</b>. But Mail::Box is lazy where it can, so many messages may not have been read from file yet, and that's the preferred situation, because that saves time and memory.</p> <p>It is not smart to search for the messages from front to back in the folder: the chances are much higher that related message reside closely to each other. Therefore, this method starts scanning the folder from the specified $message, back to the front of the folder.</p> <p>The $timespan can be used to terminate the search based on the time enclosed in the message. When the constant string &quot;EVER&quot; is used as $timespan, then the search is not limited by that. When an integer is specified, it will be used as absolute time in time-ticks as provided by your platform dependent &quot;time&quot; function. In other cases, it is passed to <b>timespan2seconds()</b> to determine the threshold as time relative to the message's time.</p> <p>The $window is used to limit the search in number of messages to be scanned as integer or constant string &quot;ALL&quot;.</p> <p>Returned are the message-ids which were not found during the scan. Be warned that a message-id could already be known and therefore not found: check that first.</p> <p>» example: scanning through a folder for a message</p>  <pre>  my $refs   = $msg-&gt;get('References') or return;
  my @msgids = $ref =~ m/\&lt;([^&gt;]+\&gt;/g;
  my @failed = $folder-&gt;scanForMessages($msg, \@msgids, '3 days', 50);
    </pre> </dd>
</dl> <h3>Sub-folders</h3>
<dl> 
<dt>$any-&gt;<b>listSubFolders</b>(%options)</dt> 
<dd>List the names of all sub-folders to this folder, not recursively decending. Use these names as argument to <b>openSubFolder()</b>, to get access to that folder. <p>For MBOX folders, sub-folders are simulated.</p>  <pre> -Option    --Default
  check       false
  folder      &lt;from calling object&gt;
  folderdir   &lt;from folder&gt;
  skip_empty  false
    </pre> </dd>
</dl> <dl> 
<dt>check =&gt; BOOLEAN</dt> 
<dd>Should all returned foldernames be checked to be sure that they are of the right type? Each sub-folder may need to be opened to check this, with a folder type dependent penalty (in some cases very expensive).</dd> 
<dt>folder =&gt; $name</dt> 
<dd>The folder whose sub-folders should be listed.</dd> 
<dt>folderdir =&gt; $dir</dt> 
 
<dt>skip_empty =&gt; BOOL</dt> 
<dd>Shall empty folders (folders which currently do not contain any messages) be included? Empty folders are not useful to open, but may be useful to save to.</dd>
</dl> <p>» example:</p>

<pre>  my $folder = $mgr-&gt;open('=in/new');
  my @subs = $folder-&gt;listSubFolders;
  my @subs = Mail::Box::Mbox-&gt;listSubFolders(folder =&gt; '=in/new');
  my @subs = Mail::Box::Mbox-&gt;listSubFolders; # toplevel folders.
</pre> <dl> 
<dt>$any-&gt;<b>nameOfSubFolder</b>( $subname, [$parentname] )</dt> 
<dd>Returns the constructed name of the folder with NAME, which is a sub-folder of this current one. You have either to call this method as instance method, or specify a $parentname. <p>» example: how to get the name of a subfolder</p>  <pre>  my $sub = Mail::Box::Mbox-&gt;nameOfSubfolder('xyz', 'abc');
  print $sub;                        # abc/xyz
  my $f = Mail::Box::Mbox-&gt;new(folder =&gt; 'abc');
  print $f-&gt;nameOfSubfolder('xyz');  # abc/xyz
  my $sub = Mail::Box::Mbox-&gt;nameOfSubfolder('xyz', undef);
  print $sub;                        # xyz
    </pre> </dd> 
<dt>$obj-&gt;<b>openRelatedFolder</b>(%options)</dt> 
<dd>Open a folder (usually a sub-folder) with the same options as this one. If there is a folder manager in use, it will be informed about this new folder. %options overrule the options which where used for the folder this method is called upon.</dd> 
<dt>$obj-&gt;<b>openSubFolder</b>($subname, %options)</dt> 
<dd>Open (or create, if it does not exist yet) a new subfolder in an existing folder. <p>» example:</p>  <pre>  my $folder = Mail::Box::Mbox-&gt;new(folder =&gt; '=Inbox');
  my $sub    = $folder-&gt;openSubFolder('read');
    </pre> </dd> 
<dt>$any-&gt;<b>topFolderWithMessages</b>()</dt> 
<dd>Some folder types can have messages in the top-level folder, some other can't.</dd>
</dl> <h3>Internals</h3>
<dl> 
<dt>$obj-&gt;<b>coerce</b>($message, %options)</dt> 
<dd>Coerce the $message to be of the correct type to be placed in the folder. You can specify Mail::Internet and MIME::Entity objects here: they will be translated into Mail::Message messages first.</dd> 
<dt>$any-&gt;<b>create</b>($foldername, %options)</dt> 
<dd>Create a folder. If the folder already exists, it will be left unchanged. The folder is created, but not opened! If you want to open a file which may need to be created, then use <b>Mail::Box::Manager::open()</b> with the create flag, or Mail::Box::new(create).  <pre> -Option   --Default
  folderdir  undef
    </pre> </dd>
</dl> <dl> 
<dt>folderdir =&gt; $directory</dt> 
<dd>When the foldername is preceded by a “&quot;=&quot;”, the $directory will be searched for the named folder.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>determineBodyType</b>($message, $head)</dt> 
<dd>Determine which kind of body will be created for this message when reading the folder initially.</dd> 
<dt>$class-&gt;<b>foundIn</b>( [$foldername], %options )</dt> 
<dd>Determine if the specified folder is of the type handled by the folder class. This method is extended by each folder sub-type. <p>The $foldername specifies the name of the folder, as is specified by the application. You need to specified the &quot;folder&quot; option when you skip this first argument.</p> <p>%options is a list of extra information for the request. Read the documentation for each type of folder for type specific options, but each folder class will at least support the &quot;folderdir&quot; option:</p>  <pre> -Option   --Default
  folderdir  undef
    </pre> </dd>
</dl> <dl> 
<dt>folderdir =&gt; $directory</dt> 
<dd>The location where the folders of this class are stored by default. If the user specifies a name starting with a “&quot;=&quot;”, that indicates that the folder is to be found in this default $directory.</dd>
</dl> <p>» example:</p>

<pre>  Mail::Box::Mbox-&gt;foundIn('=markov', folderdir =&gt; &quot;$ENV{HOME}/Mail&quot;);
  Mail::Box::MH-&gt;foundIn(folder =&gt; '=markov');
</pre> <dl> 
<dt>$obj-&gt;<b>lineSeparator</b>( [&lt;STRING|'CR'|'LF'|'CRLF'&gt;] )</dt> 
<dd>Returns the character or characters used to separate lines in the folder file, optionally after setting it to &quot;STRING&quot;, or one of the constants. The first line of the folder sets the default. <p>UNIX uses a &quot;LF&quot; character, Mac a &quot;CR&quot;, and Windows both a &quot;CR&quot; and a &quot;LF&quot;. Each separator will be represented by a &quot;\n&quot; within your program. However, when processing platform foreign folders, complications appear. Think about the &quot;Size&quot; field in the header.</p> <p>When the separator is changed, the whole folder me be rewritten. Although, that may not be required.</p> </dd> 
<dt>$obj-&gt;<b>locker</b>()</dt> 
<dd>Returns the locking object.</dd> 
<dt>$obj-&gt;<b>read</b>(%options)</dt> 
<dd>Read messages from the folder into memory. The %options are folder specific. Do not call read() yourself: it will be called for you when you open the folder via the manager or instantiate a folder object directly. <p>NOTE: if you are copying messages from one folder to another, use <b>addMessages()</b> instead of read().</p> <p>» example:</p>  <pre>  my $mgr = Mail::Box::Manager-&gt;new;
  my $folder = $mgr-&gt;open('InBox');             # implies read
  my $folder = Mail::Box::Mbox-&gt;new(folder =&gt; 'Inbox'); # same
    </pre> </dd> 
<dt>$obj-&gt;<b>readMessages</b>(%options)</dt> 
<dd>Called by <b>read()</b> to actually read the messages from one specific folder type. The <b>read()</b> organizes the general activities. <p>The %options are &quot;trusted&quot;, &quot;head_type&quot;, &quot;field_type&quot;, &quot;message_type&quot;, &quot;body_delayed_type&quot;, and &quot;head_delayed_type&quot; as defined by the folder at hand. The defaults are the constructor defaults (see <b>new()</b>).</p> </dd> 
<dt>$obj-&gt;<b>storeMessage</b>($message)</dt> 
<dd>Store the message in the folder without the checks as performed by <b>addMessage()</b>.</dd> 
<dt>$obj-&gt;<b>toBeThreaded</b>($messages)</dt> 
<dd>The specified message is ready to be removed from a thread. This will be passed on to the mail-manager, which keeps an overview on which thread-detection objects are floating around.</dd> 
<dt>$obj-&gt;<b>toBeUnthreaded</b>($messages)</dt> 
<dd>The specified message is ready to be included in a thread. This will be passed on to the mail-manager, which keeps an overview on which thread-detection objects are floating around.</dd> 
<dt>$obj-&gt;<b>updateMessages</b>(%options)</dt> 
<dd>Called by <b>update()</b> to read messages which arrived in the folder after it was opened. Sometimes, external applications dump messages in a folder without locking (or using a different lock than your application does). <p>Although this is quite a dangerous, it only fails when a folder is updated (reordered or message removed) at exactly the same time as new messages arrive. These collisions are sparse.</p> <p>The options are the same as for <b>readMessages()</b>.</p> </dd> 
<dt>$obj-&gt;<b>write</b>(%options)</dt> 
<dd>Write the data to disk. The folder (a &quot;true&quot; value) is returned if successful. Deleted messages are transformed into destroyed messages: their memory is freed. <p>WARNING: When moving messages from one folder to another, be sure to write (or <b>close()</b>) the destination folder before writing (or closing) the source folder: otherwise you may lose data if the system crashes or if there are software problems.</p> <p>To write a folder to a different file, you must first create a new folder, then move all the messages, and then write or <b>close()</b> that new folder.</p>  <pre> -Option      --Default
  force         false
  save_deleted  false
    </pre> </dd>
</dl> <dl> 
<dt>force =&gt; BOOLEAN</dt> 
<dd>Override write-protection with new(access) while opening the folder (whenever possible, it may still be blocked by the operating system).</dd> 
<dt>save_deleted =&gt; BOOLEAN</dt> 
<dd>Do also write messages which where flagged to be deleted to their folder. The flag for deletion is conserved (when possible), which means that a re-open of the folder may remove the messages for real. See close(save_deleted).</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>writeMessages</b>(%options)</dt> 
<dd>Called by <b>write()</b> to actually write the messages from one specific folder type. The &quot;write&quot; organizes the general activities. All options to <b>write()</b> are passed to &quot;writeMessages&quot; as well. Besides, a few extra are added by &quot;write&quot; itself.  <pre> -Option  --Default
  messages  &lt;required&gt;
    </pre> </dd>
</dl> <dl> 
<dt>messages =&gt; ARRAY</dt> 
<dd>The messages to be written, which is a sub-set of all messages in the current folder.</dd>
</dl>  <h3>Other methods</h3>
<dl> 
<dt>$any-&gt;<b>timespan2seconds</b>($time)</dt> 
<dd>Parameter $time is a string, which starts with a float, and then one of the words 'hour', 'hours', 'day', 'days', 'week', or 'weeks'. For instance: '1 hour' or '4 weeks'.</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>This method is called by Perl when an folder-object is no longer accessible by the rest of the program. Improves base, see &quot;Cleanup&quot; in Mail::Reporter</dd>
</dl> <h2>DETAILS</h2> <h3>Different kinds of folders</h3>
<p>In general, there are three classes of folders: those who group messages per file, those who group messages in a directory, and those do not provide direct access to the message data. These folder types are each based on a different base class.</p>
<ul> <li>File based folders Mail::Box::File <p>File based folders maintain a folder (a set of messages) in one single file. The advantage is that your folder has only one single file to access, which speeds-up things when all messages must be accessed at once.</p> <p>One of the main disadvantages over directory based folders is that you have to construct some means to keep all message apart. For instance MBOX adds a message separator line between the messages in the file, and this line can cause confusion with the message's contents.</p> <p>Where access to all messages at once is faster in file based folders, access to a single message is (much) slower, because the whole folder must be read. However, in directory based folders you have to figure-out which message you need, which may be a hassle as well.</p> <p>Examples of file based folders are MBOX, DBX, and NetScape.</p> </li> <li>Directory based folders Mail::Box::Dir <p>In stead of collecting multiple messages in one file, you can also put each message in a separate file and collect those files in a directory to represent a folder.</p> <p>The main disadvantages of these folders are the enormous amount of tiny files you usually get in your file-system. It is extremely slow to search through your whole folder, because many files have to be opened to do so.</p> <p>The best feature of this organization is that each message is kept exactly as it was received, and can be processed with external scripts as well: you do not need any mail user agent (MUA).</p> <p>Examples of directory organized folders are MH, Maildir, EMH and XMH.</p> </li> <li>Network (external) folders Mail::Box::Net <p>Where both types described before provide direct access to the message data, maintain these folder types the message data for you: you have to request for messages or parts of them. These folders do not have a filename, file-system privileges and system locking to worry about, but typically require a hostname, folder and message IDs, and authorization.</p> <p>Examples of these folder types are the popular POP and IMAP, and database oriented message storage.</p> </li>
</ul> <h3>Available folder types</h3>
<ul> <li>Mail::Box::Dbx (read only) <p>Dbx files are created by Outlook Express. Using the external (optional) Mail::Transport::Dbx module, you can read these folders, even when you are running MailBox on a UNIX/Linux platform.</p> <p>Writing and deleting messages is not supported by the library, and therefore not by MailBox. Read access is enough to do folder conversions, for instance.</p> </li> <li>Mail::Box::IMAP4 (partially) <p>The IMAP protocol is very complex. Some parts are implemented to create (sub-optimal but usable) IMAP clients. Besides, there are also some parts for IMAP servers present. The most important lacking feature is support for encrypted connections.</p> </li> <li>Mail::Box::Maildir <p>Maildir folders have a directory for each folder. A folder directory contains &quot;tmp&quot;, &quot;new&quot;, and &quot;cur&quot; sub-directories, each containing messages with a different purpose. Files with new messages are created in &quot;tmp&quot;, then moved to &quot;new&quot; (ready to be accepted). Later, they are moved to the &quot;cur&quot; directory (accepted). Each message is one file with a name starting with timestamp. The name also contains flags about the status of the message.</p> <p>Maildir folders can not be used on Windows by reason of file-name limitations on that platform.</p> </li> <li>Mail::Box::Mbox <p>A folder type in which all related messages are stored in one file. This is a very common folder type for UNIX.</p> </li> <li>Mail::Box::MH <p>This folder creates a directory for each folder, and a message is one file inside that directory. The message files are numbered sequentially on order of arrival. A special &quot;.mh_sequences&quot; file maintains flags about the messages.</p> </li> <li>Mail::Box::POP3 (read/delete only) <p>POP3 is a protocol which can be used to retrieve messages from a remote system. After the connection to a POP server is made, the messages can be looked at and removed as if they are on the local system.</p> </li> <li>Mail::Box::Netzwert <p>The Netzwert folder type is optimized for mailbox handling on a cluster of systems with a shared NFS storage. The code is not released under GPL (yet)</p> </li>
</ul>
<p>Other folder types are on the (long) wishlist to get implemented. Please, help implementing more of them.</p> <h3>Folder class implementation</h3>
<p>The class structure of folders is very close to that of messages. For instance, a Mail::Box::File::Message relates to a Mail::Box::File folder. The folder types are:</p>

<pre>                    Mail::Box::Netzwert
 Mail::Box::Mbox    | Mail::Box::Maildir  Mail::Box::POP3
 |  Mail::Box::Dbx  | | Mail::Box::MH     |  Mail::Box::IMAP4
 |  |               | | |                 |  |
 |  |               | | |                 |  |
 Mail::Box::File   Mail::Box::Dir       Mail::Box::Net
       |                  |                   |
       `--------------.   |   .---------------'
                      |   |   |
                      Mail::Box
                          |
                          |
             Mail::Reporter (general base class)
</pre>
<p>By far most folder features are implemented in Mail::Box, so available to all folder types. Sometimes, features which appear in only some of the folder types are simulated for folders that miss them, like sub-folder support for MBOX.</p> <h2>DIAGNOSTICS</h2>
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
<dt>Error: no folder name specified.</dt> 
<dd>You did not specify the name of a folder to be opened. Use the new(folder) option or set the &quot;MAIL&quot; environment variable. Cast by new()</dd> 
<dt>Error: unknown value to folder-&gt;close(write =&gt; $when).</dt> 
<dd>Cast by close()</dd> 
<dt>Error: you cannot add a message which is already part of a folder to a new one. Please use moveTo or copyTo.</dt> 
<dd>Cast by addMessage()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box version 4.02, built on April 10, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 316:</dt> 
<dd>Unterminated C&lt; ... &gt; sequence</dd>
</dl>

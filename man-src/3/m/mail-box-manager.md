---
title: "Mail::Box::Manager(3)"
name: "mail-box-manager"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-manager/"
description: "Mail::Box::Manager – manage a set of folders"
---

<p>Mail::Box::Manager – manage a set of folders</p> <h2>INHERITANCE</h2>
<pre> Mail::Box::Manager
   is a Mail::Reporter
 Mail::Box::Manager is extended by
   Mail::Box::Manage::User
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::Box::Manager;
  my $mgr     = new Mail::Box::Manager;
  # Create folder objects.
  my $folder   = $mgr-&gt;open(folder =&gt; $ENV{MAIL});
  my $message1 = $folder-&gt;message(0);
  $mgr-&gt;copyMessage('Draft', $message);
  my @messages = $folder-&gt;message(0,3);
  $mgr-&gt;moveMessage('Outbox', @messages, create =&gt; 1 );
  $mgr-&gt;close($folder);
  # Create thread-detectors (see Mail::Box::Thread::Manager)
  my $t       = $mgr-&gt;discoverThreads($inbox, $outbox);
  my $threads = $mgr-&gt;discoverThreads(folder =&gt; $folder);
  foreach my $thread ($threads-&gt;all)
  {   $thread-&gt;print;
  }
  $mgr-&gt;registerType(mbox =&gt; 'Mail::Box::MyType');</code></pre><h2>DESCRIPTION</h2>
<p>The manager keeps track on a set of open folders and a set of message-thread supporting objects. You are not obliged to use this object (you can directly create a Mail::Box::Mbox if you prefer), but you will create more portable and safer code if you do use it.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Reporter.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Reporter.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Reporter.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Reporter  <pre> -Option             --Default
  autodetect           undef
  default_folder_type  'mbox'
  folder_types         &lt;all standard types&gt;
  folderdir            [ '.' ]
  folderdirs           &lt;synonym for C&lt;folderdir&gt;&gt;
    </pre> </dd>
</dl> <dl> 
<dt>autodetect =&gt; $type|\@types</dt> 
<dd>Select only a subset of the folder @types which are implemented by MailBox to be detected automatically. This may improve the auto-detection of folder types. Normally, all folder types will be tried when a folder's name is incorrect, but this option limits the types which are checked and therefore may respond faster.</dd> 
<dt>default_folder_type =&gt; $type|CLASS</dt> 
<dd>Specifies the default folder $type for newly created folders. If this option is not specified, the most recently registered type is used (see <b>registerType()</b> and the new(folder_types) option.</dd> 
<dt>folder_types =&gt; $typedef|\@typedefs</dt> 
<dd>Add one or more new folder @typedefs to the list of known types. The order is important: when you open a file without specifying its type, the manager will start trying the last added list of types, in order. <p>Each $typedef is specified as an array which contains name, class, and defaults for options which overrule the usual defaults. You may specify folder-specific defaults as OPTIONS. They override the settings of the manager.</p> </dd> 
<dt>folderdir =&gt; DIRECTORY</dt> 
<dd>The default directory, or directories, where folders are located. The &quot;Mail::Box::Manager&quot; can autodetect the existing folder-types. There may be different kinds of folders opened at the same time, and messages can be moved between those types, although that may result in a loss of information depending on the folder types.</dd> 
<dt>folderdirs =&gt; [DIRECTORIES]</dt> 

</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>defaultFolderType</b>()</dt> 
<dd>Returns the default folder type, some class name.</dd> 
<dt>$obj-&gt;<b>folderTypeDefs</b>()</dt> 
 
<dt>$obj-&gt;<b>folderTypes</b>()</dt> 
<dd>Returns the list of currently defined folder types. <p>» example:</p>  <pre>  print join(&quot;\n&quot;, $manager-&gt;folderTypes), &quot;\n&quot;;
    </pre> </dd> 
<dt>$obj-&gt;<b>folderdir</b>()</dt> 
<dd>In list context, this returns all folderdirs specified. In SCALAR context only the first.</dd> 
<dt>$obj-&gt;<b>registerType</b>($type, $class, %options)</dt> 
<dd>With &quot;registerType&quot; you can register one $type of folders. The $class is compiled automatically, so you do not need to &quot;use&quot; them in your own modules. The $type is just an arbitrary name. <p>The added types are prepended to the list of known types, so they are checked first when a folder is opened in autodetect mode.</p> <p>» example:</p>  <pre>  $manager-&gt;registerType(mbox =&gt; 'Mail::Box::Mbox',
      save_on_exit =&gt; 0, folderdir =&gt; '/tmp');
    </pre> </dd> 
<dt>$obj-&gt;<b>threads</b>( [@params] )</dt> 
<dd>return the descovered threads (cached value). When any @params are passed, then <b>discoverThreads()</b> will be called for backwards compatibility.</dd>
</dl> <h3>Manage open folders</h3>
<dl> 
<dt>$obj-&gt;<b>close</b>($folder, %options)</dt> 
<dd>Remove the specified $folder from the index of open folders. Indirectly it will update the files on disk if needed (depends on the Mail::Box::new(save_on_exit) flag for each folder). %options are passed to <b>Mail::Box::close()</b> of the folder. <p>The folder's messages will also be withdrawn from the known message threads. You may also close the folder directly. The manager will be informed about this event and take appropriate actions.</p>  <pre> -Option       --Default
  close_by_self  &lt;C&lt;false&gt;&gt;
    </pre> </dd>
</dl> <dl> 
<dt>close_by_self =&gt; BOOLEAN</dt> 
<dd>Used internally to avoid confusion about how the close was started. Do not change this.</dd>
</dl> <p>» example:</p>

<pre>  my $inbox = $mgr-&gt;open('inbox');
  $mgr-&gt;close($inbox);
  $inbox-&gt;close;        # alternative
</pre> <dl> 
<dt>$obj-&gt;<b>closeAllFolders</b>(%options)</dt> 
<dd>&quot;closeAllFolders&quot; calls <b>close()</b> for each folder managed by this object. It is called just before the program stops (before global cleanup).</dd> 
<dt>$obj-&gt;<b>isOpenFolder</b>($folder)</dt> 
<dd>Returns &quot;true&quot; if the $folder is currently open. <p>» example:</p>  <pre>  print &quot;Yes\n&quot; if $mgr-&gt;isOpenFolder('Inbox');
    </pre> </dd> 
<dt>$obj-&gt;<b>open</b>( [$foldername], %options )</dt> 
<dd>Open a folder which name is specified as first parameter or with the option flag &quot;folder&quot;. The folder type is autodetected unless the &quot;type&quot; is specified. <p>&quot;open&quot; carries options for the manager which are described here, but may also have additional options for the folder type. For a description of the folder options, see the options to the constructor <b>Mail::Box::new()</b> for each type of mail box.</p>  <pre> -Option      --Default
  authenticate  'AUTO'
  create        false
  folder        $ENV{MAIL}
  folderdir     '.'
  type          &lt;first, usually 'mbox'&gt;
    </pre> </dd>
</dl> <dl> 
<dt>authenticate =&gt; $type|\@types|'AUTO'</dt> 
<dd>The $type of authentication to be used, or an ARRAY of @types which the client prefers. The server may provide preferences as well, and that order will be kept. This option is only supported by a small subset of folder types, especially by POP and IMAP.</dd> 
<dt>create =&gt; BOOLEAN</dt> 
<dd>Create the folder if it does not exist. By default, this is not done. The &quot;type&quot; option specifies which type of folder is created.</dd> 
<dt>folder =&gt; $name|$url</dt> 
<dd>Which folder to open, specified by $name or special $url. The URL format is composed as  <pre>  type://username:password@hostname:port/foldername
    </pre> <p>Like real URLs, all fields are optional and have smart defaults, as long as the string starts with a known folder type. Far from all folder types support all these options, but at least they are always split-out. Be warned that special characters in the password should be properly url-encoded.</p> <p>When you specify anything which does not match the URL format, it is passed directly to the &quot;new&quot; method of the folder which is opened.</p> </dd> 
<dt>folderdir =&gt; DIRECTORY</dt> 
<dd>The directory where the folders are usually stored.</dd> 
<dt>type =&gt; $foldertypename|$foldertype</dt> 
<dd>Specify the type of the folder. If you do not specify this option while opening a folder for reading, the manager checks all registered folder types in order for the ability to open the folder. If you open a new folder for writing, then the default will be the most recently registered type. (If you add more than one type at once, the first of the list is used.) <p>Currently, the types are &quot;mbox&quot;, &quot;mh&quot;, &quot;maildir&quot;, &quot;pop3&quot;, &quot;pop3s&quot;, &quot;imap4&quot;, and &quot;imap4s&quot;. You may also use names &quot;pop&quot;, &quot;pops&quot;, &quot;imap&quot;, and &quot;imaps&quot;.</p> </dd>
</dl> <p>» example: opening folders via the manager</p>

<pre>  my $jack  = $manager-&gt;open(folder =&gt; '=jack', type =&gt; 'mbox');
  my $rcvd  = $manager-&gt;open('myMail',
     type =&gt; 'Mail::Box::Mbox', access =&gt; 'rw');
  my $inbox = $manager-&gt;open('Inbox')
     or die &quot;Cannot open Inbox.\n&quot;;
  my $pop   = 'pop3://myself:secret@pop3.server.com:120/x';
  my $send  = $manager-&gt;open($url);
  my $send  = $manager-&gt;open(folder =&gt; '/x',
    type =&gt; 'pop3', username =&gt; 'myself', password =&gt; 'secret'
    server_name =&gt; 'pop3.server.com', server_port =&gt; '120');
</pre> <dl> 
<dt>$obj-&gt;<b>openFolders</b>()</dt> 
<dd>Returns a list of all open folders.</dd>
</dl> <h3>Manage existing folders</h3>
<dl> 
<dt>$obj-&gt;<b>delete</b>($foldername, %options)</dt> 
<dd>Remove the named folder. The %options are the same as those for <b>open()</b>. <p>The deletion of a folder can take some time. Dependent on the type of folder, the folder must be read first. For some folder-types this will be fast.</p>  <pre> -Option   --Default
  recursive  &lt;folder's default&gt;
    </pre> </dd>
</dl> <dl> 
<dt>recursive =&gt; BOOLEAN</dt> 
<dd>Some folder can only be recursively deleted, other have more flexibility.</dd>
</dl>  <h3>Move messages to folders</h3>
<dl> 
<dt>$obj-&gt;<b>appendMessage</b>( [$folder|$foldername], $messages, %options )</dt> 
<dd>Append one or more messages to a folder (therefore, an appendMessages() is defined as well). You may specify a $foldername or an opened folder as the first argument. When the name is that of an open folder, it is treated as if the folder-object was specified, and not directly access the folder-files. You may also specify the foldername as part of the options list. <p>If a message is added to an already opened folder, it is only added to the structure internally in the program. The data will not be written to disk until a write of that folder takes place. When the name of an unopened folder is given, the folder is opened, the messages stored on disk, and then the folder is closed.</p> <p>A message must be an instance of a Mail::Message. The actual message type does not have to match the folder type--the folder will try to resolve the differences with minimal loss of information. The coerced messages (how the were actually written) are returned as list.</p> <p>The %options is a list of key/values, which are added to (overriding) the default options for the detected folder type.</p> <p>» example:</p>  <pre>  $mgr-&gt;appendMessage('=send', $message, folderdir =&gt; '/');
  $mgr-&gt;appendMessage($received, $inbox-&gt;messages);
  my @appended = $mgr-&gt;appendMessages($inbox-&gt;messages, folder =&gt; 'Drafts');
  $_-&gt;label(seen =&gt; 1) for @appended;
    </pre> </dd> 
<dt>$obj-&gt;<b>copyMessage</b>( [$folder|$foldername], @messages, %options )</dt> 
<dd>Copy @messages from one folder into another folder. If the destination folder is already opened, <b>Mail::Box::copyTo()</b> is used. Otherwise, <b>Mail::Box::appendMessages()</b> is called. <p>You need to specify a folder's name or folder object as the first argument, or in the options list. The options are the same as those which can be specified when opening a folder.</p>  <pre> -Option--Default
  share   false
    </pre> </dd>
</dl> <dl> 
<dt>share =&gt; BOOLEAN</dt> 
<dd>Try to share the physical storage of the messages. The folder types may be different, but it all depends on the actual folder where the message is copied to. Silently ignored when not possible to share.</dd>
</dl> <p>» example:</p>

<pre>  my $drafts = $mgr-&gt;open(folder =&gt; 'Drafts');
  my $outbox = $mgr-&gt;open(folder =&gt; 'Outbox');
  $mgr-&gt;copyMessage($outbox, $drafts-&gt;message(0));
  my @messages = $drafts-&gt;message(1,2);
  $mgr-&gt;copyMessage('=Trash', @messages,
     folderdir =&gt; '/tmp', create =&gt; 1);
  $mgr-&gt;copyMessage($drafts-&gt;message(1), create =&gt; 1,
     folder =&gt; '=Drafts' folderdir =&gt; '/tmp');
</pre> <dl> 
<dt>$obj-&gt;<b>moveMessage</b>( [$folder|$foldername], @messages, %options )</dt> 
<dd>Move @messages from one $folder to another. <p>BE WARNED that removals from a folder only take place when the folder is closed, so the message is only flagged to be deleted in the opened source folder.</p> <p>BE WARNED that message labels may get lost when a message is moved from one folder type to an other. An attempt is made to translate labels, but there are many differences in interpretation by applications.</p>  <pre>  $mgr-&gt;moveMessage($received, $inbox-&gt;message(1))
    </pre> <p>is equivalent to</p>  <pre>  $mgr-&gt;copyMessage($received, $inbox-&gt;message(1), share =&gt; 1);
  $inbox-&gt;message(1)-&gt;delete;
 -Option--Default
  share   true
    </pre> </dd>
</dl> <dl> 
<dt>share =&gt; BOOLEAN</dt> 

</dl>  <h3>Manage message threads</h3>
<dl> 
<dt>$obj-&gt;<b>discoverThreads</b>( [@folders], %options )</dt> 
<dd>Create a new Mail::Box::Thread::Manager object which collects the message threads found in the combined specified @folders. <p>All other %options are passed to <b>Mail::Box::Thread::Manager::new()</b>.</p>  <pre> -Option       --Default
  folders        &lt;positional folder arguments&gt;
  threader_type  Mail::Box::Thread::Manager
    </pre> </dd>
</dl> <dl> 
<dt>folders =&gt; \@folders</dt> 
<dd>As alternative for positional parameters to select the @folders, you can also pass them via this named parameter.</dd> 
<dt>threader_type =&gt; CLASS</dt> 

</dl> <p>» example:</p>

<pre>  my $t2 = $mgr-&gt;discoverThreads($inbox);
  my $t3 = $mgr-&gt;discoverThreads($inbox, $send);
  my $t1 = $mgr-&gt;discoverThreads(folders =&gt; [ $inbox, $send ]);
</pre> <h3>Internals</h3>
<dl> 
<dt>$obj-&gt;<b>decodeFolderURL</b>($url)</dt> 
<dd>Try to decompose a folder name which is specified as $url (see <b>open()</b>) into separate options. Special characters like @-sign, colon, and slash used in the user or password parts must be passed $url-encoded.</dd> 
<dt>$obj-&gt;<b>toBeThreaded</b>($folder, $messages)</dt> 
<dd>Signal to the manager that all thread managers which are using the specified folder must be informed that new messages are coming in.</dd> 
<dt>$obj-&gt;<b>toBeUnthreaded</b>($folder, $messages)</dt> 
<dd>Signal to the manager that all thread managers which are using the specified folder must be informed that new messages are or going out.</dd>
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
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd>
</dl> <h2>DETAILS</h2>
<p>On many places in the documentation you can read that it is useful to have a manager object. There are two of them: the Mail::Box::Manager, which maintains a set of open folders, and an extension of it: the Mail::Box::Manage::User.</p> <h3>Managing open folders</h3>
<p>It is useful to start your program by creating a folder manager object, an Mail::Box::Manager. The object takes a few burdons from your neck:</p>
<ul> <li>autodetect the type of folder which is used. <p>This means that your application can be fully folder type independent.</p> </li> <li>autoload the required modules <p>There are so many modules involved in MailBox, that it is useful to have some lazy autoloading of code. The manager knows which modules belong to which type of folder.</p> </li> <li>avoid double openings <p>Your programming mistakes may cause the same folder to be opened twice. The result of that could be very destructive. Therefore, the manager keeps track on all open folders and avoids the same folder to be opened for the second time.</p> </li> <li>close folders at clean-up <p>When the program is ending, the manager will cleanly close all folders which are still open. This is required, because the autodestruct sequence of Perl works in an unpredicatable order.</p> </li> <li>message thread detection <p>MailBox can discover message threads which span multiple folders. Any set of open folders may be grouped in a tree of replies on replies on replies. When a folder is closed, it will automatically be removed from the threads, and a new folder can dynamically be added to the structure.</p> </li>
</ul>
<p>The manager is really simplifying things, and should therefore be the base of all programs. However, it is possible to write useful programs without it.</p> <h3>Managing a user</h3>
<p>One step further is the Mail::Box::Manage::User object (since MailBox v2.057), which not only keeps track on open folders, but also collects information about not-open folders.</p>
<p>The user class is, as the name says, targeted on managing one single user. Where the Mail::Box::Manager will open any set of folder files, probably from multiple users, the user class want one root folder directory.</p>
<p>In many aspects, the user manager simplifies the task for user-based servers and other user-centric applications by setting smart defaults.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: Folder $name is not a Mail::Box; cannot add a message.</dt> 
<dd>The folder where the message should be appended to is an object which is not a folder type which extends Mail::Box. Probably, it is not a folder at all. Cast by appendMessage()</dd> 
<dt>Error: Use <b>appendMessage()</b> to add messages which are not in a folder.</dt> 
<dd>You do not need to copy this message into the folder, because you do not share the message between folders. Cast by copyMessage()</dd> 
<dt>Warning: Use <b>moveMessage()</b> or <b>copyMessage()</b> to move between open folders.</dt> 
<dd>The message is already part of a folder, and now it should be appended to a different folder. You need to decide between copy or move, which both will clone the message (not the body, because they are immutable). Cast by appendMessage()</dd> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Error: failed for folder default $class: $@</dt> 
<dd>Cast by open()</dd> 
<dt>Error: folder $name does not exist, failed opening $type.</dt> 
<dd>The folder does not exist and creating is not permitted (see open(create)) or did not succeed. When you do not have sufficient access rights to the folder (for instance wrong password for POP3), this warning will be produced as well. <p>The manager tried to open a folder of the specified type. It may help to explicitly state the type of your folder with the &quot;type&quot; option. There will probably be another warning or error message which is related to this report and provides more details about its cause. You may also have a look at new(autodetect) and new(folder_types). Cast by open()</p> </dd> 
<dt>Error: folder $name is already open.</dt> 
<dd>You cannot ask the manager for a folder which is already open. In some older releases (before MailBox 2.049), this was permitted, but then behaviour changed, because many nasty side-effects are to be expected. For instance, an <b>Mail::Box::update()</b> on one folder handle would influence the second, probably unexpectedly. Cast by open()</dd> 
<dt>Warning: folder type $type is unknown, using autodetect.</dt> 
<dd>The specified folder type (see open(type), possibly derived from the folder name when specified as url) is not known to the manager. This may mean that you forgot to require the Mail::Box extension which implements this folder type, but probably it is a typo. Usually, the manager is able to figure-out which type to use by itself. Cast by open()</dd> 
<dt>Error: illegal folder URL '$url'.</dt> 
<dd>The folder name was specified as URL, but not according to the syntax. See <b>decodeFolderURL()</b> for an description of the syntax. Cast by open()</dd> 
<dt>Error: no foldername specified to open.</dt> 
<dd><b>open()</b> needs a folder name as first argument (before the list of options), or with the &quot;folder&quot; option within the list. If no name was found, the MAIL environment variable is checked. When even that does not result in a usable folder, then this error is produced. The error may be caused by an accidental odd-length option list. Cast by open()</dd> 
<dt>Error: threader $class is not derived from $base.</dt> 
<dd>Cast by discoverThreads()</dd> 
<dt>Error: unusable threader $class: $@</dt> 
<dd>Cast by discoverThreads()</dd> 
<dt>Warning: will never create a folder $name without having write access.</dt> 
<dd>You have set open(create), but only want to read the folder. Create is only useful for folders which have write or append access modes (see Mail::Box::new(access)). Cast by open()</dd> 
<dt>Error: you need to pass a $base derived threader, got $class.</dt> 
<dd>Cast by discoverThreads()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box version 4.02, built on April 10, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

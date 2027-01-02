---
title: "Mail::Box::Manage::User(3)"
name: "mail-box-manage-user"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-manage-user/"
description: "Mail::Box::Manage::User – manage the folders of a user"
---

<p>Mail::Box::Manage::User – manage the folders of a user</p> <h2>INHERITANCE</h2>
<pre> Mail::Box::Manage::User
   is a Mail::Box::Manager
   is a Mail::Reporter
 Mail::Box::Manage::User is extended by
   Mail::Server::IMAP4::User
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::Box::Manage::User;
  use User::Identity;
  my $id      = User::Identity-&gt;new(...);
  my $user    = Mail::Box::Manage::User-&gt;new(
    identity  =&gt; $id,
    folderdir =&gt; "$ENV{HOME}/Mail",
    inbox     =&gt; $ENV{MAIL},
  );
  my $inbox   = $user-&gt;open($user-&gt;inbox);
  my $top     = $user-&gt;topfolder;</code></pre><h2>DESCRIPTION</h2>
<p>Where the Mail::Box::Manager takes care of some set of open folder, this extension will add knowledge about some related person. At the same time, it will try to cache some information about that person's folder files.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Box::Manager.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Box::Manager.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Box::Manager.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Use new(default_folder_type) to explicitly state which kind of folders you use. Improves base, see &quot;Constructors&quot; in Mail::Reporter  <pre> -Option             --Defined in        --Default
  autodetect           Mail::Box::Manager  undef
  collection_type                          Mail::Box::Collection
  default_folder_type  Mail::Box::Manager  'mbox'
  delimiter                                &quot;/&quot;
  folder_id_type                           Mail::Box::Identity
  folder_types         Mail::Box::Manager  &lt;all standard types&gt;
  folderdir            Mail::Box::Manager  [ '.' ]
  folderdirs           Mail::Box::Manager  &lt;synonym for C&lt;folderdir&gt;&gt;
  identity                                 &lt;required&gt;
  inbox                                    undef
  topfolder_name                           '='
    </pre> </dd>
</dl> <dl> 
<dt>autodetect =&gt; $type|\@types</dt> 
 
<dt>collection_type =&gt; $class</dt> 
<dd>Subfolders grouped together.</dd> 
<dt>default_folder_type =&gt; $type|CLASS</dt> 
 
<dt>delimiter =&gt; STRING</dt> 
<dd>The separator used in folder names. This doesn't need to be the same as your directory system is using.</dd> 
<dt>folder_id_type =&gt; CLASS|OBJECT</dt> 
 
<dt>folder_types =&gt; $typedef|\@typedefs</dt> 
 
<dt>folderdir =&gt; DIRECTORY</dt> 
 
<dt>folderdirs =&gt; [DIRECTORIES]</dt> 
 
<dt>identity =&gt; OBJECT</dt> 
<dd>The main difference between the Mail::Box::Manager and this class, is the concept of some person (or virtual person) who's files are being administered by this object. The OBJECT is an User::Identity. <p>The smallest identity that will do: &quot;my $id = User::Identity-&gt;new('myname')&quot;</p> </dd> 
<dt>inbox =&gt; $name</dt> 
<dd>The $name of the user's inbox.</dd> 
<dt>topfolder_name =&gt; $name</dt> 

</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Box::Manager.</p>
<dl> 
<dt>$obj-&gt;<b>defaultFolderType</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Manager</dd> 
<dt>$obj-&gt;<b>delimiter</b>()</dt> 
<dd>Folder path delimiter</dd> 
<dt>$obj-&gt;<b>folderTypeDefs</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Manager</dd> 
<dt>$obj-&gt;<b>folderTypes</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Manager</dd> 
<dt>$obj-&gt;<b>folderdir</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Manager</dd> 
<dt>$obj-&gt;<b>identity</b>()</dt> 
<dd>Returns a User::Identity object.</dd> 
<dt>$obj-&gt;<b>inbox</b>( [$name] )</dt> 
<dd>(Set and) get the $name of the mailbox which is considered the folder for incoming mail. In many protocols, this folder is handled separately. For instance in IMAP this is the only case-insensitive folder name.</dd> 
<dt>$obj-&gt;<b>registerType</b>($type, $class, %options)</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Manager</dd> 
<dt>$obj-&gt;<b>threads</b>( [@params] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Manager</dd> 
<dt>$obj-&gt;<b>topfolder</b>()</dt> 
<dd>Returns the top folder of the user's mailbox storage.</dd>
</dl> <h3>Manage open folders</h3>
<p>Extends &quot;Manage open folders&quot; in Mail::Box::Manager.</p>
<dl> 
<dt>$obj-&gt;<b>close</b>($folder, %options)</dt> 
<dd>Inherited, see &quot;Manage open folders&quot; in Mail::Box::Manager</dd> 
<dt>$obj-&gt;<b>closeAllFolders</b>(%options)</dt> 
<dd>Inherited, see &quot;Manage open folders&quot; in Mail::Box::Manager</dd> 
<dt>$obj-&gt;<b>isOpenFolder</b>($folder)</dt> 
<dd>Inherited, see &quot;Manage open folders&quot; in Mail::Box::Manager</dd> 
<dt>$obj-&gt;<b>open</b>( [$foldername], %options )</dt> 
<dd>Inherited, see &quot;Manage open folders&quot; in Mail::Box::Manager</dd> 
<dt>$obj-&gt;<b>openFolders</b>()</dt> 
<dd>Inherited, see &quot;Manage open folders&quot; in Mail::Box::Manager</dd>
</dl> <h3>Manage existing folders</h3>
<p>Extends &quot;Manage existing folders&quot; in Mail::Box::Manager.</p>
<dl> 
<dt>$obj-&gt;<b>create</b>($name, %options)</dt> 
<dd>Creates a new folder with the specified name. An folder's administrative structure (Mail::Box::Identity) is returned, but the folder is not opened. <p>In the accidental case that the folder already exists, a warning will be issued, and an empty list/&quot;undef&quot; returned.</p> <p>The %options are passed to <b>Mail::Box::create()</b> of your default folder type, except for the options intended for this method itself.</p>  <pre> -Option       --Default
  create_real    true
  create_supers  false
  deleted        false
  id_options     []
    </pre> </dd>
</dl> <dl> 
<dt>create_real =&gt; BOOLEAN</dt> 
<dd>When this option is &quot;false&quot;, the pysical folder will not be created, but only the administration is updated.</dd> 
<dt>create_supers =&gt; BOOLEAN</dt> 
<dd>When you create a folder where upper hierarchy level are missing, they will be created as well.</dd> 
<dt>deleted =&gt; BOOLEAN</dt> 
<dd>The folder starts as deleted.</dd> 
<dt>id_options =&gt; ARRAY</dt> 
<dd>Values passed to the instantiated Mail::Box::Identity. That object is very picky about the initiation values it accepts.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>delete</b>($name)</dt> 
<dd>Remove all signs from the folder on the file-system. Messages still in the folder will be removed. This method returns a &quot;true&quot; value when the folder has been removed or not found, so &quot;&quot;false&quot;&quot; means failure. <p>It is also possible to delete a folder using &quot;$folder-&gt;delete&quot;, which will call this method here. OPTIONS, which are used for some other folder types, will be ignored here: the user's index contains the required details. Improves base, see &quot;Manage existing folders&quot; in Mail::Box::Manager</p>  <pre> -Option   --Defined in        --Default
  recursive  Mail::Box::Manager  &lt;folder's default&gt;
    </pre> </dd>
</dl> <dl> 
<dt>recursive =&gt; BOOLEAN</dt> 

</dl> <p>» example: how to delete a folder</p>

<pre>  print &quot;no xyz (anymore)\n&quot; if $user-&gt;delete('xyz');
</pre> <dl> 
<dt>$obj-&gt;<b>folder</b>($name)</dt> 
<dd>Returns the folder description, a Mail::Box::Identity.</dd> 
<dt>$obj-&gt;<b>folderCollection</b>($name)</dt> 
<dd>Returns a pair: the folder collection (Mail::Box::Collection) and the base name of $name.</dd> 
<dt>$obj-&gt;<b>rename</b>($oldname, $newname, %options)</dt> 
<dd>Rename the folder with name $oldname to $newname. Both names are full pathnames.  <pre> -Option       --Default
  create_supers  false
    </pre> </dd>
</dl> <dl> 
<dt>create_supers =&gt; BOOLEAN</dt> 
<dd>When you rename a folder to a place where upper hierarchy levels are missing, they will get be defined, but with the deleted flag set.</dd>
</dl>  <h3>Move messages to folders</h3>
<p>Extends &quot;Move messages to folders&quot; in Mail::Box::Manager.</p>
<dl> 
<dt>$obj-&gt;<b>appendMessage</b>( [$folder|$foldername], $messages, %options )</dt> 
<dd>Inherited, see &quot;Move messages to folders&quot; in Mail::Box::Manager</dd> 
<dt>$obj-&gt;<b>copyMessage</b>( [$folder|$foldername], @messages, %options )</dt> 
<dd>Inherited, see &quot;Move messages to folders&quot; in Mail::Box::Manager</dd> 
<dt>$obj-&gt;<b>moveMessage</b>( [$folder|$foldername], @messages, %options )</dt> 
<dd>Inherited, see &quot;Move messages to folders&quot; in Mail::Box::Manager</dd>
</dl> <h3>Manage message threads</h3>
<p>Extends &quot;Manage message threads&quot; in Mail::Box::Manager.</p>
<dl> 
<dt>$obj-&gt;<b>discoverThreads</b>( [@folders], %options )</dt> 
<dd>Inherited, see &quot;Manage message threads&quot; in Mail::Box::Manager</dd>
</dl> <h3>Internals</h3>
<p>Extends &quot;Internals&quot; in Mail::Box::Manager.</p>
<dl> 
<dt>$obj-&gt;<b>decodeFolderURL</b>($url)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box::Manager</dd> 
<dt>$obj-&gt;<b>toBeThreaded</b>($folder, $messages)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box::Manager</dd> 
<dt>$obj-&gt;<b>toBeUnthreaded</b>($folder, $messages)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box::Manager</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Box::Manager.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Box::Manager.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd>
</dl> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in Mail::Box::Manager.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: Folder $name is not a Mail::Box; cannot add a message.</dt> 
<dd>The folder where the message should be appended to is an object which is not a folder type which extends Mail::Box. Probably, it is not a folder at all. Cast by appendMessage()</dd> 
<dt>Error: Use <b>appendMessage()</b> to add messages which are not in a folder.</dt> 
<dd>You do not need to copy this message into the folder, because you do not share the message between folders. Cast by copyMessage()</dd> 
<dt>Warning: Use <b>moveMessage()</b> or <b>copyMessage()</b> to move between open folders.</dt> 
<dd>The message is already part of a folder, and now it should be appended to a different folder. You need to decide between copy or move, which both will clone the message (not the body, because they are immutable). Cast by appendMessage()</dd> 
<dt>Error: cannot create folder $name: higher levels missing.</dt> 
<dd>Unless you set create(create_supers), all higher level folders must exist before this new one can be created. Cast by create()</dd> 
<dt>Error: cannot rename folder $from to $to: higher levels are missing.</dt> 
<dd>Unless you set create(create_supers), all higher level folders must exist before this new one can be created. Cast by rename()</dd> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Error: failed for folder default $class: $@</dt> 
<dd>Cast by open()</dd> 
<dt>Error: folder $name already exists.</dt> 
<dd>Cast by create()</dd> 
<dt>Error: folder $name does not exist, failed opening $type.</dt> 
<dd>The folder does not exist and creating is not permitted (see open(create)) or did not succeed. When you do not have sufficient access rights to the folder (for instance wrong password for POP3), this warning will be produced as well. <p>The manager tried to open a folder of the specified type. It may help to explicitly state the type of your folder with the &quot;type&quot; option. There will probably be another warning or error message which is related to this report and provides more details about its cause. You may also have a look at new(autodetect) and new(folder_types). Cast by open()</p> </dd> 
<dt>Error: folder $name is already open.</dt> 
<dd>You cannot ask the manager for a folder which is already open. In some older releases (before MailBox 2.049), this was permitted, but then behaviour changed, because many nasty side-effects are to be expected. For instance, an <b>Mail::Box::update()</b> on one folder handle would influence the second, probably unexpectedly. Cast by open()</dd> 
<dt>Error: folder $name not under top.</dt> 
<dd>Cast by folderCollection()</dd> 
<dt>Warning: folder type $type is unknown, using autodetect.</dt> 
<dd>The specified folder type (see open(type), possibly derived from the folder name when specified as url) is not known to the manager. This may mean that you forgot to require the Mail::Box extension which implements this folder type, but probably it is a typo. Usually, the manager is able to figure-out which type to use by itself. Cast by open()</dd> 
<dt>Error: illegal folder URL '$url'.</dt> 
<dd>The folder name was specified as URL, but not according to the syntax. See <b>decodeFolderURL()</b> for an description of the syntax. Cast by open()</dd> 
<dt>Error: no foldername specified to open.</dt> 
<dd><b>open()</b> needs a folder name as first argument (before the list of options), or with the &quot;folder&quot; option within the list. If no name was found, the MAIL environment variable is checked. When even that does not result in a usable folder, then this error is produced. The error may be caused by an accidental odd-length option list. Cast by open()</dd> 
<dt>Error: source folder for rename does not exist: $from to $to.</dt> 
<dd>Cast by rename()</dd> 
<dt>Error: threader $class is not derived from $base.</dt> 
<dd>Cast by discoverThreads()</dd> 
<dt>Error: unusable threader $class: $@</dt> 
<dd>Cast by discoverThreads()</dd> 
<dt>Error: user manager requires an identity.</dt> 
<dd>Cast by new()</dd> 
<dt>Warning: will never create a folder $name without having write access.</dt> 
<dd>You have set open(create), but only want to read the folder. Create is only useful for folders which have write or append access modes (see Mail::Box::new(access)). Cast by open()</dd> 
<dt>Error: you need to pass a $base derived threader, got $class.</dt> 
<dd>Cast by discoverThreads()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box version 4.02, built on April 10, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

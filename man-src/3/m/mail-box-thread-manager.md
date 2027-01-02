---
title: "Mail::Box::Thread::Manager(3)"
name: "mail-box-thread-manager"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-thread-manager/"
description: "Mail::Box::Thread::Manager – maintain threads within a set of folders"
---

<p>Mail::Box::Thread::Manager – maintain threads within a set of folders</p> <h2>INHERITANCE</h2>
<pre> Mail::Box::Thread::Manager
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $mgr     = Mail::Box::Manager-&gt;new;
  my $folder  = $mgr-&gt;open(folder =&gt; '/tmp/inbox');
  my $threads = $mgr-&gt;threads();
  $threads-&gt;includeFolder($folder);
  my $threads = $msg-&gt;threads(folder =&gt; $folder);
  foreach my $thread ($threads-&gt;all) {
      $thread-&gt;print;
  }
  $threads-&gt;removeFolder($folder);</code></pre><h2>DESCRIPTION</h2>
<p>A (message-)<i>thread</i> is a message with links to messages which followed in reply of that message. And then the messages with replied to the messages, which replied the original message. And so on. Some threads are only one message long (never replied to), some threads are very long.</p>
<p>The &quot;Mail::Box::Thread::Manager&quot; is very powerful. Not only is it able to do a descent job on MH-like folders (makes a trade-off between perfection and speed), it also can maintain threads from messages residing in different opened folders. Both facilities are rare for mail-agents. The manager creates flexible trees with Mail::Box::Thread::Node objects.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Reporter.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Reporter.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Reporter.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>A thread manager object is usually created by a Mail::Box::Manager. One manager can produce more than one of these objects. One thread manager can combine messages from a set of folders, which may be partially overlapping with other objects of the same type. Improves base, see &quot;Constructors&quot; in Mail::Reporter  <pre> -Option     --Default
  dummy_type   Mail::Message::Dummy
  folder       [ ]
  folders      [ ]
  thread_body  false
  thread_type  Mail::Box::Thread::Node
  timespan     '3 days'
  window       10
    </pre> </dd>
</dl> <dl> 
<dt>dummy_type =&gt; CLASS</dt> 
<dd>The type of dummy messages. Dummy messages are used to fill holes in detected threads: referred to by messages found in the folder, but itself not in the folder.</dd> 
<dt>folder =&gt; $folder|\@folders</dt> 
<dd>Specifies which @folders are to be covered by the threads. You can specify one or more open folders. When you close a folder, the manager will automatically remove the messages of that folder from your threads.</dd> 
<dt>folders =&gt; $folder|\@folders</dt> 
<dd>Equivalent to the &quot;folder&quot; option.</dd> 
<dt>thread_body =&gt; BOOLEAN</dt> 
<dd>May thread-detection be based on the content of a message? This has a serious performance implication when there are many messages without &quot;In-Reply-To&quot; and &quot;References&quot; headers in the folder, because it will cause many messages to be parsed. NOT IMPLEMENTED YET.</dd> 
<dt>thread_type =&gt; CLASS</dt> 
<dd>Type of the thread nodes.</dd> 
<dt>timespan =&gt; TIME | 'EVER'</dt> 
<dd>Specify how fast threads usually work: the amount of time between an answer and a reply. This is used in combination with the &quot;window&quot; option to determine when to give-up filling the holes in threads. <p>See Mail::Box::<b>timespan2seconds()</b> for the possibilities for TIME. With 'EVER', the search for messages in a thread will only be limited by the window-size.</p> </dd> 
<dt>window =&gt; INTEGER|'ALL'</dt> 
<dd>The thread-window describes how many messages should be checked at maximum to fill `holes' in threads for folder which use delay-loading of message headers. <p>The constant 'ALL' will cause thread-detection not to stop trying to fill holes, but continue looking until the first message of the folder is reached. Gives the best quality results, but may perform bad.</p> </dd>
</dl> <p>» example:</p>

<pre>  use Mail::Box::Manager;
  my $mgr     = Mail::Box::Manager-&gt;new;
  my $inbox   = $mgr-&gt;open(folder =&gt; $ENV{MAIL});
  my $read    = $mgr-&gt;open(folder =&gt; 'Mail/read');
  my $threads = $mgr-&gt;threads(folders =&gt; [$inbox, $read]);
  # longer alternative for last line:
  my $threads = $mgr-&gt;threads;
  $threads-&gt;includeFolder($inbox);
  $threads-&gt;includeFolder($read);
</pre> <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>byId</b>()</dt> 
<dd>Returns a reference to the index which maps message ids to messages.</dd> 
<dt>$obj-&gt;<b>folder</b>($name)</dt> 
 
<dt>$obj-&gt;<b>folderIndex</b>()</dt> 
 
<dt>$obj-&gt;<b>folders</b>()</dt> 
<dd>Returns the folders as managed by this threader.</dd> 
<dt>$obj-&gt;<b>msgById</b>( $id, [$node] )</dt> 
<dd>Returns the message which the specified $id.</dd>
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
</dl> <h3>Grouping Folders</h3>
<dl> 
<dt>$obj-&gt;<b>includeFolder</b>(@folders)</dt> 
<dd>Add one or more @folders to the LIST of folders whose messages are organized in the threads maintained by this object. Duplicated inclusions will not cause any problems. <p>From the folders, the messages which have their header lines parsed (see Mail::Box about lazy extracting) will be immediately scanned. Messages of which the header is known only later will have to report this (see <b>toBeThreaded()</b>).</p> <p>» example:</p>  <pre>  $threads-&gt;includeFolder($inbox, $draft);
    </pre> </dd> 
<dt>$obj-&gt;<b>removeFolder</b>(@folders)</dt> 
<dd>Remove one or more @folders from the LIST of folders whose messages are organized in the threads maintained by this object. <p>» example:</p>  <pre>  $threads-&gt;removeFolder($draft);
    </pre> </dd>
</dl> <h3>The Threads</h3>
<dl> 
<dt>$obj-&gt;<b>all</b>()</dt> 
<dd>Returns all messages which start a thread. The list may contain dummy messages and messages which are scheduled for deletion. <p>To be able to return all threads, thread construction on each message is performed first, which may be slow for some folder-types because is will enforce parsing of message-bodies.</p> </dd> 
<dt>$obj-&gt;<b>known</b>()</dt> 
<dd>Returns the list of all messages which are known to be the start of a thread. Threads containing messages which where not read from their folder (like often happens MH-folder messages) are not yet known, and hence will not be returned. <p>The list may contain dummy messages, and messages which are scheduled for deletion. Threads are detected based on explicitly calling <b>inThread()</b> and <b>thread()</b> with a messages from the folder.</p> <p>Be warned that, each time a message's header is read from the folder, the return of the method can change.</p> </dd> 
<dt>$obj-&gt;<b>sortedAll</b>( [$prepare, [$compare]] )</dt> 
<dd>Returns <b>all()</b> the threads by default, but sorted on timestamp.</dd> 
<dt>$obj-&gt;<b>sortedKnown</b>( [$prepare, [$compare]] )</dt> 
<dd>Returns all <b>known()</b> threads, in sorted order. By default, the threads will be sorted on timestamp, But a different $compare method can be specified.</dd> 
<dt>$obj-&gt;<b>thread</b>($message)</dt> 
<dd>Returns the thread where this $message is the start of. However, there is a possibility that this message is a reply itself. <p>Usually, all messages which are in reply of this message are dated later than the specified one. All headers of messages later than this one are getting parsed first, for each folder in this threads-object.</p> <p>» example:</p>  <pre>  my $threads = $mgr-&gt;threads(folder =&gt; $inbox);
  my $thread  = $threads-&gt;thread($inbox-&gt;message(3));
  print $thread-&gt;string;
    </pre> </dd> 
<dt>$obj-&gt;<b>threadStart</b>($message)</dt> 
<dd>Based on a $message, and facts from previously detected threads, try to build solid knowledge about the thread where this message is in.</dd>
</dl> <h3>Internals</h3>
<dl> 
<dt>$obj-&gt;<b>createDummy</b>($message_id)</dt> 
<dd>Get a replacement message to be used in threads. Be warned that a dummy is not a member of any folder, so the program working with threads must test with <b>Mail::Message::isDummy()</b> before trying things only available to real messages.</dd> 
<dt>$obj-&gt;<b>inThread</b>($message)</dt> 
<dd>Collect the thread-information of one message. The `In-Reply-To' and `Reference' header-fields are processed. If this method is called on a message whose header was not read yet (as usual for MH-folders, for instance) the reading of that header will be triggered here.</dd> 
<dt>$obj-&gt;<b>outThread</b>($message)</dt> 
<dd>Remove the message from the thread-infrastructure. A message is replaced by a dummy.</dd> 
<dt>$obj-&gt;<b>toBeThreaded</b>($folder, @messages)</dt> 
<dd>Include the specified messages in/from the threads managed by this object, if this folder is maintained by this thread-manager.</dd> 
<dt>$obj-&gt;<b>toBeUnthreaded</b>($folder, @messages)</dt> 
<dd>Remove the specified @messages in/from the threads managed by this object, if this folder is maintained by this thread-manager.</dd>
</dl> <h2>DETAILS</h2>
<p>This module implements thread-detection on a folder. Messages created by the better mailers will include &quot;In-Reply-To&quot; and &quot;References&quot; lines, which are used to figure out how messages are related. If you prefer a better thread detection, they are implementable, but there may be a serious performance hit (depends on the type of folder used).</p> <h3>Maintaining threads</h3>
<p>A &quot;Mail::Box::Thread::Manager&quot; object is created by the Mail::Box::Manager, using <b>Mail::Box::Manager::threads()</b>. Each object can monitor the thread-relations between messages in one or more folders. When more than one folder is specified, the messages are merged while reading the threads, although nothing changes in the folder-structure. Adding and removing folders which have to be maintained is permitted at any moment, although may be quite costly in performance.</p>
<p>An example of the maintained structure is shown below. The Mail::Box::Manager has two open folders, and a thread-builder which monitors them both. The combined folders have two threads, the second is two long (msg3 is a reply on msg2). Msg2 is in two folders at once.</p>

<pre>  manager
   |    \
   |     `----------- threads
   |                  |     |
   |                thread thread---thread
   |                  |    /|        /
   |                  |   //        /
   +---- folder1      |  //        /
   |       |         /  //        /
   |       `-----msg1  //        /
   |       `-----msg2-'/        /
   |                  /        /
   `-----folder2     /        /
           |        /        /
           `-----msg2       /
           `-----msg3------'
</pre> <h3>Delayed thread detection</h3>
<p>With <b>all()</b> you get the start-messages of each thread of this folder. When that message was not found in the folder (not saved or already removed), you get a message of the dummy-type. These thread descriptions are in perfect state: all messages of the folder are included somewhere, and each missing message of the threads (<i>holes</i>) are filled by dummies.</p>
<p>However, to be able to detect all threads it is required to have the headers of all messages, which is very slow for some types of folders, especially MH and IMAP folders.</p>
<p>For interactive mail-readers, it is preferred to detect threads only on messages which are in the viewport of the user. This may be sloppy in some situations, but everything is preferable over reading an MH mailbox with 10k e-mails to read only the see most recent messages.</p>
<p>In this object, we take special care not to cause unnecessary parsing (loading) of messages. Threads will only be detected on command, and by default only the message headers are used.</p>
<p>The following reports the Mail::Box::Thread::Node which is related to a message:</p>

<pre>  my $thread = $message-&gt;thread;
</pre>
<p>When the message was not put in a thread yet, it is done now. But, more work is done to return the best thread. Based on various parameters, which where specified when the folder was created, the method walks through the folder to fill the holes which are in this thread.</p>
<p>Walking from back to front (recently arrived messages are usually in the back of the folder), message after message are triggered to be included in their thread. At a certain moment, the whole thread of the requested method is found, a certain maximum number of messages was tried, but that didn't help (search window bound reached), or the messages within the folder are getting too old. Then the search to complete the thread will end, although more messages of them might have been in the folder: we don't scan the whole folder for performance reasons.</p>
<p>Finally, for each message where the head is known, for instance for all messages in mbox-folders, the correct thread is determined immediately. Also, all messages where the head get loaded later, are automatically included.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: attempt to include a none folder: $what.</dt> 
<dd>Cast by includeFolder()</dd> 
<dt>Error: attempt to remove a none folder: $something.</dt> 
<dd>Cast by removeFolder()</dd> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Error: thread manager needs a folder manager to work with.</dt> 
<dd>Cast by new()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box version 4.02, built on April 10, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

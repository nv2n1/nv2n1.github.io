---
title: "Mail::Box::Thread::Node(3)"
name: "mail-box-thread-node"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-thread-node/"
description: "Mail::Box::Thread::Node – one node in a message thread"
---

<p>Mail::Box::Thread::Node – one node in a message thread</p> <h2>INHERITANCE</h2>
<pre> Mail::Box::Thread::Node
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $node = Mail::Box::Thread::Node-&gt;new;
  $node-&gt;addMessage($message);
  ...</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Mail::Box::Thread::Node&quot; maintains one node in the linked list of threads. Each node contains one message, and a list of its follow-ups. Next to that, it refers to its own ancestor and contains information about the trustworthiness of that relationship.</p>
<p>To complicate things a little, because the thread-manager can maintain multiple folders, and merge there content, you may find the same message in more folders. All versions of the same message (based on message-id) are stored in the same node.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Reporter.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Reporter.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Reporter.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>You will not call this method yourself. The Mail::Box::Thread::Manager object will call it to construct &quot;Mail::Box::Thread::Node&quot; objects. Either a &quot;message&quot; or a &quot;messageId&quot; must be supplied. Improves base, see &quot;Constructors&quot; in Mail::Reporter  <pre> -Option    --Default
  dummy_type  undef
  message     undef
  messageId   undef
    </pre> </dd>
</dl> <dl> 
<dt>dummy_type =&gt; $class</dt> 
<dd>Indicates the $class name of dummy messages. Dummy messages are placeholders in a Mail::Box::Thread::Manager data structure.</dd> 
<dt>message =&gt; $message</dt> 
<dd>The $message which is stored in this node. The $message object must be a Mail::Box::Message.</dd> 
<dt>messageId =&gt; $msgid</dt> 
<dd>The $msgid for the message which is stored in this node. Only specify it when you don't have the message yet.</dd>
</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>isDummy</b>()</dt> 
<dd>Returns &quot;true&quot; if the message is a dummy. A dummy is a &quot;hole&quot; in a thread which has follow-ups but does not have a message.</dd> 
<dt>$obj-&gt;<b>messageId</b>()</dt> 
<dd>Return the message-id related to this thread node. Each of the messages listed in this node will have the same ID.</dd>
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
</dl> <h3>The thread node</h3>
<dl> 
<dt>$obj-&gt;<b>addMessage</b>($message)</dt> 
<dd>Add one message to the thread node. If the node contains a dummy, then the dummy is replaced. Otherwise, the messages is added to the end of the list.</dd> 
<dt>$obj-&gt;<b>expand</b>( [BOOLEAN] )</dt> 
<dd>Returns whether this (part of the) folder has to be shown expanded or not. This is simply done by a label, which means that most folder types can store this.</dd> 
<dt>$obj-&gt;<b>message</b>()</dt> 
<dd>Get the message which is stored in this thread node. NOTE: the same message may be located in many folders at the same time, and these folders may be controlled by the same thread manager. <p>In SCALAR context, this method returns the first instance of the message that is not deleted. If all instances are flagged for deletion, then you get the first deleted message. When the open folders only contain references to the message, but no instance, you get a dummy message (see Mail::Message::Dummy).</p> <p>In list context, all instances of the message which have been found are returned.</p> <p>» example:</p>  <pre>  my $threads = $mgr-&gt;threads(folders =&gt; [$draft, $sent]);
  my $node    = $draft-&gt;message(1)-&gt;thread;
  foreach my $instance ($node-&gt;message) {
     print &quot;Found in &quot;, $instance-&gt;folder, &quot;.\n&quot;;
  }
  print &quot;Subject is &quot;, $node-&gt;message-&gt;subject, &quot;.\n&quot;;
    </pre> </dd>
</dl> <h3>The thread order</h3>
<dl> 
<dt>$obj-&gt;<b>followUps</b>()</dt> 
<dd>Returns the list of follow-ups to this thread node. This list may contain parsed, not-parsed, and dummy messages.</dd> 
<dt>$obj-&gt;<b>followedBy</b>($threads)</dt> 
<dd>Register that the $threads are follow-ups to this message. These follow-ups need not be related to each other in any way other than sharing the same parent. <p>Defining the same relation more than once will not cause information to be duplicated.</p> </dd> 
<dt>$obj-&gt;<b>follows</b>($thread, $quality)</dt> 
<dd>Register that the current thread is a reply to the specified $thread. The $quality of the relation is specified by the second argument. The method returns &quot;undef&quot; if the link is not accepted in order to avoid circular references. <p>The relation may be specified more than once, but only the most confident relation is used. For example, if a reply ($quality equals &quot;REPLY&quot;) is specified, later calls to the follow method will have no effect. If &quot;follows&quot; is called with a $quality that matches the current quality, the new thread overrides the previous.</p> </dd> 
<dt>$obj-&gt;<b>repliedTo</b>()</dt> 
<dd>Returns the message(s) to which the message in this node replies. In scalar context, this method will return the message to which the message in this node replies. This message object may be a dummy message. <p>If the message seems to be the first message of a thread, the value &quot;undef&quot; is returned. (Remember that some MUA are not adding reference information to the message's header, so you can never be sure a message is the start of a thread)</p> <p>In list context, this method returns a second string value indicating the confidence that the messages are related. When extended thread discovery is enabled, then some heuristics are applied to determine if messages are related. Values for the STRING may be:</p> </dd>
</dl> <ul> <li>'REPLY' <p>This relation was directly derived from an `in-reply-to' message header field. The relation has a high confidence.</p> </li> <li>'REFERENCE' <p>This relation is based on information found in a `Reference' message header field. One message may reference a list of messages which precede it in the thread. The heuristic attempts to determine relationships between messages assuming that the references are in order. This relation has a lower confidence.</p> </li> <li>'GUESS' <p>The relation is a big guess, with low confidence. It may be based on a subject which seems to be related, or commonalities in the message's body.</p> </li>
</ul> <p>More constants may be added later.</p>
<p>» example:</p>

<pre>  my $question = $answer-&gt;repliedTo;
  my ($question, $quality) = $answer-&gt;repliedTo;
  if($question &amp;&amp; $quality eq 'REPLY') { ... };
</pre> <dl> 
<dt>$obj-&gt;<b>sortedFollowUps</b>( [$prepare, [$compare]] )</dt> 
<dd>Returns the list of <b>followUps()</b>, but sorted. By default sorting is based on the estimated time of the reply. See <b>startTimeEstimate()</b>.</dd>
</dl> <h3>On the whole thread</h3>
<p>Some convenience methods are added to threads, to simplify retrieving information from it.</p>
<dl> 
<dt>$obj-&gt;<b>endTimeEstimate</b>()</dt> 
<dd>Returns a guess as to when the thread has ended (although you never know for sure whether there fill follow messages in the future).</dd> 
<dt>$obj-&gt;<b>ids</b>()</dt> 
<dd>Returns all the ids in the thread starting at the current thread node. <p>» example:</p>  <pre>  $newfolder-&gt;addMessages($folder-&gt;ids($thread-&gt;ids));
  $folder-&gt;delete($thread-&gt;ids);
    </pre> </dd> 
<dt>$obj-&gt;<b>numberOfMessages</b>()</dt> 
<dd>Number of messages in the thread starting at the current thread node, but not counting the dummies.</dd> 
<dt>$obj-&gt;<b>recurse</b>(CODE)</dt> 
<dd>Execute a function for all sub-threads. If the subroutine returns &quot;true&quot;, sub-threads are visited recursively. Otherwise, the current branch traversal is aborted. The routine is called with the thread-node as the only argument.</dd> 
<dt>$obj-&gt;<b>startTimeEstimate</b>()</dt> 
<dd>Returns a guess as to when the thread was started. Each message contains various date specifications (each with various uncertainties resulting from timezones and out-of-sync clocks). One of these date specifications is used as the timestamp for the message. If the node contains a dummy message the lowest timestamp of the replies is returned. Otherwise the estimated timestamp of the node's message is returned.</dd> 
<dt>$obj-&gt;<b>threadMessages</b>()</dt> 
<dd>Returns all the messages in the thread starting at the current thread node. This list will not include dummies. <p>» example:</p>  <pre>  my @t = $folder-&gt;message(3)-&gt;threadStart-&gt;threadMessages;
    </pre> </dd> 
<dt>$obj-&gt;<b>threadToString</b>( [CODE] )</dt> 
<dd>Translate a thread into a string. The string will contain at least one line for each message which was found, but tries to fold dummies. This is useful for debugging, but most message readers will prefer to implement their own thread printer. <p>The optional &quot;CODE&quot; argument is a reference to a routine which will be called for each message in the thread. The routine will be called with the message as the first argument. The default shows the subject of the message. In the first example below, this routine is called seven times.</p> <p>» example:</p>  <pre>  print $node-&gt;threadToString;
    </pre> <p>may result in</p>  <pre>  Subject of this message
  |- Re: Subject of this message
  |-*- Re: Re: Subject of this message
  | |- Re(2) Subject of this message
  | |- [3] Re(2) Subject of this message
  | `- Re: Subject of this message (reply)
  `- Re: Subject of this message
    </pre> <p>The `*' represents a missing message (a &quot;dummy&quot; message). The `[3]' presents a folded thread with three messages.</p>  <pre>  print $node-&gt;threadToString(\&amp;show);
  sub show($) {
     my $message = shift;
     my $subject = $message-&gt;head-&gt;get('subject');
     length $subject ? $subject : '&lt;no subject&gt;';
  }
    </pre> </dd> 
<dt>$obj-&gt;<b>totalSize</b>()</dt> 
<dd>Returns the sum of the size of all the messages in the thread.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Error: thread node needs a message object or msgid.</dt> 
<dd>Cast by new()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box version 4.02, built on April 10, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

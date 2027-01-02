---
title: "Mail::Box::Tie::HASH(3)"
name: "mail-box-tie-hash"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-tie-hash/"
description: "Mail::Box::Tie::HASH – access an existing message folder as a hash"
---

<p>Mail::Box::Tie::HASH – access an existing message folder as a hash</p> <h2>INHERITANCE</h2>
<pre> Mail::Box::Tie::HASH
   is a Mail::Box::Tie
</pre> <h2>SYNOPSIS</h2>
<pre><code>  tie my(%inbox), 'Mail::Box::Tie::HASH', $folder;
  foreach my $msgid (keys %inbox)
  {   print $inbox{$msgid};
      delete $inbox{$msgid};
  }
  $inbox{$msg-&gt;messageId} = $msg;</code></pre><h2>DESCRIPTION</h2>
<p>Certainly when you look at a folder as being a set of related messages based on message-id, it is logical to access the folder through a hash.</p>
<p>For a tied hash, the message-id is used as the key. The message-id is usually unique, but when two or more instances of the same message are in the same folder, one will be flagged for deletion and the other will be returned.</p>
<p>This implementation uses basic folder access routines which are related to the message-id.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Box::Tie.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Box::Tie.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Box::Tie.</p>
<dl> 
<dt>tie <b>%hash</b><b></b>, 'Mail::Box::Tie::HASH', FOLDER</dt> 
<dd>Connects the &quot;FOLDER&quot; object to a &quot;HASH&quot;. <p>» example:</p>  <pre>  my $mgr    = Mail::Box::Manager-&gt;new;
  my $folder = $mgr-&gt;open(access =&gt; 'rw');
  tie my(%inbox), 'Mail::Box::Tie::HASH', $folder;
    </pre> </dd> 
<dt>$class-&gt;<b>new</b>($folder, $type)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Box::Tie</dd>
</dl> <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Box::Tie.</p>
<dl> 
<dt>$obj-&gt;<b>folder</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Tie</dd> 
<dt>$obj-&gt;<b>type</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Tie</dd>
</dl> <h3>Tied Interface</h3>
<dl> 
<dt>$obj-&gt;<b>CLEAR</b>()</dt> 
<dd>Remove the contents of the hash. This is not really possible, but all the messages will be flagged for deletion. <p>» example:</p>  <pre>  %inbox = ();
  %inbox = ($msg-&gt;messageId, $msg); #before adding msg
    </pre> </dd> 
<dt>$obj-&gt;<b>DELETE</b>($message_id)</dt> 
<dd>Remove the message with the specified $message_id. <p>» example:</p>  <pre>  delete $inbox{$msgid};
    </pre> </dd> 
<dt>$obj-&gt;<b>EXISTS</b>($message_id)</dt> 
<dd>Check whether a message with a certain $message_id exists. <p>» example:</p>  <pre>  if(exists $inbox{$msgid}) ...
    </pre> </dd> 
<dt>$obj-&gt;<b>FETCH</b>($message_id)</dt> 
<dd>Get the message with the specified id. The returned message may be a dummy if message thread detection is used. Returns &quot;undef&quot; when there is no message with the specified id. <p>» example:</p>  <pre>  my $msg = $inbox{$msgid};
  if($inbox{$msgid}-&gt;isDummy)  ...
    </pre> </dd> 
<dt>$obj-&gt;<b>FIRSTKEY</b>()</dt> 
<dd>See <b>NEXTKEY()</b>.</dd> 
<dt>$obj-&gt;<b>NEXTKEY</b>($previous)</dt> 
<dd><b>FIRSTKEY()</b> returns the first message-id/message pair from the folder, and NEXTKEY returns the message-id/message pair for the next message, in the order in which the message is stored in the folder. <p>Messages flagged for deletion will <b>not</b> be returned. See the <b>Mail::Box::messages()</b> method of the folder type for more information about the folder message order.</p> <p>» example:</p>  <pre>  foreach my $msgid (keys %inbox) ...
  foreach my $msg (values %inbox) ...
  while(my ($msgid, $msg) = each %inbox) {
     $msg-&gt;print unless $msg-&gt;isDeleted;
  }
    </pre> </dd> 
<dt>$obj-&gt;<b>STORE</b>(undef, $message)</dt> 
<dd>Store a message in the folder. The key must be &quot;undef&quot;, because the message-id of the specified message is taken. This is shown in the first example. However, as you see, it is a bit complicated to specify &quot;undef&quot;, therefore the string &quot;undef&quot; is accepted as well. <p>The message may be converted into something which can be stored in the folder type which is at stake. The added instance is returned.</p> <p>» example:</p>  <pre>  $inbox{ (undef) } = $msg;
  $inbox{undef} = $msg;
    </pre> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: no folder specified to tie to.</dt> 
<dd>Cast by new()</dd> 
<dt>Warning: use undef as key, because the message-id of the message is used.</dt> 
<dd>Cast by STORE()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box version 4.02, built on April 10, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

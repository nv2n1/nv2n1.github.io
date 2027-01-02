---
title: "Mail::Box::Tie::ARRAY(3)"
name: "mail-box-tie-array"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-tie-array/"
description: "Mail::Box::Tie::ARRAY – access an existing message folder as array"
---

<p>Mail::Box::Tie::ARRAY – access an existing message folder as array</p> <h2>INHERITANCE</h2>
<pre> Mail::Box::Tie::ARRAY
   is a Mail::Box::Tie
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::Box::Manager;
  my $mgr    = Mail::Box::Manager-&gt;new;
  my $folder = $mgr-&gt;open(folder =&gt; 'inbox');
  use Mail::Box::Tie::ARRAY;
  tie my(@inbox), 'Mail::Box::Tie::ARRAY', $folder;
  # deprecated, but works too
  use Mail::Box::Tie;
  tie my(@inbox), 'Mail::Box::Tie', $folder;
  foreach (@inbox) {print $_-&gt;short}
  print $_-&gt;print foreach @inbox;
  my $emails = @inbox;
  print $inbox[3];
  print scalar @inbox;
  push @inbox, Mail::Box::Message-&gt;new(...);
  delete $inbox[6];
  print $inbox[0]-&gt;head-&gt;get('status');
  my $folder = tied @inbox;
  untie @inbox;</code></pre><h2>DESCRIPTION</h2>
<p>Certainly when you look at a folder as a list of messages, it is logical to access the folder through an array.</p>
<p>Not all operations on arrays are supported. Actually, most functions which would reduce the size of the array are modified instead to mark messages for deletion.</p>
<p>Examples what you <i>cannot</i> do:</p>

<pre>  shift/unshift/pop/splice @inbox;
</pre>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Box::Tie.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Box::Tie.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Box::Tie.</p>
<dl> 
<dt>tie <b>@array</b><b></b>, 'Mail::Box::Tie::ARRAY', FOLDER</dt> 
<dd>Create the tie on an existing folder. <p>» example: tie an array to a folder</p>  <pre>  my $mgr   = Mail::Box::Manager-&gt;new;
  my $inbox = $mgr-&gt;new(folder =&gt; $ENV{MAIL});
  tie my(@inbox), 'Mail::Box::Tie::Array', ref $inbox, $inbox;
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
<dt>$obj-&gt;<b>DELETE</b>()</dt> 
<dd>Flag a message to be removed. Be warned that the message stays in the folder, and is not removed before the folder is written. <p>» example:</p>  <pre>  delete $inbox[5];
  $inbox[5]-&gt;delete;   #same
    </pre> </dd> 
<dt>$obj-&gt;<b>FETCH</b>($index)</dt> 
<dd>Get the message which is at the indicated location in the list of messages contained in this folder. Deleted messages will be returned as &quot;undef&quot;. <p>» example:</p>  <pre>  print $inbox[3];     # 4th message in the folder
  print @inbox[3,0];   # 4th and first of the folder
  print $inbox[-1];    # last message
    </pre> </dd> 
<dt>$obj-&gt;<b>FETCHSIZE</b>()</dt> 
<dd>Return the total number of messages in a folder. This is called when the folder-array is used in scalar context, for instance. <p>» example:</p>  <pre>  if(@inbox &gt; 10)    # contains more than 10 messages?
  my $nrmsgs = @inbox;
    </pre> </dd> 
<dt>$obj-&gt;<b>PUSH</b>(@messages)</dt> 
<dd>Add @messages to the end of the folder. <p>» example:</p>  <pre>  push @inbox, $newmsg;
    </pre> </dd> 
<dt>$obj-&gt;<b>STORE</b>($index, $message)</dt> 
<dd>Random message replacement is not permitted --doing so would disturb threads etc. An error occurs if you try to do this. The only thing which is allowed is to store a message at the first free index at the end of the folder (which is also achievable with <b>PUSH()</b>). <p>» example:</p>  <pre>  $inbox[8]  = $add;
  $inbox[-1] = $add;
  push @inbox, $add;
    </pre> </dd> 
<dt>$obj-&gt;<b>STORESIZE</b>($length)</dt> 
<dd>Sets all messages behind from $length to the end of folder to be deleted.</dd>
</dl> <h2>DETAILS</h2> <h3>Folder tied as array</h3>
<p><i>Limitations</i></p>
<p>This module implements &quot;TIEARRAY&quot;, &quot;FETCH&quot;, &quot;STORE&quot;, &quot;FETCHSIZE&quot;, &quot;STORESIZE&quot;, &quot;DELETE&quot;, &quot;PUSH&quot;, and &quot;DESTROY&quot;.</p>
<p>This module does not implement all other methods as described in the Tie::Array documentation, because the real array of messages is not permitted to shrink or be mutilated.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: cannot simply replace messages in a folder: use delete old, then push new.</dt> 
<dd>Cast by STORE()</dd> 
<dt>Error: no folder specified to tie to.</dt> 
<dd>Cast by new()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box version 4.02, built on April 10, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

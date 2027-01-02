---
title: "Mail::Box-Cookbook(3)"
name: "mail-box-cookbook"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-cookbook/"
description: "Mail::Box-Cookbook – Examples how to use Mail::Box"
---

<p>Mail::Box-Cookbook – Examples how to use Mail::Box</p> <h2>DESCRIPTION</h2>
<p>The Mail::Box package is a suite of classes for accessing and managing email folders in a folder-independent manner. This manual demonstrates a few simple applications. Please contribute with examples and fixes. It may also help to have a look at the programs included in the &quot;scripts/&quot; and the &quot;examples/&quot; directories of the distribution.</p> <h3>The Manager</h3>
<p>For more details about all the packages which are involved in the Mail::Box suite you have to read Mail::Box-Overview. But you do not need to know much if you want to use the Mail::Box suite.</p>
<p>Please use the manager to open your folders. You will certainly benefit from it. The manager takes care of detecting which folder type you are using, and which folders are open. The latter avoids the accidental re-opening of an already open folder.</p>
<p>The &quot;examples/open.pl&quot; script contains mainly</p>

<pre> my $mgr    = Mail::Box::Manager-&gt;new;
 my $folder = $mgr-&gt;open($filename);
 foreach my $message ($folder-&gt;messages) {
     print $message-&gt;get('Subject') || '&lt;no subject&gt;', &quot;\n&quot;;
 }
 $folder-&gt;close;
</pre>
<p>which shows all the most important functions. It will cause all subjects of the messages in the indicated folder to be listed. So: although the number of packages included in the Mail::Box module is huge, only little is needed for normal programs.</p>
<p>In stead of calling &quot;close&quot; on the folder, you may also call</p>

<pre> $mgr-&gt;closeAllFolders;
</pre>
<p>If you forget to close a folder, changes will not be written. This may change in the future.</p> <h3>Multi part messages</h3>
<p>In early days of Internet, multi-part messages were very rare. However, in recent years, a large deal of all transmitted message have attachments. This makes handling of the bodies of messages a bit harder: when a message contains more than one part, which part is then the most important to read?</p>
<p>To complicate life, multi-parts can be nested: each part may be a multi-part by itself. This means that programs handling the message content must be recursive or skip multi-parts.</p>
<p>The central part of the &quot;examples/multipart.pl&quot; script reads:</p>

<pre> foreach my $message ($folder-&gt;messages) {
     show_type($message);
 }
 show_type($) {
     my $msg = shift;
     print $msg-&gt;get('Content-Type'), &quot;\n&quot;;
     if($msg-&gt;isMultipart) {
         foreach my $part ($msg-&gt;parts) {
             show_type($part);
         }
     }
 }
</pre>
<p>Each part is a message by itself. It has a header and a body. A multipart message has a special body: it contains a list of parts and optionally also a preamble and an epilogue, which are respectively the lines before and after the parts. These texts may be ignored, because they are only descriptive on how the multi-part was created.</p> <h3>Filter</h3>
<p>The target is to select a few messages from one folder, to move them to an other. The &quot;examples/takelarge.pl&quot; script demonstrates how to achieve this. <b>Be warned:</b> it will replace your input folder!</p>
<p>As abstract of the crucial part:</p>

<pre> my $inbox = $mgr-&gt;open('inbox', access =&gt; 'rw');
 my $large = $mgr-&gt;open('large', access =&gt; 'a', create =&gt; 1);
 foreach my $message ($inbox-&gt;messages) {
     next if $message-&gt;size &lt; $size;
     $mgr-&gt;moveMessage($large, $message);
 }
 $inbox-&gt;close;
 $large-&gt;close;
</pre>
<p>The &quot;inbox&quot; is opened for read and write: first read all messages, and then write the smaller folder without moved messages back. The &quot;large&quot; folder is created if the file does not exist yet. In any case, messages will be added to the end of the folder.</p>
<p>The manager is needed to move the message: to unregister the message from the first folder, and reregister it in the second. You can move more messages at once, if you like. When you move to a folder which is not open, you even better do that: it will be faster:</p>

<pre> my @move = grep {$_-&gt;size &gt;= $size} $inbox-&gt;messages;
 $mgr-&gt;moveMessage($large, @move);
</pre>
<p>In this example, the &quot;size&quot; of the message determines whether the message is moved or not. Of course, there are many other criteria you can use. For instance, use &quot;timestamp&quot; to find old messages:</p>

<pre> use constant YEAR =&gt; 365 * 24 * 60 * 60;
 my $now = time;
 my @old = grep {$_-&gt;timestamp - $now &gt; YEAR} $inbox-&gt;messages;
 $mgr-&gt;moveMessage($oldbox, @old);
</pre> <h3>Create a reply</h3>
<p>The complex message treatment is implemented in Mail::Message::Construct and automatically loaded when needed. It is sufficient to simply call &quot;reply&quot; on any message:</p>

<pre> my $folder  = ...;
 my $message = $folder-&gt;message(8);
 my $reply   = $message-&gt;reply;
 $folder-&gt;addMessage($reply);
 $reply-&gt;print;
</pre>
<p>The method is quite complex, as demonstrated by &quot;examples/reply.pl&quot;, in which the construction of a reply-message is shown.</p>
<p>Three kinds of reply messages can be made: one which does not include the original message at all (NO), then one which inlines the original message quoted (INLINE), and as third possibility the original message as attachment (ATTACH).</p>
<p>The &quot;include&quot; parameter selects the kind of reply. When you reply to binary or multi-part messages, INLINE will automatically promoted to ATTACH. By default text will be stripped from the original senders signature. Multi-part messages are stripped from attachments which qualify as signature. In case a multi-part (after stripping) only contains one part, and that INLINE is requested, it will be 'flattened': the reply may be a single-part.</p>
<p>Have a look at the parameters which can be passed to reply in Mail::Message::Construct. For a single-part reply, the return will be</p>

<pre> prelude
 quoted original
 postlude
 --
 signature
</pre>
<p>A multipart body will be</p>

<pre> part 1: prelude
         [ see attachment ]
         postlude
 part 2: stripped original multipart
 part 3: signature
</pre> <h3>Build a message</h3>
<p>There are three ways to create a message which is not a reply:</p>
<ul> <li><b>Mail::Message::buildFromBody()</b> <p>Start with creating a body, and transform that into a message.</p> </li> <li><b>Mail::Message::build()</b> <p>create the whole message at once.</p> </li> <li><b>Mail::Message::read()</b> <p>read a message from a file-handle, scalar, or array of lines.</p> </li>
</ul>
<p>All three methods are implemented in Mail::Message::Construct. Please, do yourself a favor, and give preference to the &quot;build*&quot; methods, over the &quot;read&quot;, because they are much more powerful. Use the &quot;read&quot; only when you have the message on STDIN or an array of lines which is supplied by an external program.</p>
<p>Very important to remember from now on: information about the content of the body (the &quot;Content-*&quot; lines in the header) is stored within the body object, for as long as the body is not contained with a message object.</p>
<p>For instance, $message method &quot;decoded&quot; returns the decoded body of the $message. It is a body object by itself, however outside a real message. Then you may want to play around with it, by concatenating some texts: again resulting in a new body. Each body contains the right &quot;Content-*&quot; information. Then, finally, you create a message specifying the body and extra header lines. At that moment you need to specify the source and destination addresses (the &quot;From&quot; and &quot;To&quot; lines&gt;). At that moment, the body will automatically be encoded to be acceptable for mail folders and transmission programs.</p>

<pre> my $body = Mail::Message::Body-&gt;new
  ( mime_type         =&gt; 'text/css'
  , transfer_encoding =&gt; '8bit'
  , data              =&gt; \@lines
  );
</pre>
<p>Above example creates a body, with explicitly stating what kind of data is stored in it. The default mime type is &quot;text/plain&quot;. The transfer encoding defaults to &quot;none&quot;. Each message will get encoded on the moment it is added to a message. The default encoding depends on the mime type.</p>
<p>To start with the first way to create a message. This solution provides maximum control over the message creation. Quite some work is hidden for you when executing the next line.</p>

<pre> my $message = Mail::Message-&gt;buildFromBody
   ( $body
   , From =&gt; 'me@example.com'
   , To   =&gt; 'you@anywhere.net'
   , Cc   =&gt; [ Mail::Address-&gt;parse($groupalias) ]
   );
</pre>
<p>For header lines, you may specify a string, an address object (Mail::Address), or an array of such addresses. If you want to create multi-part messages, you need to create a multi-part body yourself first.</p>
<p>The second way of constructing a message uses the &quot;build&quot; method. A demonstration can be found in &quot;examples/build.pl&quot;. In only one class method call the header and the (possible multi-parted) body is created.</p>
<p>With the &quot;data&quot; option, you can specify one scalar which contains a whole body or an array of lines. Using the &quot;file&quot; option, a file-handle or filename specifies a body. The &quot;attach&quot; option refers to construed bodies and messages. Each option can be used as often as needed. If more than one source of data is provided, a multi-part message is produced.</p>

<pre> my $message = Mail::Message-&gt;build
  ( From       =&gt; 'me@example.com'
  , To         =&gt; 'you@anywhere.net'
  , 'X-Mailer' =&gt; 'Automatic mailing system'
  , data       =&gt; \@lines
  , file       =&gt; 'logo.jpg'
  , attach     =&gt; $signature_body
  );
</pre> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box version 4.02, built on April 10, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

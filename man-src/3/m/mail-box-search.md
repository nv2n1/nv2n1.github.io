---
title: "Mail::Box::Search(3)"
name: "mail-box-search"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-search/"
description: "Mail::Box::Search – select messages within a mail box"
---

<p>Mail::Box::Search – select messages within a mail box</p> <h2>INHERITANCE</h2>
<pre> Mail::Box::Search
   is a Mail::Reporter
 Mail::Box::Search is extended by
   Mail::Box::Search::Grep
   Mail::Server::IMAP4::Search
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::Box::Manager;
  my $mgr    = Mail::Box::Manager-&gt;new;
  my $folder = $mgr-&gt;open('Inbox');
  my $filter = Mail::Box::Search::[something]-&gt;new;
  my @msgs   = $filter-&gt;search($folder, ...);
  if($filter-&gt;search($message)) {...}</code></pre><h2>DESCRIPTION</h2>
<p>This &quot;Mail::Box::Search&quot; class is the base class for various message scan algorithms. The selected messages can be labeled. Boolean operations on messages are supported.</p>
<p>Currently implemented searches:</p>
<dl> 
<dt>Mail::Box::Search::Grep</dt> 
<dd>Match header or body against a regular expression in a UNIX &quot;grep&quot; like fashion.</dd> 
<dt>&quot;Mail::Box::Search::SpamAssassin&quot;</dt> 
<dd>The original implementation supported only SpamAssassin 2.x, and therefore this implementation was removed for Mail::Box 4.</dd> 
<dt>&quot;Mail::Box::Search::IMAP&quot;</dt> 
<dd>Search an IMAP folder for special interface IMAP folders provide for it. Implementation not completed.</dd>
</dl>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Reporter.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Reporter.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Reporter.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Create a filter. Improves base, see &quot;Constructors&quot; in Mail::Reporter  <pre> -Option    --Default
  binaries    &lt;C&lt;false&gt;&gt;
  decode      &lt;C&lt;true&gt;&gt;
  delayed     true
  deleted     false
  deliver     undef
  in          'BODY'
  label       undef
  limit       0
  logical     'REPLACE'
  multiparts  true
    </pre> </dd>
</dl> <dl> 
<dt>binaries =&gt; BOOLEAN</dt> 
<dd>Whether to include binary bodies in the search.</dd> 
<dt>decode =&gt; BOOLEAN</dt> 
<dd>Decode the messages before the search takes place. Even plain text messages can be encoded, for instance as &quot;quoted-printable&quot;, which may disturb the results. However, decoding will slow-down the search.</dd> 
<dt>delayed =&gt; BOOLEAN</dt> 
<dd>Include the delayed messages (which will be parsed) in the search. If you set this to &quot;false&quot;, you may find fewer hits.</dd> 
<dt>deleted =&gt; BOOLEAN</dt> 
<dd>In most cases, you will not be interested in results which are found in messages flagged to be deleted. However, with this option you can specify you want them to be searched too.</dd> 
<dt>deliver =&gt; undef|CODE|'DELETE'</dt> 
<dd>The exact functionality of this parameter differs per search method, so read the applicable man-page. In any case &quot;undef&quot; means that details are not collected for this search, which is the fastest search. <p>&quot;DELETE&quot; will flag the message to be flagged for deletion. You may also specify your own CODE reference. With an reference to an array, the information about the matches is collected as a list of hashes, one hash per match.</p> </dd> 
<dt>in =&gt; 'HEAD'|'BODY'|'MESSAGE'</dt> 
<dd>Where to look for the match.</dd> 
<dt>label =&gt; $label</dt> 
<dd>Mark all selected messages with the specified label. If this field is not specified, the message will not get a label; search() also returns a LIST of selected messages.</dd> 
<dt>limit =&gt; $number</dt> 
<dd>Limit the search to the specified $number of messages. When the $number is positive, the search starts at the first message in the folder or thread. A negative $number starts at the end of the folder. If the limit is set to zero, there is no limit.</dd> 
<dt>logical =&gt; 'REPLACE'|'AND'|'OR'|'NOT'|'AND NOT'|'OR NOT'</dt> 
<dd>Only applicable in combination with a &quot;label&quot;. How to handle the existing labels. In case of &quot;REPLACE&quot;, messages which already are carrying the label are stripped from their selection (unless they match again). With &quot;AND&quot;, the message must be selected by this search and already carry the label, otherwise the label will not be set. Specify &quot;OR&quot; to have newly selected messages added to the set of already selected messages. <p>&quot;NOT&quot; is &quot;true&quot; for messages which do not fulfil the search. The details output will still contain the places where the match was found, however those messages will complementary set of messages will be labeled and returned.</p> </dd> 
<dt>multiparts =&gt; BOOLEAN</dt> 
<dd>Are multiparts to be included in the search results? Some MUA have problems handling details received from the search. When this flag is turned off, the body of multiparts will be ignored. The parts search will include the preamble and epilogue.</dd>
</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>deliver</b>()</dt> 
 
<dt>$obj-&gt;<b>doMultiparts</b>()</dt> 
 
<dt>$obj-&gt;<b>parseDelayed</b>()</dt> 
 
<dt>$obj-&gt;<b>skipDeleted</b>()</dt> 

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
</dl> <h3>Searching</h3>
<dl> 
<dt>$obj-&gt;<b>inBody</b>($part, $body)</dt> 
<dd>Tests whether body contains the requesting information. See the specific search module for its parameters.</dd> 
<dt>$obj-&gt;<b>inHead</b>($part, $head)</dt> 
<dd>Tests whether header contains the requesting information. See the specific search module for its parameters.</dd> 
<dt>$obj-&gt;<b>search</b>($folder|$thread|$message|ARRAY)</dt> 
<dd>Check which messages from the $folder (Mail::Box) match the search parameters. The matched messages are returned as list. You can also specify a $thread (a Mail::Box::Thread::Node), one single $message (a Mail::Message), or an &quot;ARRAY&quot; of messages. <p>Sometimes we know how only one match is needed. In this case, this searching will stop at the first match. For instance, when &quot;limit&quot; is -1 or 1, or when the search in done in scalar context.</p> <p>» example:</p>  <pre>  my $grep = Mail::Box::Search::Grep-&gt;new(
    match   =&gt; 'My Name Is Nobody',
    deliver =&gt; 'PRINT'
  );
  $grep-&gt;search($folder);
  my $message = $folder-&gt;message(3);
  $grep-&gt;search($message);
  my $thread  = $message-&gt;threadStart;
  $grep-&gt;search($thread);
    </pre> </dd> 
<dt>$obj-&gt;<b>searchPart</b>($part)</dt> 
<dd>Search this message $part for matches.</dd>
</dl> <h3>The Results</h3>
<dl> 
<dt>$obj-&gt;<b>printMatch</b>( [$fh], HASH )</dt> 
<dd>Print the information about the match (see new(deliver)) in some understandable way. If no file handle $fh is specified, the output will go to the selected filehandle (see &quot;perldoc -f select&quot;).</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: cannot search in body.</dt> 
<dd>The search object does not implement <b>inBody()</b>, and can therefore not search a message body. Cast by new()</dd> 
<dt>Error: cannot search in header.</dt> 
<dd>The search object does not implement <b>inHead()</b>, and can therefore not search a message header. Cast by new()</dd> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Error: don't know how to deliver results in $what.</dt> 
<dd>The search results cannot be delivered in the specific way, because that is not a defined alternative. Cast by new()</dd> 
<dt>Error: expect messages to search, not $what.</dt> 
<dd>Cast by search()</dd> 
<dt>Error: search in BODY, HEAD or MESSAGE, not $what.</dt> 
<dd>The &quot;in&quot; option offers only three alternatives. Cast by new()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box version 4.02, built on April 10, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

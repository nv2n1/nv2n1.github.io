---
title: "Mail::Server::IMAP4::Search(3)"
name: "mail-server-imap4-search"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-server-imap4-search/"
description: "Mail::Server::IMAP4::Search – select messages within a IMAP folder (not completed)"
---

<p>Mail::Server::IMAP4::Search – select messages within a IMAP folder (not completed)</p> <h2>INHERITANCE</h2>
<pre> Mail::Server::IMAP4::Search
   is a Mail::Box::Search
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::Box::Manager;
  my $mgr    = Mail::Box::Manager-&gt;new;
  my $folder = $mgr-&gt;open('imap4:Inbox');
  my $filter = Mail::Server::IMAP4::Search-&gt;new(...);
  my @msgs   = $filter-&gt;search($folder);
  if($filter-&gt;search($message)) {...}</code></pre><h2>DESCRIPTION</h2>
<p>THIS PACKAGES IS NOT IMPLEMENTED YET... (it's waiting for a volunteer)</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Box::Search.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Box::Search.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Box::Search.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;METHODS&quot; in Mail::Box::Search  <pre> -Option    --Defined in       --Default
  binaries    Mail::Box::Search  &lt;C&lt;false&gt;&gt;
  decode      Mail::Box::Search  &lt;C&lt;true&gt;&gt;
  delayed     Mail::Box::Search  true
  deleted     Mail::Box::Search  false
  deliver     Mail::Box::Search  undef
  in          Mail::Box::Search  'BODY'
  label       Mail::Box::Search  undef
  limit       Mail::Box::Search  0
  logical     Mail::Box::Search  'REPLACE'
  multiparts  Mail::Box::Search  true
    </pre> </dd>
</dl> <dl> 
<dt>binaries =&gt; BOOLEAN</dt> 
 
<dt>decode =&gt; BOOLEAN</dt> 
 
<dt>delayed =&gt; BOOLEAN</dt> 
 
<dt>deleted =&gt; BOOLEAN</dt> 
 
<dt>deliver =&gt; undef|CODE|'DELETE'</dt> 
 
<dt>in =&gt; 'HEAD'|'BODY'|'MESSAGE'</dt> 
 
<dt>label =&gt; $label</dt> 
 
<dt>limit =&gt; $number</dt> 
 
<dt>logical =&gt; 'REPLACE'|'AND'|'OR'|'NOT'|'AND NOT'|'OR NOT'</dt> 
 
<dt>multiparts =&gt; BOOLEAN</dt> 

</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Box::Search.</p>
<dl> 
<dt>$obj-&gt;<b>deliver</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Search</dd> 
<dt>$obj-&gt;<b>doMultiparts</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Search</dd> 
<dt>$obj-&gt;<b>parseDelayed</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Search</dd> 
<dt>$obj-&gt;<b>skipDeleted</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Search</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Box::Search.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Box::Search.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd>
</dl> <h3>Searching</h3>
<p>Extends &quot;Searching&quot; in Mail::Box::Search.</p>
<dl> 
<dt>$obj-&gt;<b>inBody</b>($part, $body)</dt> 
<dd>Inherited, see &quot;Searching&quot; in Mail::Box::Search</dd> 
<dt>$obj-&gt;<b>inHead</b>($part, $head)</dt> 
<dd>Inherited, see &quot;Searching&quot; in Mail::Box::Search</dd> 
<dt>$obj-&gt;<b>search</b>($folder|$thread|$message|ARRAY)</dt> 
<dd>Inherited, see &quot;Searching&quot; in Mail::Box::Search</dd> 
<dt>$obj-&gt;<b>searchPart</b>($part)</dt> 
<dd>Inherited, see &quot;Searching&quot; in Mail::Box::Search</dd>
</dl> <h3>The Results</h3>
<p>Extends &quot;The Results&quot; in Mail::Box::Search.</p>
<dl> 
<dt>$obj-&gt;<b>printMatch</b>( [$fh], HASH )</dt> 
<dd>Inherited, see &quot;The Results&quot; in Mail::Box::Search</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Error: expect messages to search, not $what.</dt> 
<dd>Cast by search()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box-IMAP4 version 4.01, built on December 13, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

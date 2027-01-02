---
title: "Mail::Box::Search::Grep(3)"
name: "mail-box-search-grep"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-search-grep/"
description: "Mail::Box::Search::Grep – select messages within a mail box like grep does"
---

<p>Mail::Box::Search::Grep – select messages within a mail box like grep does</p> <h2>INHERITANCE</h2>
<pre> Mail::Box::Search::Grep
   is a Mail::Box::Search
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::Box::Manager;
  my $mgr    = Mail::Box::Manager-&gt;new;
  my $folder = $mgr-&gt;open('Inbox');
  my $filter = Mail::Box::Search::Grep-&gt;new(
     label =&gt; 'selected',
     in =&gt; 'BODY', match =&gt; qr/abc?d*e/
  );
  my @msgs   = $filter-&gt;search($folder);
  my $filter = Mail::Box::Search::Grep-&gt;new(
    field =&gt; 'To',
    match =&gt; $my_email,
  );
  if($filter-&gt;search($message)) {...}</code></pre><h2>DESCRIPTION</h2>
<p>Try to find some text strings in the header and footer of messages. Various ways to limit the search to certain header fields, the whole header, only the body, the whole message, but even binary multiparts, are provided for.</p>
<p>The name <i>grep</i> is derived from the UNIX tool <i>grep</i>, which means: &quot;Get Regular Expression and Print&quot;. Although you can search using regular expressions (the Perl way of them), you do not have to print those as result.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Box::Search.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Box::Search.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Box::Search.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Create a UNIX-grep like search filter. Improves base, see &quot;METHODS&quot; in Mail::Box::Search  <pre> -Option    --Defined in       --Default
  binaries    Mail::Box::Search  &lt;C&lt;false&gt;&gt;
  decode      Mail::Box::Search  &lt;C&lt;true&gt;&gt;
  delayed     Mail::Box::Search  true
  deleted     Mail::Box::Search  false
  deliver                        undef
  field                          undef
  in          Mail::Box::Search  &lt;$field ? 'HEAD' : C&lt;'BODY'&gt;&gt;
  label       Mail::Box::Search  undef
  limit       Mail::Box::Search  0
  logical     Mail::Box::Search  'REPLACE'
  match                          &lt;required&gt;
  multiparts  Mail::Box::Search  true
    </pre> </dd>
</dl> <dl> 
<dt>binaries =&gt; BOOLEAN</dt> 
 
<dt>decode =&gt; BOOLEAN</dt> 
 
<dt>delayed =&gt; BOOLEAN</dt> 
 
<dt>deleted =&gt; BOOLEAN</dt> 
 
<dt>deliver =&gt; undef|CODE|'DELETE'|LABEL|'PRINT'|REF-ARRAY</dt> 
<dd>Store the details about where the match was found. The search may take much longer when this feature is enabled. <p>When an ARRAY is specified it will contain a list of references to hashes. Each hash contains the information of one match. A match in a header line will result in a line with fields &quot;message&quot;, &quot;part&quot;, and &quot;field&quot;, where the field is a Mail::Message::Field object. When the match is in the body the hash will contain a &quot;message&quot;, &quot;part&quot;, &quot;linenr&quot;, and &quot;line&quot;.</p> <p>In case of a CODE reference, that routine is called for each match. The first argument is this search object and the second a reference to same hash as would be stored in the array.</p> <p>The &quot;PRINT&quot; will call <b>printMatchedHead()</b> or <b>printMatchedBody()</b> when any matching header resp body line was found. The output is minimized by not reprinting the message info on multiple matches in the same message.</p> <p>&quot;DELETE&quot; will flag the message to be deleted in case of a match. When a multipart's part is matched, the whole message will be flagged for deletion.</p> </dd> 
<dt>field =&gt; undef|$field|REGEX|CODE</dt> 
<dd>Not valid in combination with &quot;in&quot; set to &quot;BODY&quot;. Pass one full $field name (case-insensitive). Use a REGEX to select more than one header line to be scanned. CODE is a routine which is called for each field in the header. The CODE is called with the header as first, and the field as second argument. If the CODE returns &quot;true&quot;, the message is selected.</dd> 
<dt>in =&gt; 'HEAD'|'BODY'|'MESSAGE'</dt> 
 
<dt>label =&gt; $label</dt> 
 
<dt>limit =&gt; $number</dt> 
 
<dt>logical =&gt; 'REPLACE'|'AND'|'OR'|'NOT'|'AND NOT'|'OR NOT'</dt> 
 
<dt>match =&gt; STRING|REGEX|CODE</dt> 
<dd>The pattern to be search for can be a REGular EXpression, or a STRING. In both cases, the match succeeds if it is found anywhere within the selected fields. <p>With a CODE reference, that function will be called each field or body-line. When the result is &quot;true&quot;, the details are delivered. The call formats are</p>  <pre>  $code-&gt;($head, $field);          # for HEAD searches
  $code-&gt;($body, $linenr, $line);  # for BODY searches
    </pre> <p>The $head resp $body are one message's head resp. body object. The $field is a header line which matches. The $line and $linenr tell the matching line in the body.</p> <p>Be warned that when you search in &quot;MESSAGE&quot; the code must accept both formats.</p> </dd> 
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
<dt>$obj-&gt;<b>printMatch</b>( [$fh], $match )</dt> 
<dd>Inherited, see &quot;The Results&quot; in Mail::Box::Search</dd> 
<dt>$obj-&gt;<b>printMatchedBody</b>($fh, $match)</dt> 
 
<dt>$obj-&gt;<b>printMatchedHead</b>($fh, $match)</dt> 

</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Error: expect messages to search, not $what.</dt> 
<dd>Cast by search()</dd> 
<dt>Error: grep requires a match pattern.</dt> 
<dd>Cast by new()</dd> 
<dt>Error: unsupported field selector $take.</dt> 
<dd>Cast by new()</dd> 
<dt>Error: unsupported match pattern $match.</dt> 
<dd>Cast by new()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box version 4.02, built on April 10, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

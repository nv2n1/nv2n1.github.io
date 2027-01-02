---
title: "Mail::Box::MH::Index(3)"
name: "mail-box-mh-index"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-mh-index/"
description: "Mail::Box::MH::Index – keep index files for messages."
---

<p>Mail::Box::MH::Index – keep index files for messages.</p> <h2>INHERITANCE</h2>
<pre> Mail::Box::MH::Index
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $index = Mail::Box::MH::Index-&gt;new;
  $index-&gt;read(...)
  $index-&gt;write(...)</code></pre><h2>DESCRIPTION</h2>
<p>Message folders which store their data in one single file per message are very inefficient for producing subject overviews and for computing message threads. The &quot;Mail::Box::MH::Index&quot; object is able to store and read a the headers of a set of &quot;Mail::Box::MH::Message&quot; messages which are part of a single &quot;Mail::Box::MH&quot; folder in one file.</p>
<p>When the &quot;Mail::Box::MH::Index&quot; functionality is enabled by specifying Mail::Box::MH::new(keep_index) when opening a folder, the index file is automatically read. When the folder is closed, a new index file is created.</p>
<p>Special care is taken to avoid problems which occur when the user changes or removes message files without updating the index. If the index is not trustworthy it will not be used (costing some performance for the reader of the folder).</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Reporter.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Reporter.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Reporter.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Reporter  <pre> -Option   --Default
  filename   &lt;required&gt;
  head_type  Mail::Message::Head::Subset
  head_wrap  72
    </pre> </dd>
</dl> <dl> 
<dt>filename =&gt; $file</dt> 
<dd>The $file which is used to store the headers of all the e-mails for one folder. This must be an absolute pathname.</dd> 
<dt>head_type =&gt; $class</dt> 
<dd>The type of headers which will be used to store header information when it is read from the index file. You can not be sure the index contains all header line (the mailbox may have been updated without updating the index) so this will usually be (an sub-class of) Mail::Message::Head::Subset.</dd> 
<dt>head_wrap =&gt; $nrchars</dt> 
<dd>The preferred maximum number of characters in each header line.</dd>
</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>filename</b>()</dt> 
<dd>Returns the name of the index file.</dd>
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
</dl> <h3>The Index</h3>
<dl> 
<dt>$obj-&gt;<b>append</b>(@messages)</dt> 
<dd>Append @messages to the index file.</dd> 
<dt>$obj-&gt;<b>get</b>($msgfile)</dt> 
<dd>Look if there is header info for the specified $msgfile. The filename represents one message in folder type which are organized as directory. This method will return an object of the new(head_type) as specified during creation of the index object, or &quot;undef&quot; if the information is not known or not trustworthy -i.e. the file size changed.</dd> 
<dt>$obj-&gt;<b>read</b>()</dt> 
<dd>Read the index file. The header objects can after this be requested with the <b>get()</b> method.</dd> 
<dt>$obj-&gt;<b>write</b>(@messages)</dt> 
<dd>Write an index file containing the headers specified @messages (Mail::Message objects).</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: MH index requires a filename.</dt> 
<dd>Cast by new()</dd> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box version 4.02, built on April 10, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

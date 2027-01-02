---
title: "Mail::Box::MH::Labels(3)"
name: "mail-box-mh-labels"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-mh-labels/"
description: "Mail::Box::MH::Labels – maintain MH message related labels"
---

<p>Mail::Box::MH::Labels – maintain MH message related labels</p> <h2>INHERITANCE</h2>
<pre> Mail::Box::MH::Labels
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $labels = Mail::Box::MH::Labels-&gt;new;
  $labels-&gt;read(...)
  $labels-&gt;write(...)</code></pre><h2>DESCRIPTION</h2>
<p>MH type message folders use one dedicated file per folder-directory to list special tags to messages in that folder. By doing this, mail agents may avoid parsing all the messages, which is very resource consuming.</p>
<p>Labels can be used to group messages, for instance to reflect which messages have been read or which look like spam. Some labels are predefined, but more can be added without limitation.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Reporter.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Reporter.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Reporter.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Reporter  <pre> -Option  --Default
  filename  &lt;required&gt;
    </pre> </dd>
</dl> <dl> 
<dt>filename =&gt; $file</dt> 
<dd>The $file which is used in each directory to store the headers of all mails. The filename must be an absolute path.</dd>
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
</dl> <h3>The Label Table</h3>
<dl> 
<dt>$obj-&gt;<b>append</b>($messages)</dt> 
<dd>Append the label information about the specified $messages to the end of the label file. The information will not be merged with the information already present in the label file.</dd> 
<dt>$obj-&gt;<b>get</b>($msgnr)</dt> 
<dd>Look if there is label info for message $msgnr.</dd> 
<dt>$obj-&gt;<b>print</b>($fh, $messages)</dt> 
<dd>Print the labels of the specified messages to the opened file.</dd> 
<dt>$obj-&gt;<b>read</b>()</dt> 
<dd>Read all label information from the file. When the file does not exist, this will return &quot;undef&quot;.</dd> 
<dt>$obj-&gt;<b>write</b>(@messages)</dt> 
<dd>Write the labels related to the specified @messages to the label file.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: MH labels require a filename.</dt> 
<dd>Cast by new()</dd> 
<dt>Fault: cannot append to MH labels file $file: $!</dt> 
<dd>Cast by append()</dd> 
<dt>Fault: cannot write MH labels file to $file: $!</dt> 
<dd>Cast by write()</dd> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Fault: error while closing MH labels file $file after append: $!</dt> 
<dd>Cast by append()</dd> 
<dt>Fault: error while closing MH labels file $file after write: $!</dt> 
<dd>Cast by write()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box version 4.02, built on April 10, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

---
title: "Mail::Box::Tie(3)"
name: "mail-box-tie"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-tie/"
description: "Mail::Box::Tie – access an existing message-folder as an array or hash"
---

<p>Mail::Box::Tie – access an existing message-folder as an array or hash</p> <h2>INHERITANCE</h2>
<pre> Mail::Box::Tie is extended by
   Mail::Box::Tie::ARRAY
   Mail::Box::Tie::HASH
</pre> <h2>SYNOPSIS</h2>
<p>As an array:</p><pre><code>  tie my(@inbox), Mail::Box::Tie::ARRAY =&gt; $folder;
  print $inbox[3];</code></pre><p>or as hash:</p><pre><code>  tie my(%inbox), Mail::Box::Tie::HASH =&gt; $folder;
  print $inbox{'&lt;12379.124879@example.com&gt;'};</code></pre><h2>DESCRIPTION</h2>
<p>Folders certainly look like an array of messages, so why not just access them as one? Or, the order is not important, but the message-ids are (give relations): why not access them from a hash based on this message-id? Programs using one of these ties will look simpler than programs using the more traditional method calls.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>$class-&gt;<b>new</b>($folder, $type)</dt> 
<dd>Do not call this method directly, but via the tie interface.</dd>
</dl> <h3>Attributes</h3>
<dl> 
<dt>$obj-&gt;<b>folder</b>()</dt> 
 
<dt>$obj-&gt;<b>type</b>()</dt> 

</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: no folder specified to tie to.</dt> 
<dd>Cast by new()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box version 4.02, built on April 10, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

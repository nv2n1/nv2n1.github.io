---
title: "Dancer::Deprecation(3)"
name: "dancer-deprecation"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-deprecation/"
description: "Dancer::Deprecation – handle deprecation messages"
---

<p>Dancer::Deprecation – handle deprecation messages</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>SYNOPSIS</h2>
<pre><code>  Dancer::Deprecation-&gt;deprecated(
    feature =&gt; 'sub_name',
    version =&gt; '1.3000',
    reason  =&gt; '...',
  );</code></pre><h2>DESCRIPTION</h2> <h3>METHODS</h3>
<p><i>deprecated</i></p>
<p>List of possible parameters:</p>
<dl> 
<dt><b>feature</b> name of the feature to deprecate</dt> 
 
<dt><b>version</b> from which version the feature is deprecated</dt> 
 
<dt><b>message</b> message to display</dt> 
 
<dt><b>fatal</b> if set to true, raises a Dancer::Exception (Core::Deprecation) instead of carp</dt> 
 
<dt><b>reason</b> why is the feature deprecated</dt> 

</dl>
<p>You can call the method with no arguments, and a default message using information from &quot;caller&quot; will be built for you.</p> <h2>LICENSE</h2>
<p>This module is free software and is distributed under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>This module has been written by Alexis Sukrieh &lt;sukria@sukria.net&gt;</p> <h2>SEE ALSO</h2>
<p>Package::DeprecationManager</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

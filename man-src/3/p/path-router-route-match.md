---
title: "Path::Router::Route::Match(3)"
name: "path-router-route-match"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-router-route-match/"
description: "Path::Router::Route::Match – The result of a Path::Router match"
---

<p>Path::Router::Route::Match – The result of a Path::Router match</p> <h2>VERSION</h2>
<p>version 0.15</p> <h2>DESCRIPTION</h2>
<p>This is the object returned from calling &quot;match&quot; on a Path::Router instance. It contains all the information you would need to do any dispatching nessecary.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
 
<dt><b>path</b></dt> 
<dd>This is the path that was matched.</dd> 
<dt><b>mapping</b></dt> 
<dd>This is the mapping of your router part names to the actual parts of the path. If your route had no &quot;variables&quot;, then this will be an empty HASH ref.</dd> 
<dt><b>route</b></dt> 
<dd>This is the Path::Router::Route instance that was matched.</dd> 
<dt><b>target</b></dt> 
<dd>This method simply delegates to the &quot;target&quot; method of the &quot;route&quot; that was matched.</dd> 
<dt><b>meta</b></dt> 

</dl> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2011 Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

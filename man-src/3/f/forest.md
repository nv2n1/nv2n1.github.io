---
title: "Forest(3)"
name: "forest"
section: "3"
letter: "f"
url: "/docs/linux/man/3-forest/"
description: "Forest – A collection of n-ary tree related modules"
---

<p>Forest – A collection of n-ary tree related modules</p> <h2>DESCRIPTION</h2>
<p>Forest is intended to be a replacement for the Tree::Simple family of modules, and fixes many of the issues that have always bothered me about them. It is by no means a complete replacement yet, but should eventually grow to become that.</p>
<p>For more information please refer to the individual module documentation, starting with Forest::Tree.</p> <h2>TODO</h2>
<dl> 
<dt>More documentation</dt> 
<dd>This is 0.10 so it is (still) lacking quite a bit of docs (I am being really lazy sorry). Although I invite people to read the source, it is quite simple really.</dd> 
<dt>More tests</dt> 
<dd>The coverage is in the low 90s, but there is still a lot of behavioral stuff that could use some testing too.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>Tree::Simple</dt> 
<dd>I wrote this module a few years ago and I had served me well, but recently I find myself getting frustrated with some of the uglier bits of this module. So Forest is a re-write of this module.</dd> 
<dt>Tree</dt> 
<dd>This is an ambitious project to replace all the Tree related modules with a single core implementation. There is some good code in here, but the project seems to be very much on the back-burner at this time.</dd> 
<dt>OCaml port of Forest</dt> 
<dd>Ask me about the OCaml port of this module, it is also sitting on my hard drive waiting for release. It actually helped quite a bit in terms of helping me settle on the APIs for this module. Static typing can be very helpful sometimes.</dd>
</dl> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p>
<p>With contributions from:</p>
<p>Yuval (nothingmuch) Kogman</p>
<p>Guillermo (groditi) Roditi</p>
<p>Florian (rafl) Ragwitz</p>
<p>Jesse (doy) Luehrs</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2014 Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

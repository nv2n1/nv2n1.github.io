---
title: "Path::IsDev::HeuristicSet::Basic(3)"
name: "path-isdev-heuristicset-basic"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-isdev-heuristicset-basic/"
description: "Path::IsDev::HeuristicSet::Basic – Basic IsDev set of Heuristics"
---

<p>Path::IsDev::HeuristicSet::Basic – Basic IsDev set of Heuristics</p> <h2>VERSION</h2>
<p>version 1.001003</p> <h2>METHODS</h2> <h3>&quot;negative_heuristics&quot;</h3>
<p>Excluding heuristics in this set are</p>
<dl> 
<dt>1. &quot;IsDev::IgnoreFile&quot;</dt> 
 
<dt>2. &quot;HomeDir&quot;</dt> 
 
<dt>3. &quot;PerlINC&quot;</dt> 

</dl> <h3>&quot;heuristics&quot;</h3>
<p>Heuristics included in this set:</p>
<dl> 
<dt>1. &quot;Tool::Dzil&quot;</dt> 
 
<dt>2. &quot;Tool::MakeMaker&quot;</dt> 
 
<dt>3. &quot;Tool::ModuleBuild&quot;</dt> 
 
<dt>4. &quot;META&quot;</dt> 
 
<dt>5. &quot;Changelog&quot;</dt> 
 
<dt>6. &quot;TestDir&quot;</dt> 
 
<dt>7. &quot;DevDirMarker&quot;</dt> 
 
<dt>8. &quot;MYMETA&quot;</dt> 
 
<dt>9. &quot;Makefile&quot;</dt> 
 
<dt>10. &quot;VCS::Git&quot;</dt> 

</dl> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

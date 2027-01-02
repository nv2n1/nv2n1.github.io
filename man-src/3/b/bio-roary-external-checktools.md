---
title: "Bio::Roary::External::CheckTools(3)"
name: "bio-roary-external-checktools"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-external-checktools/"
description: "Bio::Roary::External::CheckTools – Check external executables are available and are the correct version"
---

<p>Bio::Roary::External::CheckTools – Check external executables are available and are the correct version</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS Functionality borrowed from PROKKA by Torsten Seemann. Check external executables are available and are the correct version</h2>
<pre>   use Bio::Roary::External::CheckTools;
   
   my $obj = Bio::Roary::External::CheckTools-&gt;new();
   $obj-&gt;check_all_tools;
</pre> <h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>

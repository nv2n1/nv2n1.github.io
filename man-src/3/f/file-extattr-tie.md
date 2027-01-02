---
title: "File::ExtAttr::Tie(3)"
name: "file-extattr-tie"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-extattr-tie/"
description: "File::ExtAttr::Tie – Tie interface to extended attributes of files"
---

<p>File::ExtAttr::Tie – Tie interface to extended attributes of files</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::ExtAttr::Tie;
  use Data::Dumper;
  tie %a,
    "File::ExtAttr::Tie", "/Applications (Mac  OS 9)/Sherlock 2",
    { namespace =&gt; 'user' };
  print Dumper \%a;</code></pre><p>produces:</p><pre><code>  $VAR1 = {
           'com.apple.FinderInfo' =&gt; 'APPLfndf!?',
           'com.apple.ResourceFork' =&gt; '?p?p5I'
          };</code></pre><h2>DESCRIPTION</h2>
<p>File::ExtAttr::Tie provides access to extended attributes of a file through a tied hash. Creating a new key creates a new extended attribute associated with the file. Modifying the value or removing a key likewise modifies/removes the extended attribute.</p>
<p>Internally this module uses the File::ExtAttr module. So it has the same restrictions as that module in terms of OS support.</p> <h2>METHODS</h2>
<dl> 
<dt>tie &quot;File::ExtAttr::Tie&quot;, $filename, [\%flags]</dt> 
<dd>The flags are the same optional flags as in File::ExtAttr. Any flags given here will be passed to all operations on the tied hash. Only the &quot;namespace&quot; flag makes sense. The hash will be tied to the default namespace, if no flags are given.</dd>
</dl> <h2>SEE ALSO</h2>
<p>File::ExtAttr</p> <h2>AUTHOR</h2>
<p>David Leadbeater, &lt;http://dgl.cx/contact&gt;</p>
<p>Documentation by Richard Dawe, &lt;richdawe@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2006 by David Leadbeater</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.5 or, at your option, any later version of Perl 5 you may have available.</p>
<p>1; __END__</p>

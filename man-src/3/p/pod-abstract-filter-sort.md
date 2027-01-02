---
title: "Pod::Abstract::Filter::sort(3)"
name: "pod-abstract-filter-sort"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-abstract-filter-sort/"
description: "Pod::Abstract::Filter::sort – alphabetically sort sub-sections within a POD section."
---

<p>Pod::Abstract::Filter::sort – alphabetically sort sub-sections within a POD section.</p> <h2>USAGE</h2>
<ul> <li>Sort the METHODS section in the target document:  <pre> paf sort -heading=METHODS Your::Module::Name
    </pre> </li> <li>Sort as specified, where your document has:  <pre> =head1 METHODS
 =for sorting
 {etc}
    </pre> <p>In this case the &quot;=for sorting&quot; label will cause all subheadings to be sorted alphabetically, you don't need to specify a section.</p>  <pre> paf sort Your::Module::Name
    </pre> </li>
</ul> <h2>AUTHOR</h2>
<p>Ben Lilburne &lt;bnej80@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2025 Ben Lilburne</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 75:</dt> 
<dd>You forgot a '=back' before '=head1'</dd>
</dl>

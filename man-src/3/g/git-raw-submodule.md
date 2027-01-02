---
title: "Git::Raw::Submodule(3)"
name: "git-raw-submodule"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-submodule/"
description: "Git::Raw::Submodule – Git submodule class"
---

<p>Git::Raw::Submodule – Git submodule class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>foreach( $repo, \&amp;callback )</h3>
<p>Iterate over all tracked submodules of a repository. Calls &quot;\&amp;callback&quot; for each submodule. The callback receives a single argument, the name of the submodule. A non-zero return value will terminate the loop.</p> <h3>lookup( $repo, $name )</h3>
<p>Lookup submodule information by name or path. Returns a Git::Raw::Submodule object.</p> <h3>init( $overwrite )</h3>
<p>Just like &quot;git submodule init&quot;, this copies information about the submodule into &quot;.git/config&quot;.</p> <h3>open( )</h3>
<p>Open the repository for a submodule. Returns a Git::Raw::Repository object.</p> <h3>update( $init, [\%update_opts] )</h3>
<p>Update a submodule. This will clone a missing submodule and checkout the subrepository to the commit specified in the index of the containing repository. If the submodule repository doesn't contain the target commit, then the submodule is fetched using the fetch options supplied in &quot;\%update_opts&quot;. If the submodule is not initialized, setting the $init flag to true will initialize the submodule before updating. Otherwise, this method will thrown an exception if attempting to update an uninitialzed repository.</p>
<p>Valid fields for %update_opts are:</p>
<ul> <li>&quot;checkout_opts&quot; <p>See &quot;Git::Raw::Repository-&gt;checkout()&quot;.</p> </li> <li>&quot;fetch_opts&quot; <p>See &quot;Git::Raw::Remote-&gt;fetch()&quot;.</p> </li> <li>&quot;allow_fetch&quot; <p>Allow fetching from the submodule's default remote if the target commit isn't found. Enabled by default.</p> </li>
</ul> <h3>name( )</h3>
<p>Get the name of submodule.</p> <h3>path( )</h3>
<p>Get the path to the submodule.</p> <h3>url( )</h3>
<p>Get the URL of the submodule.</p> <h3>add_to_index( )</h3>
<p>Add current submodule HEAD commit to index of superproject.</p> <h3>sync( )</h3>
<p>Copy submodule remote info into submodule repo.</p> <h3>reload( )</h3>
<p>Reread submodule info from config, index, and HEAD.</p> <h2>AUTHOR</h2>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2019 Jacques Germishuys.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>

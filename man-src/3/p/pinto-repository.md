---
title: "Pinto::Repository(3)"
name: "pinto-repository"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pinto-repository/"
description: "Pinto::Repository – Coordinates the database, files, and indexes"
---

<p>Pinto::Repository – Coordinates the database, files, and indexes</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>ATTRIBUTES</h2> <h3>root</h3> <h3>config</h3> <h3>db</h3> <h3>store</h3> <h3>locator</h3> <h3>locker</h3> <h2>METHODS</h2> <h3>locate( target =&gt; );</h3> <h3>lock( $LOCK_TYPE )</h3> <h3>unlock</h3> <h3><b>get_stack()</b></h3> <h3>get_stack( $stack_name )</h3> <h3>get_stack( $stack_object )</h3>
<p>Returns the Pinto::Schema::Result::Stack object with the given $stack_name. If the argument is a Pinto::Schema::Result::Stack, then it just returns that. If there is no stack with such a name in the repository, throws an exception. If you do not specify a stack name (or it is undefined) then you'll get whatever stack is currently marked as the default stack.</p>
<p>The stack object will not be open for revision, so you will not be able to change any of the registrations for that stack. To get a stack that you can modify, use &quot;open_stack&quot;.</p> <h3><b>get_stack_maybe()</b></h3> <h3>get_stack_maybe( $stack_name )</h3> <h3>get_stack_maybe( $stack_object )</h3>
<p>Same as &quot;get_stack&quot; but simply returns undef if the stack does not exist rather than throwing an exception.</p> <h3><b>get_default_stack()</b></h3>
<p>Returns the Pinto::Schema::Result::Stack that is currently marked as the default stack in this repository. This is what you get when you call &quot;get_stack&quot; without any arguments.</p>
<p>The stack object will not be open for revision, so you will not be able to change any of the registrations for that stack. To get a stack that you can modify, use &quot;open_stack&quot;.</p>
<p>At any time, there must be exactly one default stack. This method will throw an exception if it discovers that condition is not true.</p> <h3><b>get_all_stacks()</b></h3>
<p>Returns a list of all the Pinto::Schema::Result::Stack objects in the repository. You can sort them as strings (by name) or numerically (by last modification time).</p> <h3>get_revision($commit)</h3> <h3>get_revision_maybe($commit)</h3> <h3>get_package( target =&gt; $pkg_spec )</h3>
<p>Returns a &lt;Pinto:Schema::Result::Package&gt; representing the latest version of the package in the repository with the same name as the package target <b>and</b> <b>the same or higher version</b> as the package spec. See Pinto::Target::Package for the definition of a package target.</p> <h3>get_package( name =&gt; $pkg_name )</h3>
<p>Returns a &lt;Pinto:Schema::Result::Package&gt; representing the latest version of the package in the repository with the given $pkg_name. If there is no such package with that name in the repository, returns nothing.</p> <h3>get_package( name =&gt; $pkg_name, path =&gt; $dist_path )</h3>
<p>Returns the &lt;Pinto:Schema::Result::Package&gt; with the given $pkg_name that belongs to the distribution identified by $dist_path. If there is no such package in the repository, returns nothing.</p>
<p>TODO: Consider making this a &quot;maybe&quot; function and the wrapping it with a version that throws exceptions if no match is found. See get_stack_maybe() for an example.</p> <h3>get_distribution( target =&gt; $target )</h3>
<p>Given a Pinto::Target::Package, returns the Pinto::Schema::Result::Distribution that contains the <b>latest version of</b> <b>the package</b> in this repository with the same name as the target <b>and the</b> <b>same or higher version as the target</b>. Returns nothing if no such distribution is found.</p>
<p>Given a Pinto::Target::Distribution, returns the Pinto::Schema::Result::Distribution from this repository with the same author id and archive attributes as the target. Returns nothing if no such distribution is found.</p> <h3>get_distribution( path =&gt; $dist_path )</h3>
<p>Given a distribution path, (for example &quot;AUTHOR/Dist-1.0.tar.gz&quot; or &quot;A/AU/AUTHOR/Dist-1.0.tar.gz&quot; returns the Pinto::Schema::Result::Distribution from this repository that is identified by the author ID and archive file name in the path. Returns nothing if no such distribution is found.</p> <h3>get_distribution( author =&gt; $author, archive =&gt; $archive )</h3>
<p>Given an author id and a distribution archive file basename, returns the Pinto::Schema::Result::Distribution from this repository with those attributes. Returns nothing if no such distribution exists.</p>
<p>TODO: Consider making this a &quot;maybe&quot; function and the wrapping it with a version that throws exceptions if no match is found. See get_stack_maybe() for an example.</p> <h3>ups_distribution( target =&gt; target )</h3>
<p>Given a Pinto::Target::Package, locates the distribution that contains the latest version of the package across all upstream repositories with the same name as the target, and the same or higher version as the target. If such distribution is found, it is fetched and added to this repository. If it is not found, then an exception is thrown.</p>
<p>Given a Pinto::Target::Distribution, locates the first distribution in any upstream repository with the same author and archive as the target. If such distribution is found, it is fetched and added to this repository. If it is not found, then an exception is thrown.</p>
<p>TODO: Consider making this a &quot;maybe&quot; function and the wrapping it with a version that throws exceptions if no match is found. See get_stack_maybe() for an example.</p> <h3>add( archive =&gt; $path, author =&gt; $id )</h3> <h3>add( archive =&gt; $path, author =&gt; $id, source =&gt; $uri )</h3>
<p>Adds the distribution archive located on the local filesystem at $path to the repository in the author directory for the author with $id. The packages provided by the distribution will be indexed, and the prerequisites will be recorded. If the &quot;source&quot; is specified, it must be the URI to the root of the repository where the distribution came from. Otherwise, the &quot;source&quot; defaults to &quot;LOCAL&quot;. Returns a Pinto::Schema::Result::Distribution object representing the newly added distribution.</p> <h3>fetch_distribution( uri =&gt; $uri )</h3>
<p>Fetches a distribution archive from a remote URI and adds it to this repository. The packages provided by the distribution will be indexed, and the prerequisites will be recorded. Returns a Pinto::Schema::Result::Distribution object representing the fetched distribution.</p> <h3><b>clean_files()</b></h3>
<p>Deletes all distribution archives that are on the filesystem but not in the database. This can happen when an Action fails or is aborted prematurely.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

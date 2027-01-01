---
title: "File::Find::Object(3)"
name: "file-find-object"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-find-object/"
description: "File::Find::Object – An object oriented File::Find replacement"
---

<p>File::Find::Object – An object oriented File::Find replacement</p> <h2>VERSION</h2>
<p>version 0.3.9</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::Find::Object;
    my $tree = File::Find::Object-&gt;new({}, @targets);
    while (my $r = $tree-&gt;next()) {
        print $r ."\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>File::Find::Object does the same job as File::Find but works like an object and with an iterator. As File::Find is not object oriented, one cannot perform multiple searches in the same application. The second problem of File::Find is its file processing: after starting its main loop, one cannot easily wait for another event and so get the next result.</p>
<p>With File::Find::Object you can get the next file by calling the <b>next()</b> function, but setting a callback is still possible.</p> <h2>FUNCTIONS</h2> <h3>new</h3>
<pre>    my $ffo = File::Find::Object-&gt;new( { options }, @targets);
</pre>
<p>Create a new File::Find::Object object. @targets is the list of directories or files which the object should explore.</p>
<p><i>options</i></p>
<dl> 
<dt>depth</dt> 
<dd>Boolean - returns the directory content before the directory itself.</dd> 
<dt>nocrossfs</dt> 
<dd>Boolean - doesn't continue on filesystems different than the parent.</dd> 
<dt>followlink</dt> 
<dd>Boolean - follow symlinks when they point to a directory. <p>You can safely set this option to true as File::Find::Object does not follow the link if it detects a loop.</p> </dd> 
<dt>filter</dt> 
<dd>Function reference - should point to a function returning TRUE or FALSE. This function is called with the filename to filter, if the function return FALSE, the file is skipped.</dd> 
<dt>callback</dt> 
<dd>Function reference - should point to a function, which would be called each time a new file is returned. The function is called with the current filename as an argument.</dd>
</dl> <h3>next</h3>
<p>Returns the next file found by the File::Find::Object. It returns undef once the scan is completed.</p> <h3>item</h3>
<p>Returns the current filename found by the File::Find::Object object, i.e: the last value returned by <b>next()</b>.</p> <h3>next_obj</h3>
<p>Like <b>next()</b> only returns the result as a convenient File::Find::Object::Result object. &quot;$ff-&gt;next()&quot; is equivalent to &quot;$ff-&gt;next_obj()-&gt;path()&quot;.</p> <h3>item_obj</h3>
<p>Like <b>item()</b> only returns the result as a convenient File::Find::Object::Result object. &quot;$ff-&gt;item()&quot; is equivalent to &quot;$ff-&gt;item_obj()-&gt;path()&quot;.</p> <h3>$ff-&gt;set_traverse_to([@children])</h3>
<p>Sets the children to traverse to from the current node. Useful for pruning items to traverse.</p>
<p>Accepts a single array reference.</p>
<p>Example:</p>

<pre>    $ff-&gt;set_traverse_to([ grep { ! /\A\./ } @{ $ff-&gt;get_traverse_to }]);
</pre> <h3>$ff-&gt;<b>prune()</b></h3>
<p>Prunes the current directory. Equivalent to $ff-&gt;set_traverse_to([]).</p> <h3>[@children] = $ff-&gt;<b>get_traverse_to()</b></h3>
<p>Retrieves the children that will be traversed to. Returns a single array reference.</p>
<p>(Example under &quot;set_traverse_to&quot;).</p> <h3>[@files] = $ff-&gt;<b>get_current_node_files_list()</b></h3>
<p>Gets all the files that appear in the current directory. This value remains constant for every node, even after traversal or calls to set_traverse_to() and is useful to use as the basis of the argument for set_traverse_to().</p>
<p>Returns a single array reference.</p> <h2>BUGS</h2>
<p>No bugs are known, but it doesn't mean there aren't any.</p> <h2>SEE ALSO</h2>
<p>There's an article about this module in the Perl Advent Calendar of 2006: &lt;http://perladvent.pm.org/2006/2/&gt;.</p>
<p>File::Find is the core module for traversing files in perl, which has several limitations.</p>
<p>File::Next, File::Find::Iterator, File::Walker and the unmaintained File::FTS are alternatives to this module.</p> <h2>LICENSE</h2>
<p>Copyright (C) 2005, 2006 by Olivier Thauvin</p>
<p>This package is free software; you can redistribute it and/or modify it under the following terms:</p>
<p>1. The GNU General Public License Version 2.0 - http://www.opensource.org/licenses/gpl-license.php</p>
<p>2. The Artistic License Version 2.0 - http://www.perlfoundation.org/legal/licenses/artistic-2_0.html</p>
<p>3. At your option - any later version of either or both of these licenses.</p> <h2>SUPPORT</h2> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<ul> <li>MetaCPAN <p>A modern, open-source CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;https://metacpan.org/release/File-Find-Object&gt;</p> </li> <li>RT: CPAN's Bug Tracker <p>The RT ( Request Tracker ) website is the default bug/issue tracking system for CPAN.</p> <p>&lt;https://rt.cpan.org/Public/Dist/Display.html?Name=File-Find-Object&gt;</p> </li> <li>CPANTS <p>The CPANTS is a website that analyzes the Kwalitee ( code metrics ) of a distribution.</p> <p>&lt;http://cpants.cpanauthors.org/dist/File-Find-Object&gt;</p> </li> <li>CPAN Testers <p>The CPAN Testers is a network of smoke testers who run automated tests on uploaded CPAN distributions.</p> <p>&lt;http://www.cpantesters.org/distro/F/File-Find-Object&gt;</p> </li> <li>CPAN Testers Matrix <p>The CPAN Testers Matrix is a website that provides a visual overview of the test results for a distribution on various Perls/platforms.</p> <p>&lt;http://matrix.cpantesters.org/?dist=File-Find-Object&gt;</p> </li> <li>CPAN Testers Dependencies <p>The CPAN Testers Dependencies is a website that shows a chart of the test results of all dependencies for a distribution.</p> <p>&lt;http://deps.cpantesters.org/?module=File::Find::Object&gt;</p> </li>
</ul> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;bug-file-find-object at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=File-Find-Object&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>The code is open to the world, and available for you to hack on. Please feel free to browse it and play with it, or whatever. If you want to contribute patches, please send me a diff or prod me to pull from your repository :)</p>
<p>&lt;https://github.com/shlomif/perl-file-find-object&gt;</p>

<pre>  git clone git://github.com/shlomif/perl-file-find-object.git
</pre> <h2>AUTHOR</h2>
<p>Shlomi Fish &lt;shlomif@cpan.org&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/shlomif/perl-file-find-object/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2000 by Olivier Thauvin and others.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>

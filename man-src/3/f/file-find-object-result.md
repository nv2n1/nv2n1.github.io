---
title: "File::Find::Object::Result(3)"
name: "file-find-object-result"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-find-object-result/"
description: "File::Find::Object::Result – a result class for File::Find::Object"
---

<p>File::Find::Object::Result – a result class for File::Find::Object</p> <h2>VERSION</h2>
<p>version 0.3.9</p> <h2>DESCRIPTION</h2>
<p>This is a class returning a single File::Find::Object result as returned by its <b>next_obj()</b> method.</p> <h2>METHODS</h2> <h3>File::Find::Object::Result-&gt;new({%args});</h3>
<p>Initializes a new object from %args. For internal use.</p> <h3>$result-&gt;<b>base()</b></h3>
<p>Returns the base directory from which searching began.</p> <h3>$result-&gt;<b>path()</b></h3>
<p>Returns the full path of the result. As such &quot;$ffo-&gt;next_obj()-&gt;path()&quot; is equivalent to &quot;$ffo-&gt;next()&quot; .</p> <h3>$result-&gt;<b>is_dir()</b></h3>
<p>Returns true if the result refers to a directory.</p> <h3>$result-&gt;<b>is_file()</b></h3>
<p>Returns true if the result refers to a plain file (equivalent to the Perl &quot;-f&quot; operator).</p> <h3>$result-&gt;<b>is_link()</b></h3>
<p>Returns true if the result is a symbolic link.</p> <h3>$result-&gt;<b>dir_components()</b></h3>
<p>The components of the directory part of the path starting from <b>base()</b> (also the full path if the result is a directory) as an array reference.</p> <h3>$result-&gt;<b>basename()</b></h3>
<p>Returns the basename of the file (if it is a file and not a directory.) Otherwise - <b>undef()</b>.</p> <h3>$result-&gt;<b>full_components()</b></h3>
<p>Returns the full components of the result with the basename if it is a file.</p>
<p>Returns a single array reference.</p> <h3>$result-&gt;<b>stat_ret()</b></h3>
<p>The return value of &quot;stat&quot; in perlfunc for the result, placed inside an array reference. This is calculated by File::Find::Object and kept here for convenience and for internal use.</p> <h2>SEE ALSO</h2>
<p>File::Find::Object</p> <h2>LICENSE</h2>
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

---
title: "File::Remove(3)"
name: "file-remove"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-remove/"
description: "File::Remove – Remove files and directories"
---

<p>File::Remove – Remove files and directories</p> <h2>VERSION</h2>
<p>version 1.61</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::Remove 'remove';
    # removes (without recursion) several files
    remove( '*.c', '*.pl' );
    # removes (with recursion) several directories
    remove( \1, qw{directory1 directory2} );
    # removes (with recursion) several files and directories
    remove( \1, qw{file1 file2 directory1 *~} );
    # removes without globbing:
    remove( \1, {glob =&gt; 0}, '*');
    # trashes (with support for undeleting later) several files
    trash( '*~' );</code></pre><h2>DESCRIPTION</h2>
<p><b>File::Remove::remove</b> removes files and directories. It acts like <b>/bin/rm</b>, for the most part. Although &quot;unlink&quot; can be given a list of files, it will not remove directories; this module remedies that. It also accepts wildcards, * and ?, as arguments for filenames.</p>
<p><b>File::Remove::trash</b> accepts the same arguments as <b>remove</b>, with the addition of an optional, infrequently used &quot;other platforms&quot; hashref.</p> <h2>SUBROUTINES</h2> <h3>remove</h3>
<p>Removes files and directories. Directories are removed recursively like in <b>rm -rf</b> if the first argument is a reference to a scalar that evaluates to true. If the first argument is a reference to a scalar, then it is used as the value of the recursive flag. By default it's false so only pass \1 to it.</p>
<p>If the next argument is a hash reference then it is a key/values of options. Currently, there is one supported option of &quot;'glob' =&gt; 0&quot; which prevents globbing. E.g:</p>

<pre>    remove(\1, {glob =&gt; 0}, '*');
</pre>
<p>Will not remove files globbed by '*' and will only remove the file called asterisk if it exists.</p>
<p>In list context it returns a list of files/directories removed, in scalar context it returns the number of files/directories removed. The list/number should match what was passed in if everything went well.</p> <h3>rm</h3>
<p>Just calls <b>remove</b>. It's there for people who get tired of typing <b>remove</b>.</p> <h3>clear</h3>
<p>The &quot;clear&quot; function is a version of &quot;remove&quot; designed for use in test scripts. It takes a list of paths that it will both initially delete during the current test run, and then further flag for deletion at END-time as a convenience for the next test run.</p> <h3>trash</h3>
<p>Removes files and directories, with support for undeleting later. Accepts an optional &quot;other platforms&quot; hashref, passing the remaining arguments to <b>remove</b>.</p>
<dl> 
<dt>Win32</dt> 
<dd>Requires Win32::FileOp. <p>Installation not actually enforced on Win32 yet, since Win32::FileOp has badly failing dependencies at time of writing.</p> </dd> 
<dt>OS X</dt> 
<dd>Requires Mac::Glue.</dd> 
<dt>Other platforms</dt> 
<dd>The first argument to <b>trash()</b> must be a hashref with two keys, 'rmdir' and 'unlink', each referencing a coderef. The coderefs will be called with the filenames that are to be deleted.</dd>
</dl> <h3>expand</h3>
<p><b>DO NOT USE.</b> Kept for legacy.</p> <h3>undelete</h3>
<p><b>DO NOT USE.</b> Kept for legacy.</p> <h2>SUPPORT</h2>
<p>Bugs should always be submitted via the CPAN bug tracker</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=File-Remove&gt;</p>
<p>For other issues, contact the maintainer.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Taken over by Shlomi Fish (&lt;http://www.shlomifish.org/&gt;) while disclaiming all rights and placing his modifications under CC0/public-domain/MIT/any-other-licence.</p>
<p>Some parts copyright 2006 - 2012 Adam Kennedy.</p>
<p>Taken over by Adam Kennedy &lt;adamk@cpan.org&gt; to fix the &quot;deep readonly files&quot; bug, and do some package cleaning.</p>
<p>Some parts copyright 2004 - 2005 Richard Soderberg.</p>
<p>Taken over by Richard Soderberg &lt;perl@crystalflame.net&gt; to port it to File::Spec and add tests.</p>
<p>Original copyright: 1998 by Gabor Egressy, &lt;gabor@vmunix.com&gt;.</p>
<p>This program is free software; you can redistribute and/or modify it under the same terms as Perl itself.</p> <h2>SUPPORT</h2> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<ul> <li>MetaCPAN <p>A modern, open-source CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;https://metacpan.org/release/File-Remove&gt;</p> </li> <li>RT: CPAN's Bug Tracker <p>The RT ( Request Tracker ) website is the default bug/issue tracking system for CPAN.</p> <p>&lt;https://rt.cpan.org/Public/Dist/Display.html?Name=File-Remove&gt;</p> </li> <li>CPANTS <p>The CPANTS is a website that analyzes the Kwalitee ( code metrics ) of a distribution.</p> <p>&lt;http://cpants.cpanauthors.org/dist/File-Remove&gt;</p> </li> <li>CPAN Testers <p>The CPAN Testers is a network of smoke testers who run automated tests on uploaded CPAN distributions.</p> <p>&lt;http://www.cpantesters.org/distro/F/File-Remove&gt;</p> </li> <li>CPAN Testers Matrix <p>The CPAN Testers Matrix is a website that provides a visual overview of the test results for a distribution on various Perls/platforms.</p> <p>&lt;http://matrix.cpantesters.org/?dist=File-Remove&gt;</p> </li> <li>CPAN Testers Dependencies <p>The CPAN Testers Dependencies is a website that shows a chart of the test results of all dependencies for a distribution.</p> <p>&lt;http://deps.cpantesters.org/?module=File::Remove&gt;</p> </li>
</ul> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;bug-file-remove at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=File-Remove&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>The code is open to the world, and available for you to hack on. Please feel free to browse it and play with it, or whatever. If you want to contribute patches, please send me a diff or prod me to pull from your repository :)</p>
<p>&lt;https://github.com/shlomif/File-Remove&gt;</p>

<pre>  git clone git://github.com/shlomif/File-Remove.git
</pre> <h2>AUTHOR</h2>
<p>Shlomi Fish &lt;shlomif@cpan.org&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=File-Remove&gt; or by email to bug-file-remove@rt.cpan.org &lt;mailto:bug-file-remove@rt.cpan.org&gt;.</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 1998 by Gabor Egressy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

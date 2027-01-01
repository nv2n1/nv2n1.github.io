---
title: "File::TreeCreate(3)"
name: "file-treecreate"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-treecreate/"
description: "File::TreeCreate – recursively create a directory tree."
---

<p>File::TreeCreate – recursively create a directory tree.</p> <h2>VERSION</h2>
<p>version 0.0.1</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::TreeCreate ();
    my $t = File::TreeCreate-&gt;new();
    my $tree = {
        'name' =&gt; "tree-create--tree-test-1/",
        'subs' =&gt; [
            {
                'name'     =&gt; "b.doc",
                'contents' =&gt; "This file was spotted in the wild.",
            },
            {
                'name' =&gt; "a/",
            },
            {
                'name' =&gt; "foo/",
                'subs' =&gt; [
                    {
                        'name' =&gt; "yet/",
                    },
                ],
            },
        ],
    };
    $t-&gt;create_tree( "./t/sample-data/", $tree );
    # TEST
    is_deeply(
        $t-&gt;ls("./t/sample-data/tree-create--tree-test-1"),
        [ "a", "b.doc", "foo" ],
        "Testing the contents of the root tree"
    );</code></pre><h2>DESCRIPTION</h2>
<p>This module was extracted from several near-identical copies used in the tests of some of my CPAN distributions.</p> <h2>METHODS</h2> <h3>$obj-&gt;cat($path)</h3>
<p>Slurp the file.</p> <h3>$obj-&gt;create_tree($unix_init_path, $tree)</h3>
<p>create the tree.</p> <h3>$obj-&gt;exist($path)</h3>
<p>Does the path exist</p> <h3>$obj-&gt;get_path($path)</h3>
<p>Canonicalize the path from UNIX-like.</p> <h3>$obj-&gt;is_dir($path)</h3>
<p>is the path a directory.</p> <h3>$obj-&gt;is_file($path)</h3>
<p>is the path a file.</p> <h3>$obj-&gt;ls($dir_path)</h3>
<p>list files in a directory</p> <h3>my $obj = File::TreeCreate-&gt;<b>new()</b></h3>
<p>Instantiates a new object.</p> <h2>SUPPORT</h2> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<ul> <li>MetaCPAN <p>A modern, open-source CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;https://metacpan.org/release/File-TreeCreate&gt;</p> </li> <li>RT: CPAN's Bug Tracker <p>The RT ( Request Tracker ) website is the default bug/issue tracking system for CPAN.</p> <p>&lt;https://rt.cpan.org/Public/Dist/Display.html?Name=File-TreeCreate&gt;</p> </li> <li>CPANTS <p>The CPANTS is a website that analyzes the Kwalitee ( code metrics ) of a distribution.</p> <p>&lt;http://cpants.cpanauthors.org/dist/File-TreeCreate&gt;</p> </li> <li>CPAN Testers <p>The CPAN Testers is a network of smoke testers who run automated tests on uploaded CPAN distributions.</p> <p>&lt;http://www.cpantesters.org/distro/F/File-TreeCreate&gt;</p> </li> <li>CPAN Testers Matrix <p>The CPAN Testers Matrix is a website that provides a visual overview of the test results for a distribution on various Perls/platforms.</p> <p>&lt;http://matrix.cpantesters.org/?dist=File-TreeCreate&gt;</p> </li> <li>CPAN Testers Dependencies <p>The CPAN Testers Dependencies is a website that shows a chart of the test results of all dependencies for a distribution.</p> <p>&lt;http://deps.cpantesters.org/?module=File::TreeCreate&gt;</p> </li>
</ul> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;bug-file-treecreate at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=File-TreeCreate&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>The code is open to the world, and available for you to hack on. Please feel free to browse it and play with it, or whatever. If you want to contribute patches, please send me a diff or prod me to pull from your repository :)</p>
<p>&lt;https://github.com/shlomif/perl-File-TreeCreate&gt;</p>

<pre>  git clone git://github.com/shlomif/perl-File-TreeCreate.git
</pre> <h2>AUTHOR</h2>
<p>Shlomi Fish &lt;shlomif@cpan.org&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/shlomif/perl-File-TreeCreate/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2021 by Shlomi Fish.</p>
<p>This is free software, licensed under:</p>

<pre>  The MIT (X11) License
</pre>

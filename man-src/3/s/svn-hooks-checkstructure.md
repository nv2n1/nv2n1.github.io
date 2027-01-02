---
title: "SVN::Hooks::CheckStructure(3)"
name: "svn-hooks-checkstructure"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-hooks-checkstructure/"
description: "SVN::Hooks::CheckStructure – Check the structure of a repository."
---

<p>SVN::Hooks::CheckStructure – Check the structure of a repository.</p> <h2>VERSION</h2>
<p>version 1.36</p> <h2>SYNOPSIS</h2>
<p>This SVN::Hooks plugin checks if the files and directories added to the repository are allowed by its structure definition. If they don't, the commit is aborted.</p><p>It's active in the "pre-commit" hook.</p><p>It's configured by the following directive.</p><h3>CHECK_STRUCTURE(STRUCT_DEF)</h3><p>This directive enables the checking, causing the commit to abort if it doesn't comply.</p><p>The STRUCT_DEF argument specify the repository strucure with a recursive data structure consisting of one of:</p><dl> 
<dt>ARRAY REF</dt> 
<dd>An array ref specifies the contents of a directory. The referenced array must contain a pair number of elements. Each pair consists of a NAME_DEF and a STRUCT_DEF. The NAME_DEF specifies the name of the component contained in the directory and the STRUCT_DEF specifies recursively what it must be. <p>The NAME_DEF specifies a name in one of these ways:</p> </dd>
</dl><dl> 
<dt>STRING</dt> 
<dd>A string specifies a name directly.</dd> 
<dt>REGEXP</dt> 
<dd>A regexp specifies the class of names that match it.</dd> 
<dt>NUMBER</dt> 
<dd>A number may be used as an else-clause. A non-zero number means that any name not yet matched by the previous pair must conform to the associated STRUCT_DEF. <p>A zero means that no name will do and signals an error. In this case, if the STRUCT_DEF is a string it is used as a help message shown to the user.</p> </dd>
</dl><p>If no NAME_DEF matches the component being looked for, then it is a structure violation and the commit fails.</p><dl> 
<dt>STRING</dt> 
<dd>A string must be one of 'FILE' and 'DIR', specifying what the current component must be.</dd> 
<dt>NUMBER</dt> 
<dd>A non-zero number simply tells that whatever the current component is is ok and finishes the check successfully. <p>A zero tells that whatever the current component is is a structure violation and aborts the commit.</p> </dd>
</dl><p>Now that we have this semi-formal definition off the way, let's try to understand it with some examples.</p><pre><code>        my $tag_rx    = qr/^[a-z]+-\d+\.\d+$/; # e.g. project-1.0
        my $branch_rx = qr/^[a-z]+-/;   # must start with letters and hifen
        my $project_struct = [
            'META.yml'    =&gt; 'FILE',
            'Makefile.PL' =&gt; 'FILE',
            ChangeLog     =&gt; 'FILE',
            LICENSE       =&gt; 'FILE',
            MANIFEST      =&gt; 'FILE',
            README        =&gt; 'FILE',
            t =&gt; [
                qr/\.t$/  =&gt; 'FILE',
            ],
            lib =&gt; 'DIR',
        ];
        CHECK_STRUCTURE(
            [
                trunk =&gt; $project_struct,
                branches =&gt; [
                    $branch_rx =&gt; $project_rx,
                ],
                tags =&gt; [
                    $tag_rx =&gt; $project_rx,
                ],
            ],
        );</code></pre><p>The structure's first level consists of the three usual directories: "trunk", "tags", and "branches". Anything else in this level is denied.</p><p>Below the "trunk" we allow some usual files and two directories only: "lib" and "t". Below "trunk/t" we may allow only test files with the ".t" extension and below "lib" we allow anything.</p><p>We require that each branch and tag have the same structure as the "trunk", which is made easier by the use of the $project_struct variable. Moreover, we impose some restrictions on the names of the tags and the branches.</p><h2>EXPORT</h2> <h3>check_structure(STRUCT_DEF, PATH)</h3>
<p>SVN::Hooks::CheckStructure exports a function to allow for the verification of path structures outside the context of a Subversion hook. (It would probably be better to take this function to its own module and use that module here. We'll take care of that eventually.)</p>
<p>The function check_structure takes two arguments. The first is a STRUCT_DEF exactly the same as specified for the CHECK_STRUCTURE directive above. The second is a PATH to a file which will be checked against the STRUCT_DEF.</p>
<p>The function returns true if the check succeeds and dies with a proper message otherwise.</p>
<p>The function is intended to check paths as they're shown by the 'svn ls' command, i.e., with no leading slashes and with a trailing slash to indicate directories. The leading slash is assumed if it's missing, but the trailing slash is needed to indicate directories.</p> <h2>AUTHOR</h2>
<p>Gustavo L. de M. Chaves &lt;gnustavo@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by CPqD &lt;www.cpqd.com.br&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

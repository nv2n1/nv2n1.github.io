---
title: "Pithub::Repos::Contents(3)"
name: "pithub-repos-contents"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-repos-contents/"
description: "Pithub::Repos::Contents – Github v3 Repo Contents API"
---

<p>Pithub::Repos::Contents – Github v3 Repo Contents API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>archive</h3>
<dl> 
<dt>•</dt> 
<dd>This method will return a 302 to a URL to download a tarball or zipball archive for a repository. <p>Note: For private repositories, these links are temporary and expire quickly.</p>  <pre>    GET /repos/:user/:repo/:archive_format/:ref
    </pre> <p>The &quot;ref&quot; parameter is optional and will default to &quot;master&quot;.</p> <p>Examples:</p>  <pre>    use Path::Tiny;
    my $c = Pithub::Repos::Contents-&gt;new(
        repo =&gt; 'Pithub',
        user =&gt; 'plu'
    );
    my $result = $c-&gt;archive( archive_format =&gt; 'tarball' );
    if ( $result-&gt;success ) {
        path('Pithub-master.tgz')-&gt;spew($result-&gt;raw_content);
    }
    $result = $c-&gt;archive( archive_format =&gt; 'tarball', ref =&gt; 'other_branch' );
    if ( $result-&gt;success ) {
        path('Pithub-other_branch.tgz')-&gt;spew($result-&gt;raw_content);
    }
    </pre> </dd>
</dl> <h3>get</h3>
<dl> 
<dt>•</dt> 
<dd>This method returns the contents of any file or directory in a repository.  <pre>    GET /repos/:user/:repo/contents/:path
    </pre> <p>Optional Parameters:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>ref</b>: Optional string - The String name of the Commit/Branch/Tag. Defaults to &quot;master&quot;.</dd>
</dl> <p>Examples:</p>

<pre>    my $c = Pithub::Repos::Contents-&gt;new(
        repo =&gt; 'Pithub',
        user =&gt; 'plu'
    );
    # List all files/directories in the repo root
    my $result = $c-&gt;get;
    if ( $result-&gt;success ) {
        say $_-&gt;{name} for @{ $result-&gt;content };
    }
    # Get the Pithub.pm file
    $result = $c-&gt;get( path =&gt; 'lib/Pithub.pm' );
    print Dumper $result-&gt;content if $result-&gt;success;
</pre> <h3>readme</h3>
<dl> 
<dt>•</dt> 
<dd>This method returns the preferred README for a repository.  <pre>    GET /repos/:user/:repo/readme
    </pre> <p>Optional Parameters:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>ref</b>: Optional string - The String name of the Commit/Branch/Tag. Defaults to &quot;master&quot;.</dd>
</dl> <p>Examples:</p>

<pre>    my $c = Pithub::Repos::Contents-&gt;new(
        repo =&gt; 'dotfiles',
        user =&gt; 'plu'
    );
    my $result = $c-&gt;readme;
    if ( $result-&gt;success ) {
        print Dumper $result-&gt;content;
    }
    # Get the readme of branch 'other_branch'
    $result = $c-&gt;readme( params =&gt; { ref =&gt; 'other_branch' } );
    print Dumper $result-&gt;content if $result-&gt;success;
</pre> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

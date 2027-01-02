---
title: "Pithub::Repos::Releases::Assets(3)"
name: "pithub-repos-releases-assets"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-repos-releases-assets/"
description: "Pithub::Repos::Releases::Assets – Github v3 Repo Releases Assets API"
---

<p>Pithub::Repos::Releases::Assets – Github v3 Repo Releases Assets API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>create</h3>
<dl> 
<dt>•</dt> 
<dd>Upload a release asset.  <pre>    POST https://uploads.github.com/repos/:owner/:repo/releases/:id/assets?name=foo.zip
    </pre> <p>Examples:</p>  <pre>    my $a = Pithub::Repos::Releases::Assets-&gt;new;
    my $result = $a-&gt;create(
        repo         =&gt; 'graylog2-server',
        user         =&gt; 'Graylog2',
        release_id   =&gt; 81148,
        name         =&gt; 'Some Asset',
        data         =&gt; 'the asset data',
        content_type =&gt; 'text/plain',
    );
    </pre> </dd>
</dl> <h3>delete</h3>
<dl> 
<dt>•</dt> 
<dd>Delete a release asset.  <pre>    DELETE /repos/:owner/:repo/releases/assets/:id
    </pre> <p>Examples:</p>  <pre>    my $a = Pithub::Repos::Releases::Assets-&gt;new;
    my $result = $a-&gt;delete(
        repo     =&gt; 'graylog2-server',
        user     =&gt; 'Graylog2',
        asset_id =&gt; 81148,
    );
    </pre> </dd>
</dl> <h3>get</h3>
<dl> 
<dt>•</dt> 
<dd>Get a single release asset.  <pre>    GET /repos/:owner/:repo/releases/assets/:id
    </pre> <p>Examples:</p>  <pre>    my $a = Pithub::Repos::Releases::Assets-&gt;new;
    my $result = $a-&gt;get(
        repo     =&gt; 'graylog2-server',
        user     =&gt; 'Graylog2',
        asset_id =&gt; 81148,
    );
    </pre> </dd>
</dl> <h3>list</h3>
<dl> 
<dt>•</dt> 
<dd>List assets for a release.  <pre>    GET /repos/:owner/:repo/releases/:id/assets
    </pre> <p>Examples:</p>  <pre>    my $a = Pithub::Repos::Releases::Assets-&gt;new;
    my $result = $a-&gt;list(
        repo       =&gt; 'graylog2-server',
        user       =&gt; 'Graylog2',
        release_id =&gt; 198110,
    );
    </pre> </dd>
</dl> <h3>update</h3>
<dl> 
<dt>•</dt> 
<dd>Edit a release asset.  <pre>    PATCH /repos/:owner/:repo/releases/assets/:id
    </pre> <p>Examples:</p>  <pre>    my $a = Pithub::Repos::Releases::Assets-&gt;new;
    my $result = $a-&gt;update(
        repo     =&gt; 'graylog2-server',
        user     =&gt; 'Graylog2',
        asset_id =&gt; 81148,
        data     =&gt; {
            name  =&gt; 'Some Name',
            label =&gt; 'Some Label',
        }
    );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

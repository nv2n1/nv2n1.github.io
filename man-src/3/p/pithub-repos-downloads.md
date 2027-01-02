---
title: "Pithub::Repos::Downloads(3)"
name: "pithub-repos-downloads"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-repos-downloads/"
description: "Pithub::Repos::Downloads – Github v3 Repo Downloads API"
---

<p>Pithub::Repos::Downloads – Github v3 Repo Downloads API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>create</h3>
<dl> 
<dt>•</dt> 
<dd>Creating a new download is a two step process. You must first create a new download resource using this call here. After that you take the return Pithub::Result object and call &quot;upload&quot; to upload the file to Amazon S3.  <pre>    POST /repos/:user/:repo/downloads
    </pre> <p>Examples:</p>  <pre>    my $d = Pithub::Repos::Downloads-&gt;new;
    my $result = $d-&gt;create(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
        data =&gt; {
            name         =&gt; 'new_file.jpg',
            size         =&gt; 114034,
            description  =&gt; 'Latest release',
            content_type =&gt; 'text/plain',
        },
    );
    $d-&gt;upload(
        result =&gt; $result,
        file   =&gt; '/path/to/file',
    );
    </pre> </dd>
</dl> <h3>delete</h3>
<dl> 
<dt>•</dt> 
<dd>Delete a download  <pre>    DELETE /repos/:user/:repo/downloads/:id
    </pre> <p>Examples:</p>  <pre>    my $d = Pithub::Repos::Downloads-&gt;new;
    my $result = $d-&gt;delete(
        user        =&gt; 'plu',
        repo        =&gt; 'Pithub',
        download_id =&gt; 1,
    );
    </pre> </dd>
</dl> <h3>get</h3>
<dl> 
<dt>•</dt> 
<dd>Get a single download  <pre>    GET /repos/:user/:repo/downloads/:id
    </pre> <p>Examples:</p>  <pre>    my $d = Pithub::Repos::Downloads-&gt;new;
    my $result = $d-&gt;get(
        user        =&gt; 'plu',
        repo        =&gt; 'Pithub',
        download_id =&gt; 1,
    );
    </pre> </dd>
</dl> <h3>list</h3>
<dl> 
<dt>•</dt> 
<dd>List downloads for a repository  <pre>    GET /repos/:user/:repo/downloads
    </pre> <p>Examples:</p>  <pre>    my $d = Pithub::Repos::Downloads-&gt;new;
    my $result = $d-&gt;list(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
    );
    </pre> </dd>
</dl> <h3>upload</h3>
<dl> 
<dt>•</dt> 
<dd>Upload a file to Amazon S3. See also: &quot;create&quot;. This will use the &quot;ua&quot; attribute's &quot;request&quot; method to do a POST request to Amazon S3. It requires the Pithub::Result object of a &quot;create&quot; call to get the necessary data for S3 API call. This method returns an HTTP::Response object directly, not a Pithub::Result object (like all other methods do)! If the upload was successful the status will be 201.</dd>
</dl> <h2>NOTE</h2>
<p>Github says: The Downloads API (described below) was deprecated on December 11, 2012. It will be removed at a future date. We recommend using Pithub::Repos::Releases instead.</p> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

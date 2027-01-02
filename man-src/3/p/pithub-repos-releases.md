---
title: "Pithub::Repos::Releases(3)"
name: "pithub-repos-releases"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-repos-releases/"
description: "Pithub::Repos::Releases – Github v3 Repo Releases API"
---

<p>Pithub::Repos::Releases – Github v3 Repo Releases API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>assets</h3>
<p>Provides access to Pithub::Repos::Releases::Assets.</p> <h3>list</h3>
<dl> 
<dt>•</dt> 
<dd>List releases for a repository.  <pre>    GET /repos/:owner/:repo/releases
    </pre> <p>Examples:</p>  <pre>    my $r = Pithub::Repos::Releases-&gt;new;
    my $result = $r-&gt;get(
        repo =&gt; 'Pithub',
        user =&gt; 'plu',
    );
    </pre> </dd>
</dl> <h3>get</h3>
<dl> 
<dt>•</dt> 
<dd>Get a single release.  <pre>    GET /repos/:owner/:repo/releases/:id
    </pre> <p>Examples:</p>  <pre>    my $r = Pithub::Repos::Releases-&gt;new;
    my $result = $r-&gt;get(
        repo       =&gt; 'Pithub',
        user       =&gt; 'plu',
        release_id =&gt; 1,
    );
    </pre> </dd>
</dl> <h3>create</h3>
<dl> 
<dt>•</dt> 
<dd>Create a release.  <pre>    POST /repos/:user/:repo/releases
    </pre> <p>Examples:</p>  <pre>    my $r = Pithub::Repos::Releases-&gt;new;
    my $result = $r-&gt;create(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
        data =&gt; {
            tag_name         =&gt; 'v1.0.0',
            target_commitish =&gt; 'master',
            name             =&gt; 'v1.0.0',
            body             =&gt; 'Description of the release',
            draft            =&gt; JSON::MaybeXS::false(),           # or alternative below
            prerelease       =&gt; JSON::MaybeXS::false(),           # or alternative below
            generate_release_notes =&gt; JSON::MaybeXS::false(),     # or alternative below
        }
    );
    </pre> <p>Booleans:</p> <p>Several of the attributes <b>require</b> boolean values in the request that is sent to GitHub. Zero (0) and one (1) are integers and will not be encoded correctly in the JSON encoded request.</p> <p>There are numerous options for your call to Pithub::Repos::Releases-&gt;create.</p> </dd>
</dl> <dl> 
<dt>JSON::MaybeXS</dt> 
<dd>Add the following to your code before the call to Pithub::Repos::Releases-&gt;create.  <pre>    require JSON::MaybeXS;
    </pre> <p>Then use the following values for the booleans:</p>  <pre>    JSON::MaybeXS::true()
    JSON::MaybeXS::false()
    </pre> </dd> 
<dt>Cpanel::JSON::XS</dt> 
<dd>Add the following to your code before the call to Pithub::Repos::Releases-&gt;create.  <pre>    require Cpanel::JSON::XS;
    </pre> <p>Then use the following values for the booleans:</p>  <pre>    Cpanel::JSON::XS::true
    Cpanel::JSON::XS::false
    </pre> </dd> 
<dt>JSON::PP</dt> 
<dd>Add the following to your code before the call to Pithub::Repos::Releases-&gt;create.  <pre>    require JSON::PP;
    </pre> <p>Then use the following values for the booleans:</p>  <pre>    $JSON::PP::true
    $JSON::PP::false
    </pre> </dd>
</dl>  <h3>update</h3>
<dl> 
<dt>•</dt> 
<dd>Edit a release.  <pre>    PATCH /repos/:user/:repo/releases/:id
    </pre> <p>Examples:</p>  <pre>    my $r = Pithub::Repos::Releases-&gt;new;
    my $result = $r-&gt;update(
        user       =&gt; 'plu',
        repo       =&gt; 'Pithub',
        release_id =&gt; 1,
        data       =&gt; {
            tag_name         =&gt; 'v1.0.0',
            target_commitish =&gt; 'master',
            name             =&gt; 'v1.0.0',
            body             =&gt; 'Description of the release',
            draft            =&gt; 0,
            prerelease       =&gt; 0,
        }
    );
    </pre> </dd>
</dl> <h3>delete</h3>
<dl> 
<dt>•</dt> 
<dd>Delete a release.  <pre>    DELETE /repos/:user/:repo/releases:id
    </pre> <p>Examples:</p>  <pre>    my $r = Pithub::Repos::Releases-&gt;new;
    my $result = $r-&gt;delete(
        user       =&gt; 'plu',
        repo       =&gt; 'Pithub',
        release_id =&gt; 1,
    );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

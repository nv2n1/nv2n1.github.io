---
title: "Pithub::GitData::Tags(3)"
name: "pithub-gitdata-tags"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-gitdata-tags/"
description: "Pithub::GitData::Tags – Github v3 Git Data Tags API"
---

<p>Pithub::GitData::Tags – Github v3 Git Data Tags API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>DESCRIPTION</h2>
<p>This tags api only deals with tag objects - so only annotated tags, not lightweight tags.</p> <h2>METHODS</h2> <h3>create</h3>
<dl> 
<dt>•</dt> 
<dd>Create a Tag <p>Note that creating a tag object does not create the reference that makes a tag in Git. If you want to create an annotated tag in Git, you have to do this call to create the tag object, and then create the &quot;refs/tags/[tag]&quot; reference. If you want to create a lightweight tag, you simply have to create the reference - this call would be unnecessary.</p>  <pre>    POST /repos/:user/:repo/git/tags
    </pre> <p>Parameters:</p> </dd>
</dl> <ul> <li><b>user</b>: mandatory string</li> <li><b>repo</b>: mandatory string</li> <li><b>data</b>: mandatory hashref, having following keys:</li>
</ul> <ul> <li><b>tag</b>: mandatory string of the tag</li> <li><b>message</b>: mandatory string of the tag message</li> <li><b>object</b>: mandatory string of the SHA of the git object this is tagging</li> <li><b>type</b>: mandatory string of the type of the object we're tagging. Normally this is a &quot;commit&quot; but it can also be a &quot;tree&quot; or a &quot;blob&quot;.</li> <li><b>tagger</b>: mandatory hashref, having following keys:</li>
</ul> <ul> <li><b>name</b>: string of the name of the author of the tag</li> <li><b>email</b>: string of the email of the author of the tag</li> <li><b>date</b>: timestamp of when this commit was tagged</li>
</ul>   <p>Examples:</p>

<pre>    my $t = Pithub::GitData::Tags-&gt;new;
    my $result = $t-&gt;create(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
        data =&gt; {
            tagger =&gt; {
                date  =&gt; '2011-06-17T14:53:35-07:00',
                email =&gt; 'schacon@gmail.com',
                name  =&gt; 'Scott Chacon',
            },
            message =&gt; 'initial version',
            object  =&gt; 'c3d0be41ecbe669545ee3e94d31ed9a4bc91ee3c',
            tag     =&gt; 'v0.0.1',
            type    =&gt; 'commit',
        }
    );
</pre>
<p>Response: <b>Status: 201 Created</b></p>

<pre>    {
        &quot;tag&quot;: &quot;v0.0.1&quot;,
        &quot;sha&quot;: &quot;940bd336248efae0f9ee5bc7b2d5c985887b16ac&quot;,
        &quot;url&quot;: &quot;https://api.github.com/repos/octocat/Hello-World/git/tags/940bd336248efae0f9ee5bc7b2d5c985887b16ac&quot;,
        &quot;message&quot;: &quot;initial version\n&quot;,
        &quot;tagger&quot;: {
            &quot;name&quot;: &quot;Scott Chacon&quot;,
            &quot;email&quot;: &quot;schacon@gmail.com&quot;,
            &quot;date&quot;: &quot;2011-06-17T14:53:35-07:00&quot;
        },
        &quot;object&quot;: {
            &quot;type&quot;: &quot;commit&quot;,
            &quot;sha&quot;: &quot;c3d0be41ecbe669545ee3e94d31ed9a4bc91ee3c&quot;,
            &quot;url&quot;: &quot;https://api.github.com/repos/octocat/Hello-World/git/commits/c3d0be41ecbe669545ee3e94d31ed9a4bc91ee3c&quot;
        }
    }
</pre> <h3>get</h3>
<dl> 
<dt>•</dt> 
<dd>Get a Tag  <pre>    GET /repos/:user/:repo/git/tags/:sha
    </pre> <p>Parameters:</p> </dd>
</dl> <ul> <li><b>user</b>: mandatory string</li> <li><b>repo</b>: mandatory string</li> <li><b>sha</b>: mandatory string</li>
</ul> <p>Examples:</p>

<pre>    my $t = Pithub::GitData::Tags-&gt;new;
    my $result = $t-&gt;get(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
        sha  =&gt; 'df21b2660fb6',
    );
</pre>
<p>Response: <b>Status: 200 OK</b></p>

<pre>    {
        &quot;tag&quot;: &quot;v0.0.1&quot;,
        &quot;sha&quot;: &quot;940bd336248efae0f9ee5bc7b2d5c985887b16ac&quot;,
        &quot;url&quot;: &quot;https://api.github.com/repos/octocat/Hello-World/git/tags/940bd336248efae0f9ee5bc7b2d5c985887b16ac&quot;,
        &quot;message&quot;: &quot;initial version\n&quot;,
        &quot;tagger&quot;: {
            &quot;name&quot;: &quot;Scott Chacon&quot;,
            &quot;email&quot;: &quot;schacon@gmail.com&quot;,
            &quot;date&quot;: &quot;2011-06-17T14:53:35-07:00&quot;
        },
        &quot;object&quot;: {
            &quot;type&quot;: &quot;commit&quot;,
            &quot;sha&quot;: &quot;c3d0be41ecbe669545ee3e94d31ed9a4bc91ee3c&quot;,
            &quot;url&quot;: &quot;https://api.github.com/repos/octocat/Hello-World/git/commits/c3d0be41ecbe669545ee3e94d31ed9a4bc91ee3c&quot;
        }
    }
</pre> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

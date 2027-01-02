---
title: "Pithub::Gists::Comments(3)"
name: "pithub-gists-comments"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-gists-comments/"
description: "Pithub::Gists::Comments – Github v3 Gist Comments API"
---

<p>Pithub::Gists::Comments – Github v3 Gist Comments API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>create</h3>
<dl> 
<dt>•</dt> 
<dd>Create a comment  <pre>    POST /gists/:gist_id/comments
    </pre> <p>Parameters:</p> </dd>
</dl> <ul> <li><b>gist_id</b>: mandatory string</li> <li><b>data</b>: mandatory hashref, having following keys:</li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>body</b>: mandatory string</dd>
</dl>  <p>Examples:</p>

<pre>    my $c = Pithub::Gists::Comments-&gt;new;
    my $result = $c-&gt;create(
        gist_id =&gt; 'c0ff33',
        data    =&gt; { body =&gt; 'Just commenting for the sake of commenting' },
    );
</pre>
<p>Response: <b>Status: 201 Created</b></p>

<pre>    {
        &quot;id&quot;: 1,
        &quot;url&quot;: &quot;https://api.github.com/gists/c0ff33/comments/1&quot;,
        &quot;body&quot;: &quot;Just commenting for the sake of commenting&quot;,
        &quot;user&quot;: {
            &quot;login&quot;: &quot;octocat&quot;,
            &quot;id&quot;: 1,
            &quot;gravatar_url&quot;: &quot;https://github.com/images/error/octocat_happy.gif&quot;,
            &quot;url&quot;: &quot;https://api.github.com/users/octocat&quot;
        },
        &quot;created_at&quot;: &quot;2011-04-18T23:23:56Z&quot;
    }
</pre> <h3>delete</h3>
<dl> 
<dt>•</dt> 
<dd>Delete a comment  <pre>    DELETE /gists/:gist_id/comments/:id
    </pre> <p>Parameters:</p> </dd>
</dl> <ul> <li><b>gist_id</b>: mandatory string</li> <li><b>comment_id</b>: mandatory integer</li>
</ul> <p>Examples:</p>

<pre>    my $c = Pithub::Gists::Comments-&gt;new;
    my $result = $c-&gt;delete(
        gist_id    =&gt; 'c0ff33',
        comment_id =&gt; 1
    );
</pre>
<p>Response: <b>Status: 204 No Content</b></p> <h3>get</h3>
<dl> 
<dt>•</dt> 
<dd>Get a single comment  <pre>    GET /gists/:gist_id/comments/:id
    </pre> <p>Parameters:</p> </dd>
</dl> <ul> <li><b>gist_id</b>: mandatory string</li> <li><b>comment_id</b>: mandatory integer</li>
</ul> <p>Examples:</p>

<pre>    my $c = Pithub::Gists::Comments-&gt;new;
    my $result = $c-&gt;get(
        gist_id    =&gt; 'c0ff33',
        comment_id =&gt; 1
    );
</pre>
<p>Response: <b>Status: 200 OK</b></p>

<pre>    {
        &quot;id&quot;: 1,
        &quot;url&quot;: &quot;https://api.github.com/gists/c0ff33/comments/1&quot;,
        &quot;body&quot;: &quot;Just commenting for the sake of commenting&quot;,
        &quot;user&quot;: {
            &quot;login&quot;: &quot;octocat&quot;,
            &quot;id&quot;: 1,
            &quot;gravatar_url&quot;: &quot;https://github.com/images/error/octocat_happy.gif&quot;,
            &quot;url&quot;: &quot;https://api.github.com/users/octocat&quot;
        },
        &quot;created_at&quot;: &quot;2011-04-18T23:23:56Z&quot;
    }
</pre> <h3>list</h3>
<dl> 
<dt>•</dt> 
<dd>List comments on a gist  <pre>    GET /gists/:gist_id/comments
    </pre> <p>Parameters:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>gist_id</b>: mandatory string</dd>
</dl> <p>Examples:</p>

<pre>    my $c = Pithub::Gists::Comments-&gt;new;
    my $result = $c-&gt;list( gist_id =&gt; 1 );
</pre>
<p>Response: <b>Status: 200 OK</b></p>

<pre>    [
        {
            &quot;id&quot;: 1,
            &quot;url&quot;: &quot;https://api.github.com/gists/c0ff33/comments/1&quot;,
            &quot;body&quot;: &quot;Just commenting for the sake of commenting&quot;,
            &quot;user&quot;: {
                &quot;login&quot;: &quot;octocat&quot;,
                &quot;id&quot;: 1,
                &quot;gravatar_url&quot;: &quot;https://github.com/images/error/octocat_happy.gif&quot;,
                &quot;url&quot;: &quot;https://api.github.com/users/octocat&quot;
            },
            &quot;created_at&quot;: &quot;2011-04-18T23:23:56Z&quot;
        }
    ]
</pre> <h3>update</h3>
<dl> 
<dt>•</dt> 
<dd>Edit a comment  <pre>    PATCH /gists/:gist_id/comments/:id
    </pre> <p>Parameters:</p> </dd>
</dl> <ul> <li><b>gist_id</b>: mandatory string</li> <li><b>comment_id</b>: mandatory integer</li> <li><b>data</b>: mandatory hashref, having following keys:</li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>body</b>: mandatory string</dd>
</dl>  <p>Examples:</p>

<pre>    my $c = Pithub::Gists::Comments-&gt;new;
    my $result = $c-&gt;update(
        gist_id    =&gt; 'c0ff33',
        comment_id =&gt; 1,
        data       =&gt; { body =&gt; 'some comment' }
    );
</pre>
<p>Response: <b>Status: 200 OK</b></p>

<pre>    {
        &quot;id&quot;: 1,
        &quot;url&quot;: &quot;https://api.github.com/gists/c0ff33/comments/1&quot;,
        &quot;body&quot;: &quot;Just commenting for the sake of commenting&quot;,
        &quot;user&quot;: {
            &quot;login&quot;: &quot;octocat&quot;,
            &quot;id&quot;: 1,
            &quot;gravatar_url&quot;: &quot;https://github.com/images/error/octocat_happy.gif&quot;,
            &quot;url&quot;: &quot;https://api.github.com/users/octocat&quot;
        },
        &quot;created_at&quot;: &quot;2011-04-18T23:23:56Z&quot;
    }
</pre> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

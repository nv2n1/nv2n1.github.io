---
title: "Pithub::GitData::References(3)"
name: "pithub-gitdata-references"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-gitdata-references/"
description: "Pithub::GitData::References – Github v3 Git Data References API"
---

<p>Pithub::GitData::References – Github v3 Git Data References API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>create</h3>
<dl> 
<dt>•</dt> 
<dd>Create a Reference  <pre>    POST /repos/:user/:repo/git/refs
    </pre> <p>Parameters:</p> </dd>
</dl> <ul> <li><b>user</b>: mandatory string</li> <li><b>repo</b>: mandatory string</li> <li><b>data</b>: mandatory hashref, having following keys:</li>
</ul> <ul> <li><b>ref</b>: mandatory string of the name of the fully qualified reference (ie: refs/heads/master). If it doesn't start with 'refs' and have at least two slashes, it will be rejected.</li> <li><b>sha</b>: mandatory string of the SHA1 value to set this reference to.</li>
</ul>  <p>Examples:</p>

<pre>    my $r = Pithub::GitData::References-&gt;new;
    my $result = $r-&gt;create(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
        data =&gt; {
            ref =&gt; 'refs/heads/master',
            sha =&gt; '827efc6d56897b048c772eb4087f854f46256132' .
        }
    );
</pre> <h3>get</h3>
<dl> 
<dt>•</dt> 
<dd>Get a Reference  <pre>    GET /repos/:user/:repo/git/refs/:ref
    </pre> <p>Parameters:</p> </dd>
</dl> <ul> <li><b>user</b>: mandatory string</li> <li><b>repo</b>: mandatory string</li> <li><b>ref</b>: mandatory string <p>The key <b>ref</b> must be formatted as &quot;heads/branch&quot;, not just &quot;branch&quot;. For example, the call to get the data for a branch named &quot;sc/featureA&quot; would be: &quot;heads/sc/featureA&quot;</p> </li>
</ul> <p>Examples:</p>

<pre>    my $r = Pithub::GitData::References-&gt;new;
    my $result = $r-&gt;get(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
        ref  =&gt; 'heads/master'
    );
</pre>
<p>Response: <b>Status: 200 OK</b></p>

<pre>    {
        &quot;ref&quot;: &quot;refs/heads/sc/featureA&quot;,
        &quot;url&quot;: &quot;https://api.github.com/repos/octocat/Hello-World/git/refs/heads/sc/featureA&quot;,
        &quot;object&quot;: {
            &quot;type&quot;: &quot;commit&quot;,
            &quot;sha&quot;: &quot;aa218f56b14c9653891f9e74264a383fa43fefbd&quot;,
            &quot;url&quot;: &quot;https://api.github.com/repos/octocat/Hello-World/git/commits/aa218f56b14c9653891f9e74264a383fa43fefbd&quot;
        }
    }
</pre> <h3>list</h3>
<dl> 
<dt>•</dt> 
<dd>Get all References  <pre>    GET /repos/:user/:repo/git/refs
    </pre> <p>This will return an array of all the references on the system, including things like notes and stashes if they exist on the server. Anything in the namespace, not just heads and tags, though that would be the most common.</p> <p>Parameters:</p> </dd>
</dl> <ul> <li><b>user</b>: mandatory string</li> <li><b>repo</b>: mandatory string</li>
</ul> <p>Examples:</p>

<pre>    my $r = Pithub::GitData::References-&gt;new;
    my $result = $r-&gt;list(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
    );
</pre> <dl> 
<dt>•</dt> 
<dd>You can also request a sub-namespace. For example, to get all the tag references, you can call:  <pre>    GET /repos/:user/:repo/git/refs/tags
    </pre> <p>Parameters:</p> </dd>
</dl> <ul> <li><b>user</b>: mandatory string</li> <li><b>repo</b>: mandatory string</li> <li><b>ref</b>: mandatory string</li>
</ul> <p>Examples:</p>

<pre>    my $r = Pithub::GitData::References-&gt;new;
    my $result = $r-&gt;list(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
        ref  =&gt; 'tags',
    );
</pre>
<p>Response: <b>Status: 200 OK</b></p>

<pre>    [
        {
            &quot;object&quot;: {
                &quot;type&quot;: &quot;commit&quot;,
                &quot;sha&quot;: &quot;1c5230f42d6d3e376162591f223fc4130d671937&quot;,
                &quot;url&quot;: &quot;https://api.github.com/repos/plu/Pithub/git/commits/1c5230f42d6d3e376162591f223fc4130d671937&quot;
            },
            &quot;ref&quot;: &quot;refs/tags/v0.01000&quot;,
            &quot;url&quot;: &quot;https://api.github.com/repos/plu/Pithub/git/refs/tags/v0.01000&quot;
        },
        {
            &quot;object&quot;: {
                &quot;type&quot;: &quot;tag&quot;,
                &quot;sha&quot;: &quot;ef328a0679a992bd2c0ac537cf19d379f1c8d177&quot;,
                &quot;url&quot;: &quot;https://api.github.com/repos/plu/Pithub/git/tags/ef328a0679a992bd2c0ac537cf19d379f1c8d177&quot;
            },
            &quot;ref&quot;: &quot;refs/tags/v0.01001&quot;,
            &quot;url&quot;: &quot;https://api.github.com/repos/plu/Pithub/git/refs/tags/v0.01001&quot;
        }
    ]
</pre> <h3>update</h3>
<dl> 
<dt>•</dt> 
<dd>Update a Reference  <pre>    PATCH /repos/:user/:repo/git/refs/:ref
    </pre> <p>Parameters:</p> </dd>
</dl> <ul> <li><b>user</b>: mandatory string</li> <li><b>repo</b>: mandatory string</li> <li><b>ref</b>: mandatory string</li> <li><b>data</b>: mandatory hashref, having following keys:</li>
</ul> <ul> <li><b>sha</b>: mandatory string of the SHA1 value to set this reference to.</li> <li><b>force</b>: optional boolean indicating whether to force the update or to make sure the update is a fast-forward update. The default is &quot;false&quot; so leaving this out or setting it to &quot;false&quot; will make sure you're not overwriting work.</li>
</ul>  <p>Examples:</p>

<pre>    my $r = Pithub::GitData::References-&gt;new;
    my $result = $r-&gt;update(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
        ref  =&gt; 'tags/v1.0',
        data =&gt; {
            force =&gt; 1,
            sha   =&gt; 'aa218f56b14c9653891f9e74264a383fa43fefbd',
        }
    );
</pre>
<p>Response: <b>Status: 200 OK</b></p>

<pre>    [
        {
            &quot;ref&quot;: &quot;refs/heads/sc/featureA&quot;,
            &quot;url&quot;: &quot;https://api.github.com/repos/octocat/Hello-World/git/refs/heads/sc/featureA&quot;,
            &quot;object&quot;: {
                &quot;type&quot;: &quot;commit&quot;,
                &quot;sha&quot;: &quot;aa218f56b14c9653891f9e74264a383fa43fefbd&quot;,
                &quot;url&quot;: &quot;https://api.github.com/repos/octocat/Hello-World/git/commits/aa218f56b14c9653891f9e74264a383fa43fefbd&quot;
            }
        }
    ]
</pre> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

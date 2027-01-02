---
title: "Pithub::GitData::Blobs(3)"
name: "pithub-gitdata-blobs"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-gitdata-blobs/"
description: "Pithub::GitData::Blobs – Github v3 Git Data Blobs API"
---

<p>Pithub::GitData::Blobs – Github v3 Git Data Blobs API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>DESCRIPTION</h2>
<p>Since blobs can be any arbitrary binary data, the input and responses for the blob api takes an encoding parameter that can be either &quot;utf-8&quot; or &quot;base64&quot;. If your data cannot be losslessly sent as a UTF-8 string, you can base64 encode it.</p> <h2>METHODS</h2> <h3>create</h3>
<dl> 
<dt>•</dt> 
<dd>Create a Blob  <pre>    POST /repos/:user/:repo/git/blobs
    </pre> <p>Parameters:</p> </dd>
</dl> <ul> <li><b>user</b>: mandatory string</li> <li><b>repo</b>: mandatory string</li> <li><b>data</b>: mandatory hashref, having following keys:</li>
</ul> <ul> <li><b>content</b>: mandatory string</li> <li><b>encoding</b>: mandatory string, &quot;utf-8&quot; or &quot;base64&quot;</li>
</ul>  <p>Examples:</p>

<pre>    my $b = Pithub::GitData::Blobs-&gt;new;
    my $result = $b-&gt;create(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
        data =&gt; {
            content  =&gt; 'Content of the blob',
            encoding =&gt; 'utf-8',
        }
    );
</pre>
<p>Response: <b>Status: 201 Created</b></p>

<pre>    {
        &quot;sha&quot;: &quot;3a0f86fb8db8eea7ccbb9a95f325ddbedfb25e15&quot;
    }
</pre> <h3>get</h3>
<dl> 
<dt>•</dt> 
<dd>Get a Blob  <pre>    GET /repos/:user/:repo/git/blobs/:sha
    </pre> <p>Parameters:</p> </dd>
</dl> <ul> <li><b>user</b>: mandatory string</li> <li><b>repo</b>: mandatory string</li> <li><b>sha</b>: mandatory string</li>
</ul> <p>Examples:</p>

<pre>    my $b = Pithub::GitData::Blobs-&gt;new;
    my $result = $b-&gt;get(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
        sha  =&gt; 'b7cdea6830e128bc16c2b75efd99842d971666e2',
    );
</pre>
<p>Response: <b>Status: 200 OK</b></p>

<pre>    {
        &quot;content&quot;: &quot;Content of the blob&quot;,
        &quot;encoding&quot;: &quot;utf-8&quot;
    }
</pre> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

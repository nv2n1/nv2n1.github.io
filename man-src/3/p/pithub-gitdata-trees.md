---
title: "Pithub::GitData::Trees(3)"
name: "pithub-gitdata-trees"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-gitdata-trees/"
description: "Pithub::GitData::Trees – Github v3 Git Data Trees API"
---

<p>Pithub::GitData::Trees – Github v3 Git Data Trees API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>create</h3>
<p>The tree creation API will take nested entries as well. If both a tree and a nested path modifying that tree are specified, it will overwrite the contents of that tree with the new path contents and write a new tree out.</p>
<dl> 
<dt>•</dt> 
<dd>Create a Tree  <pre>    POST /repos/:user/:repo/git/trees
    </pre> <p>Parameters:</p> </dd>
</dl> <ul> <li><b>user</b>: mandatory string</li> <li><b>repo</b>: mandatory string</li> <li><b>data</b>: mandatory hashref, having following keys:</li>
</ul> <ul> <li><b>base_tree</b>: optional String of the SHA1 of the tree you want to update with new data.</li> <li><b>tree</b>: mandatory arrayref of hashrefs, having following keys:</li>
</ul> <ul> <li><b>path</b>: mandatory string of the file referenced in the tree.</li> <li><b>mode</b>: mandatory string of the file mode - one of 100644 for file (blob), 100755 for executable (blob), 040000 for subdirectory (tree), 160000 for submodule (commit) or 120000 for a blob that specifies the path of a symlink.</li> <li><b>type</b>: mandatory string of &quot;blob&quot;, &quot;tree&quot;, &quot;commit&quot;.</li> <li><b>sha</b>: mandatory string of SHA1 checksum ID of the object in the tree.</li> <li><b>content</b>: String of content you want this file to have - GitHub will write this blob out and use that SHA for this entry. Use either this or &quot;tree.sha&quot;.</li>
</ul>   <p>Examples:</p>

<pre>    my $t = Pithub::GitData::Trees-&gt;new;
    my $result = $t-&gt;create(
        user =&gt; 'octocat',
        repo =&gt; 'Hello-World',
        data =&gt; {
            tree =&gt; [
                {
                    path =&gt; 'file.rb',
                    mode =&gt; '100644',
                    type =&gt; 'blob',
                    sha  =&gt; '7c258a9869f33c1e1e1f74fbb32f07c86cb5a75b',
                }
            ]
        }
    );
</pre>
<p>Response: <b>Status: 201 Created</b></p>

<pre>    {
        &quot;sha&quot;: &quot;cd8274d15fa3ae2ab983129fb037999f264ba9a7&quot;,
        &quot;url&quot;: &quot;https://api.github.com/repo/octocat/Hello-World/trees/cd8274d15fa3ae2ab983129fb037999f264ba9a7&quot;,
        &quot;tree&quot;: [
        {
            &quot;path&quot;: &quot;file.rb&quot;,
            &quot;mode&quot;: &quot;100644&quot;,
            &quot;type&quot;: &quot;blob&quot;,
            &quot;size&quot;: 132,
            &quot;sha&quot;: &quot;7c258a9869f33c1e1e1f74fbb32f07c86cb5a75b&quot;,
            &quot;url&quot;: &quot;https://api.github.com/octocat/Hello-World/git/blobs/7c258a9869f33c1e1e1f74fbb32f07c86cb5a75b&quot;
        }
        ]
    }
</pre> <h3>get</h3>
<dl> 
<dt>•</dt> 
<dd>Get a Tree  <pre>    GET /repos/:user/:repo/git/trees/:sha
    </pre> <p>Parameters:</p> </dd>
</dl> <ul> <li><b>user</b>: mandatory string</li> <li><b>repo</b>: mandatory string</li> <li><b>sha</b>: mandatory string</li> <li><b>recursive</b>: optional boolean</li>
</ul> <p>Examples:</p>

<pre>    my $t = Pithub::GitData::Trees-&gt;new;
    my $result = $t-&gt;get(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
        sha  =&gt; 'df21b2660fb6'
    );
</pre>
<p>Response: <b>Status: 200 OK</b></p>

<pre>    {
        &quot;sha&quot;: &quot;9fb037999f264ba9a7fc6274d15fa3ae2ab98312&quot;,
        &quot;url&quot;: &quot;https://api.github.com/repo/octocat/Hello-World/trees/9fb037999f264ba9a7fc6274d15fa3ae2ab98312&quot;,
        &quot;tree&quot;: [
        {
            &quot;path&quot;: &quot;file.rb&quot;,
            &quot;mode&quot;: &quot;100644&quot;,
            &quot;type&quot;: &quot;blob&quot;,
            &quot;size&quot;: 30,
            &quot;sha&quot;: &quot;44b4fc6d56897b048c772eb4087f854f46256132&quot;,
            &quot;url&quot;: &quot;https://api.github.com/octocat/Hello-World/git/blobs/44b4fc6d56897b048c772eb4087f854f46256132&quot;
        },
        {
            &quot;path&quot;: &quot;subdir&quot;,
            &quot;mode&quot;: &quot;040000&quot;,
            &quot;type&quot;: &quot;tree&quot;,
            &quot;sha&quot;: &quot;f484d249c660418515fb01c2b9662073663c242e&quot;,
            &quot;url&quot;: &quot;https://api.github.com/octocat/Hello-World/git/blobs/f484d249c660418515fb01c2b9662073663c242e&quot;
        },
        {
            &quot;path&quot;: &quot;exec_file&quot;,
            &quot;mode&quot;: &quot;100755&quot;,
            &quot;type&quot;: &quot;blob&quot;,
            &quot;size&quot;: 75,
            &quot;sha&quot;: &quot;45b983be36b73c0788dc9cbcb76cbb80fc7bb057&quot;,
            &quot;url&quot;: &quot;https://api.github.com/octocat/Hello-World/git/blobs/45b983be36b73c0788dc9cbcb76cbb80fc7bb057&quot;
        }
        ]
    }
</pre> <dl> 
<dt>•</dt> 
<dd>Get a Tree Recursively  <pre>    GET /repos/:user/:repo/git/trees/:sha?recursive=1
    </pre> <p>Parameters:</p> </dd>
</dl> <ul> <li><b>user</b>: mandatory string</li> <li><b>repo</b>: mandatory string</li> <li><b>sha</b>: mandatory string</li> <li><b>recursive</b>: optional boolean</li>
</ul> <p>Examples:</p>

<pre>    my $t = Pithub::GitData::Trees-&gt;new;
    my $result = $t-&gt;get(
        user      =&gt; 'plu',
        repo      =&gt; 'Pithub',
        sha       =&gt; 'df21b2660fb6',
        recursive =&gt; 1,
    );
</pre>
<p>Response: <b>Status: 200 OK</b></p>

<pre>    {
        &quot;sha&quot;: &quot;fc6274d15fa3ae2ab983129fb037999f264ba9a7&quot;,
        &quot;url&quot;: &quot;https://api.github.com/repo/octocat/Hello-World/trees/fc6274d15fa3ae2ab983129fb037999f264ba9a7&quot;,
        &quot;tree&quot;: [
        {
            &quot;path&quot;: &quot;subdir/file.txt&quot;,
            &quot;mode&quot;: &quot;100644&quot;,
            &quot;type&quot;: &quot;blob&quot;,
            &quot;size&quot;: 132,
            &quot;sha&quot;: &quot;7c258a9869f33c1e1e1f74fbb32f07c86cb5a75b&quot;,
            &quot;url&quot;: &quot;https://api.github.com/octocat/Hello-World/git/7c258a9869f33c1e1e1f74fbb32f07c86cb5a75b&quot;
        }
        ]
    }
</pre> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

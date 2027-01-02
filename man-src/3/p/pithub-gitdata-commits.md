---
title: "Pithub::GitData::Commits(3)"
name: "pithub-gitdata-commits"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-gitdata-commits/"
description: "Pithub::GitData::Commits – Github v3 Git Data Commits API"
---

<p>Pithub::GitData::Commits – Github v3 Git Data Commits API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>create</h3>
<dl> 
<dt>•</dt> 
<dd>Create a Commit  <pre>    POST /repos/:user/:repo/git/commits
    </pre> <p>Parameters:</p> </dd>
</dl> <ul> <li><b>user</b>: mandatory string</li> <li><b>repo</b>: mandatory string</li> <li><b>data</b>: mandatory hashref, having following keys:</li>
</ul> <ul> <li><b>message</b>: mandatory string, the commit message</li> <li><b>tree</b>: mandatory string, the SHA of the tree object this commit points to</li> <li><b>parents</b>: mandatory arrayref of the SHAs of the commits that were the parents of this commit. If omitted or empty, the commit will be written as a root commit. For a single parent, an array of one SHA should be provided, for a merge commit, an array of more than one should be provided points to.</li>
</ul> <p>Optional Parameters in the &quot;data&quot; hashref:</p>
<p>The committer section is optional and will be filled with the author data if omitted. If the author section is omitted, it will be filled in with the authenticated users information and the current date.</p>
<dl> 
<dt>•</dt> 
<dd><b>author</b>: hashref, having following keys:</dd>
</dl> <ul> <li><b>name</b>: string of the name of the author of the commit</li> <li><b>email</b>: string of the email of the author of the commit</li> <li><b>date</b>: timestamp of when this commit was authored</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd><b>committer</b>: hashref, having following keys:</dd>
</dl> <ul> <li><b>name</b>: string of the name of the committer of the commit</li> <li><b>email</b>: string of the email of the committer of the commit</li> <li><b>date</b>: timestamp of when this commit was committed</li>
</ul>   <p>Examples:</p>

<pre>    my $c = Pithub::GitData::Commits-&gt;new;
    my $result = $c-&gt;create(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
        data =&gt; {
            author =&gt; {
                date  =&gt; '2008-07-09T16:13:30+12:00',
                email =&gt; 'schacon@gmail.com',
                name  =&gt; 'Scott Chacon',
            },
            message =&gt; 'my commit message',
            parents =&gt; ['7d1b31e74ee336d15cbd21741bc88a537ed063a0'],
            tree    =&gt; '827efc6d56897b048c772eb4087f854f46256132',
        }
    );
</pre>
<p>Response: <b>Status: 201 Created</b></p>

<pre>    {
        &quot;sha&quot;: &quot;7638417db6d59f3c431d3e1f261cc637155684cd&quot;,
        &quot;url&quot;: &quot;https://api.github.com/repos/octocat/Hello-World/git/commits/7638417db6d59f3c431d3e1f261cc637155684cd&quot;,
        &quot;author&quot;: {
            &quot;date&quot;: &quot;2008-07-09T16:13:30+12:00&quot;,
            &quot;name&quot;: &quot;Scott Chacon&quot;,
            &quot;email&quot;: &quot;schacon@gmail.com&quot;
        },
        &quot;committer&quot;: {
            &quot;date&quot;: &quot;2008-07-09T16:13:30+12:00&quot;,
            &quot;name&quot;: &quot;Scott Chacon&quot;,
            &quot;email&quot;: &quot;schacon@gmail.com&quot;
        },
        &quot;message&quot;: &quot;my commit message&quot;,
        &quot;tree&quot;: {
            &quot;url&quot;: &quot;https://api.github.com/repos/octocat/Hello-World/git/trees/827efc6d56897b048c772eb4087f854f46256132&quot;,
            &quot;sha&quot;: &quot;827efc6d56897b048c772eb4087f854f46256132&quot;
        },
        &quot;parents&quot;: [
        {
            &quot;url&quot;: &quot;https://api.github.com/repos/octocat/Hello-World/git/commits/7d1b31e74ee336d15cbd21741bc88a537ed063a0&quot;,
            &quot;sha&quot;: &quot;7d1b31e74ee336d15cbd21741bc88a537ed063a0&quot;
        }
        ]
    }
</pre> <h3>get</h3>
<dl> 
<dt>•</dt> 
<dd>Get a Commit  <pre>    GET /repos/:user/:repo/git/commits/:sha
    </pre> <p>Parameters:</p> </dd>
</dl> <ul> <li><b>user</b>: mandatory string</li> <li><b>repo</b>: mandatory string</li> <li><b>sha</b>: mandatory string</li>
</ul> <p>Examples:</p>

<pre>    my $c = Pithub::GitData::Commits-&gt;new;
    my $result = $c-&gt;get(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
        sha  =&gt; 'b7cdea6830e128bc16c2b75efd99842d971666e2',
    );
</pre>
<p>Response: <b>Status: 200 OK</b></p>

<pre>    {
        &quot;sha&quot;: &quot;7638417db6d59f3c431d3e1f261cc637155684cd&quot;,
        &quot;url&quot;: &quot;https://api.github.com/repos/octocat/Hello-World/git/commits/7638417db6d59f3c431d3e1f261cc637155684cd&quot;,
        &quot;author&quot;: {
            &quot;date&quot;: &quot;2010-04-10T14:10:01-07:00&quot;,
            &quot;name&quot;: &quot;Scott Chacon&quot;,
            &quot;email&quot;: &quot;schacon@gmail.com&quot;
        },
        &quot;committer&quot;: {
            &quot;date&quot;: &quot;2010-04-10T14:10:01-07:00&quot;,
            &quot;name&quot;: &quot;Scott Chacon&quot;,
            &quot;email&quot;: &quot;schacon@gmail.com&quot;
        },
        &quot;message&quot;: &quot;added readme, because im a good github citizen\n&quot;,
        &quot;tree&quot;: {
            &quot;url&quot;: &quot;https://api.github.com/repos/octocat/Hello-World/git/trees/691272480426f78a0138979dd3ce63b77f706feb&quot;,
            &quot;sha&quot;: &quot;691272480426f78a0138979dd3ce63b77f706feb&quot;
        },
        &quot;parents&quot;: [
        {
            &quot;url&quot;: &quot;https://api.github.com/repos/octocat/Hello-World/git/commits/1acc419d4d6a9ce985db7be48c6349a0475975b5&quot;,
            &quot;sha&quot;: &quot;1acc419d4d6a9ce985db7be48c6349a0475975b5&quot;
        }
        ]
    }
</pre> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

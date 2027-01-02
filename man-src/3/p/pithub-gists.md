---
title: "Pithub::Gists(3)"
name: "pithub-gists"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-gists/"
description: "Pithub::Gists – Github v3 Gists API"
---

<p>Pithub::Gists – Github v3 Gists API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>comments</h3>
<p>Provides access to Pithub::Gists::Comments.</p> <h3>create</h3>
<dl> 
<dt>•</dt> 
<dd>Create a gist  <pre>    POST /gists
    </pre> <p>Parameters:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b>: mandatory hashref, having following keys:</dd>
</dl> <ul> <li><b>description</b>: optional string</li> <li><b>public</b>: mandatory boolean</li> <li><b>files</b>: mandatory hashref, please see examples section below</li>
</ul>  <p>Examples:</p>

<pre>    my $g = Pithub::Gists-&gt;new;
    my $result = $g-&gt;create(
        data =&gt; {
            description =&gt; 'the description for this gist',
            public      =&gt; 1,
            files       =&gt; { 'file1.txt' =&gt; { content =&gt; 'String file content' } }
        }
    );
    if ( $result-&gt;success ) {
        printf &quot;The new gist is available at %s\n&quot;, $result-&gt;content-&gt;{html_url};
    }
</pre>
<p>Response: <b>Status: 201 Created</b></p>

<pre>    {
        &quot;url&quot;: &quot;https://api.github.com/gists/1&quot;,
        &quot;id&quot;: &quot;1&quot;,
        &quot;description&quot;: &quot;description of gist&quot;,
        &quot;public&quot;: true,
        &quot;user&quot;: {
            &quot;login&quot;: &quot;octocat&quot;,
            &quot;id&quot;: 1,
            &quot;gravatar_url&quot;: &quot;https://github.com/images/error/octocat_happy.gif&quot;,
            &quot;url&quot;: &quot;https://api.github.com/users/octocat&quot;
        },
        &quot;files&quot;: {
            &quot;ring.erl&quot;: {
                &quot;size&quot;: 932,
                &quot;filename&quot;: &quot;ring.erl&quot;,
                &quot;raw_url&quot;: &quot;https://gist.github.com/raw/365370/8c4d2d43d178df44f4c03a7f2ac0ff512853564e/ring.erl&quot;,
                &quot;content&quot;: &quot;contents of gist&quot;
            }
        },
        &quot;comments&quot;: 0,
        &quot;git_pull_url&quot;: &quot;git://gist.github.com/1.git&quot;,
        &quot;git_push_url&quot;: &quot;git@gist.github.com:1.git&quot;,
        &quot;created_at&quot;: &quot;2010-04-14T02:15:15Z&quot;,
        &quot;forks&quot;: [
        {
            &quot;user&quot;: {
                &quot;login&quot;: &quot;octocat&quot;,
                &quot;id&quot;: 1,
                &quot;gravatar_url&quot;: &quot;https://github.com/images/error/octocat_happy.gif&quot;,
                &quot;url&quot;: &quot;https://api.github.com/users/octocat&quot;
            },
            &quot;url&quot;: &quot;https://api.github.com/gists/5&quot;,
            &quot;created_at&quot;: &quot;2011-04-14T16:00:49Z&quot;
        }
        ],
        &quot;history&quot;: [
        {
            &quot;url&quot;: &quot;https://api.github.com/gists/1/57a7f021a713b1c5a6a199b54cc514735d2d462f&quot;,
            &quot;version&quot;: &quot;57a7f021a713b1c5a6a199b54cc514735d2d462f&quot;,
            &quot;user&quot;: {
                &quot;login&quot;: &quot;octocat&quot;,
                &quot;id&quot;: 1,
                &quot;gravatar_url&quot;: &quot;https://github.com/images/error/octocat_happy.gif&quot;,
                &quot;url&quot;: &quot;https://api.github.com/users/octocat&quot;
            },
            &quot;change_status&quot;: {
                &quot;deletions&quot;: 0,
                &quot;additions&quot;: 180,
                &quot;total&quot;: 180
            },
            &quot;committed_at&quot;: &quot;2010-04-14T02:15:15Z&quot;
        }
        ]
    }
</pre> <h3>delete</h3>
<dl> 
<dt>•</dt> 
<dd>Delete a gist  <pre>    DELETE /gists/:id
    </pre> <p>Parameters:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>gist_id</b>: mandatory integer</dd>
</dl> <p>Examples:</p>

<pre>    my $g = Pithub::Gists-&gt;new;
    my $result = $g-&gt;delete( gist_id =&gt; 784612 );
    if ( $result-&gt;success ) {
        print &quot;The gist 784612 has been deleted\n&quot;;
    }
</pre>
<p>Response: <b>Status: 204 No Content</b></p> <h3>fork</h3>
<dl> 
<dt>•</dt> 
<dd>Fork a gist  <pre>    POST /gists/:id/forks
    </pre> <p>Parameters:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>gist_id</b>: mandatory integer</dd>
</dl> <p>Examples:</p>

<pre>    my $g = Pithub::Gists-&gt;new;
    my $result = $g-&gt;fork( gist_id =&gt; 784612 );
    if ( $result-&gt;success ) {
        printf &quot;The gist 784612 has been forked: %s\n&quot;, $result-&gt;content-&gt;{html_url};
    }
</pre>
<p>Response: <b>Status: 201 Created</b></p>

<pre>    {
        &quot;url&quot;: &quot;https://api.github.com/gists/1&quot;,
        &quot;id&quot;: &quot;1&quot;,
        &quot;description&quot;: &quot;description of gist&quot;,
        &quot;public&quot;: true,
        &quot;user&quot;: {
            &quot;login&quot;: &quot;octocat&quot;,
            &quot;id&quot;: 1,
            &quot;gravatar_url&quot;: &quot;https://github.com/images/error/octocat_happy.gif&quot;,
            &quot;url&quot;: &quot;https://api.github.com/users/octocat&quot;
        },
        &quot;files&quot;: {
            &quot;ring.erl&quot;: {
                &quot;size&quot;: 932,
                &quot;filename&quot;: &quot;ring.erl&quot;,
                &quot;raw_url&quot;: &quot;https://gist.github.com/raw/365370/8c4d2d43d178df44f4c03a7f2ac0ff512853564e/ring.erl&quot;,
                &quot;content&quot;: &quot;contents of gist&quot;
            }
        },
        &quot;comments&quot;: 0,
        &quot;git_pull_url&quot;: &quot;git://gist.github.com/1.git&quot;,
        &quot;git_push_url&quot;: &quot;git@gist.github.com:1.git&quot;,
        &quot;created_at&quot;: &quot;2010-04-14T02:15:15Z&quot;
    }
</pre> <h3>get</h3>
<dl> 
<dt>•</dt> 
<dd>Get a single gist  <pre>    GET /gists/:id
    </pre> <p>Parameters:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>gist_id</b>: mandatory integer</dd>
</dl> <p>Examples:</p>

<pre>    my $g = Pithub::Gists-&gt;new;
    my $result = $g-&gt;get( gist_id =&gt; 784612 );
    if ( $result-&gt;success ) {
        print $result-&gt;content-&gt;{html_url};
    }
</pre>
<p>Response: <b>Status: 200 OK</b></p>

<pre>    {
        &quot;url&quot;: &quot;https://api.github.com/gists/1&quot;,
        &quot;id&quot;: &quot;1&quot;,
        &quot;description&quot;: &quot;description of gist&quot;,
        &quot;public&quot;: true,
        &quot;user&quot;: {
            &quot;login&quot;: &quot;octocat&quot;,
            &quot;id&quot;: 1,
            &quot;gravatar_url&quot;: &quot;https://github.com/images/error/octocat_happy.gif&quot;,
            &quot;url&quot;: &quot;https://api.github.com/users/octocat&quot;
        },
        &quot;files&quot;: {
            &quot;ring.erl&quot;: {
                &quot;size&quot;: 932,
                &quot;filename&quot;: &quot;ring.erl&quot;,
                &quot;raw_url&quot;: &quot;https://gist.github.com/raw/365370/8c4d2d43d178df44f4c03a7f2ac0ff512853564e/ring.erl&quot;,
                &quot;content&quot;: &quot;contents of gist&quot;
            }
        },
        &quot;comments&quot;: 0,
        &quot;git_pull_url&quot;: &quot;git://gist.github.com/1.git&quot;,
        &quot;git_push_url&quot;: &quot;git@gist.github.com:1.git&quot;,
        &quot;created_at&quot;: &quot;2010-04-14T02:15:15Z&quot;,
        &quot;forks&quot;: [
        {
            &quot;user&quot;: {
                &quot;login&quot;: &quot;octocat&quot;,
                &quot;id&quot;: 1,
                &quot;gravatar_url&quot;: &quot;https://github.com/images/error/octocat_happy.gif&quot;,
                &quot;url&quot;: &quot;https://api.github.com/users/octocat&quot;
            },
            &quot;url&quot;: &quot;https://api.github.com/gists/5&quot;,
            &quot;created_at&quot;: &quot;2011-04-14T16:00:49Z&quot;
        }
        ],
        &quot;history&quot;: [
        {
            &quot;url&quot;: &quot;https://api.github.com/gists/1/57a7f021a713b1c5a6a199b54cc514735d2d462f&quot;,
            &quot;version&quot;: &quot;57a7f021a713b1c5a6a199b54cc514735d2d462f&quot;,
            &quot;user&quot;: {
                &quot;login&quot;: &quot;octocat&quot;,
                &quot;id&quot;: 1,
                &quot;gravatar_url&quot;: &quot;https://github.com/images/error/octocat_happy.gif&quot;,
                &quot;url&quot;: &quot;https://api.github.com/users/octocat&quot;
            },
            &quot;change_status&quot;: {
                &quot;deletions&quot;: 0,
                &quot;additions&quot;: 180,
                &quot;total&quot;: 180
            },
            &quot;committed_at&quot;: &quot;2010-04-14T02:15:15Z&quot;
        }
        ]
    }
</pre> <h3>is_starred</h3>
<dl> 
<dt>•</dt> 
<dd>Check if a gist is starred  <pre>    GET /gists/:id/star
    </pre> <p>Parameters:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>gist_id</b>: mandatory integer</dd>
</dl> <p>Examples:</p>

<pre>    my $g = Pithub::Gists-&gt;new;
    my $result = $g-&gt;is_starred( gist_id =&gt; 784612 );
</pre>
<p>Response: <b>Status: 204 No Content</b> / &quot;Status: 404 Not Found&quot;</p> <h3>list</h3>
<dl> 
<dt>•</dt> 
<dd>List a user's gists:  <pre>    GET /users/:user/gists
    </pre> <p>Parameters:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>user</b>: string</dd>
</dl> <p>Examples:</p>

<pre>    my $g = Pithub::Gists-&gt;new;
    my $result = $g-&gt;list( user =&gt; 'miyagawa' );
    if ( $result-&gt;success ) {
        while ( my $row = $result-&gt;next ) {
            printf &quot;%s =&gt; %s\n&quot;, $row-&gt;{html_url}, $row-&gt;{description} || 'no description';
        }
    }
</pre> <ul> <li>List the authenticated user's gists or if called anonymously, this will returns all public gists:  <pre>    GET /gists
    </pre> <p>Examples:</p>  <pre>    my $g = Pithub::Gists-&gt;new;
    my $result = $g-&gt;list;
    </pre> </li> <li>List all public gists:  <pre>    GET /gists/public
    </pre> <p>Parameters:</p> </li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>public</b>: boolean</dd>
</dl> <p>Examples:</p>

<pre>    my $g = Pithub::Gists-&gt;new;
    my $result = $g-&gt;list( public =&gt; 1 );
</pre> <dl> 
<dt>•</dt> 
<dd>List the authenticated user's starred gists:  <pre>    GET /gists/starred
    </pre> <p>Parameters:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>starred</b>: boolean</dd>
</dl> <p>Examples:</p>

<pre>    my $g = Pithub::Gists-&gt;new;
    my $result = $g-&gt;list( starred =&gt; 1 );
</pre>
<p>Response: <b>Status: 200 OK</b></p>

<pre>    [
        {
            &quot;url&quot;: &quot;https://api.github.com/gists/1&quot;,
            &quot;id&quot;: &quot;1&quot;,
            &quot;description&quot;: &quot;description of gist&quot;,
            &quot;public&quot;: true,
            &quot;user&quot;: {
                &quot;login&quot;: &quot;octocat&quot;,
                &quot;id&quot;: 1,
                &quot;gravatar_url&quot;: &quot;https://github.com/images/error/octocat_happy.gif&quot;,
                &quot;url&quot;: &quot;https://api.github.com/users/octocat&quot;
            },
            &quot;files&quot;: {
                &quot;ring.erl&quot;: {
                    &quot;size&quot;: 932,
                    &quot;filename&quot;: &quot;ring.erl&quot;,
                    &quot;raw_url&quot;: &quot;https://gist.github.com/raw/365370/8c4d2d43d178df44f4c03a7f2ac0ff512853564e/ring.erl&quot;,
                    &quot;content&quot;: &quot;contents of gist&quot;
                }
            },
            &quot;comments&quot;: 0,
            &quot;git_pull_url&quot;: &quot;git://gist.github.com/1.git&quot;,
            &quot;git_push_url&quot;: &quot;git@gist.github.com:1.git&quot;,
            &quot;created_at&quot;: &quot;2010-04-14T02:15:15Z&quot;
        }
    ]
</pre> <h3>star</h3>
<dl> 
<dt>•</dt> 
<dd>Star a gist  <pre>    PUT /gists/:id/star
    </pre> <p>Parameters:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>gist_id</b>: mandatory integer</dd>
</dl> <p>Examples:</p>

<pre>    my $g = Pithub::Gists-&gt;new;
    my $result = $g-&gt;star( gist_id =&gt; 784612 );
</pre>
<p>Response: <b>Status: 204 No Content</b></p> <h3>unstar</h3>
<dl> 
<dt>•</dt> 
<dd>Unstar a gist  <pre>    DELETE /gists/:id/star
    </pre> <p>Parameters:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>gist_id</b>: mandatory integer</dd>
</dl> <p>Examples:</p>

<pre>    my $g = Pithub::Gists-&gt;new;
    my $result = $g-&gt;unstar( gist_id =&gt; 784612 );
</pre>
<p>Response: <b>Status: 204 No Content</b></p> <h3>update</h3>
<dl> 
<dt>•</dt> 
<dd>Edit a gist  <pre>    PATCH /gists/:id
    </pre> <p>Parameters:</p> </dd>
</dl> <ul> <li><b>gist_id</b>: mandatory integer</li> <li><b>data</b>: mandatory hashref, having following keys:</li>
</ul> <ul> <li><b>description</b>: optional string</li> <li><b>public</b>: mandatory boolean</li> <li><b>files</b>: mandatory hashref, please see examples section below <p>NOTE: All files from the previous version of the gist are carried over by default if not included in the hash. Deletes can be performed by including the filename with a null hash.</p> </li>
</ul>  <p>Examples:</p>

<pre>    my $g      = Pithub::Gists-&gt;new;
    my $result = $g-&gt;update(
        gist_id =&gt; 784612,
        data    =&gt; {
            description =&gt; 'the description for this gist',
            files       =&gt; {
                'file1.txt'    =&gt; { content =&gt; 'updated file contents' },
                'old_name.txt' =&gt; {
                    filename =&gt; 'new_name.txt',
                    content  =&gt; 'modified contents'
                },
                'new_file.txt'         =&gt; { content =&gt; 'a new file' },
                'delete_this_file.txt' =&gt; undef
            }
        }
    );
</pre>
<p>Response: <b>Status: 200 OK</b></p>

<pre>    {
        &quot;url&quot;: &quot;https://api.github.com/gists/1&quot;,
        &quot;id&quot;: &quot;1&quot;,
        &quot;description&quot;: &quot;description of gist&quot;,
        &quot;public&quot;: true,
        &quot;user&quot;: {
            &quot;login&quot;: &quot;octocat&quot;,
            &quot;id&quot;: 1,
            &quot;gravatar_url&quot;: &quot;https://github.com/images/error/octocat_happy.gif&quot;,
            &quot;url&quot;: &quot;https://api.github.com/users/octocat&quot;
        },
        &quot;files&quot;: {
            &quot;ring.erl&quot;: {
                &quot;size&quot;: 932,
                &quot;filename&quot;: &quot;ring.erl&quot;,
                &quot;raw_url&quot;: &quot;https://gist.github.com/raw/365370/8c4d2d43d178df44f4c03a7f2ac0ff512853564e/ring.erl&quot;,
                &quot;content&quot;: &quot;contents of gist&quot;
            }
        },
        &quot;comments&quot;: 0,
        &quot;git_pull_url&quot;: &quot;git://gist.github.com/1.git&quot;,
        &quot;git_push_url&quot;: &quot;git@gist.github.com:1.git&quot;,
        &quot;created_at&quot;: &quot;2010-04-14T02:15:15Z&quot;,
        &quot;forks&quot;: [
        {
            &quot;user&quot;: {
                &quot;login&quot;: &quot;octocat&quot;,
                &quot;id&quot;: 1,
                &quot;gravatar_url&quot;: &quot;https://github.com/images/error/octocat_happy.gif&quot;,
                &quot;url&quot;: &quot;https://api.github.com/users/octocat&quot;
            },
            &quot;url&quot;: &quot;https://api.github.com/gists/5&quot;,
            &quot;created_at&quot;: &quot;2011-04-14T16:00:49Z&quot;
        }
        ],
        &quot;history&quot;: [
        {
            &quot;url&quot;: &quot;https://api.github.com/gists/1/57a7f021a713b1c5a6a199b54cc514735d2d462f&quot;,
            &quot;version&quot;: &quot;57a7f021a713b1c5a6a199b54cc514735d2d462f&quot;,
            &quot;user&quot;: {
                &quot;login&quot;: &quot;octocat&quot;,
                &quot;id&quot;: 1,
                &quot;gravatar_url&quot;: &quot;https://github.com/images/error/octocat_happy.gif&quot;,
                &quot;url&quot;: &quot;https://api.github.com/users/octocat&quot;
            },
            &quot;change_status&quot;: {
                &quot;deletions&quot;: 0,
                &quot;additions&quot;: 180,
                &quot;total&quot;: 180
            },
            &quot;committed_at&quot;: &quot;2010-04-14T02:15:15Z&quot;
        }
        ]
    }
</pre> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

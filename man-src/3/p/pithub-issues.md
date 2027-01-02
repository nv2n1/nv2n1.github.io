---
title: "Pithub::Issues(3)"
name: "pithub-issues"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-issues/"
description: "Pithub::Issues – Github v3 Issues API"
---

<p>Pithub::Issues – Github v3 Issues API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>assignees</h3>
<p>Provides access to Pithub::Issues::Assignees.</p> <h3>comments</h3>
<p>Provides access to Pithub::Issues::Comments.</p> <h3>create</h3>
<dl> 
<dt>•</dt> 
<dd>Create an issue  <pre>    POST /repos/:user/:repo/issues
    </pre> <p>Parameters:</p> </dd>
</dl> <ul> <li><b>user</b>: mandatory string</li> <li><b>repo</b>: mandatory string</li> <li><b>data</b>: mandatory hashref, having following keys:</li>
</ul> <ul> <li><b>title</b>: mandatory string</li> <li><b>body</b>: optional string</li> <li><b>assignee</b>: optional string - Login for the user that this issue should be assigned to.</li> <li><b>milestone</b>: optional number - Milestone to associate this issue with.</li> <li><b>labels</b>: optional arrayref of strings - Labels to associate with this issue.</li>
</ul>  <p>Examples:</p>

<pre>    my $i = Pithub::Issues-&gt;new;
    my $result = $i-&gt;create(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
        data =&gt; {
            assignee  =&gt; 'octocat',
            body      =&gt; &quot;I'm having a problem with this.&quot;,
            labels    =&gt; [ 'Label1', 'Label2' ],
            milestone =&gt; 1,
            title     =&gt; 'Found a bug'
        }
    );
</pre>
<p>Response: <b>Status: 201 Created</b></p>

<pre>    {
        &quot;url&quot;: &quot;https://api.github.com/repos/octocat/Hello-World/issues/1&quot;,
        &quot;html_url&quot;: &quot;https://github.com/octocat/Hello-World/issues/1&quot;,
        &quot;number&quot;: 1347,
        &quot;state&quot;: &quot;open&quot;,
        &quot;title&quot;: &quot;Found a bug&quot;,
        &quot;body&quot;: &quot;I'm having a problem with this.&quot;,
        &quot;user&quot;: {
            &quot;login&quot;: &quot;octocat&quot;,
            &quot;id&quot;: 1,
            &quot;gravatar_url&quot;: &quot;https://github.com/images/error/octocat_happy.gif&quot;,
            &quot;url&quot;: &quot;https://api.github.com/users/octocat&quot;
        },
        &quot;labels&quot;: [
        {
            &quot;url&quot;: &quot;https://api.github.com/repos/octocat/Hello-World/labels/bug&quot;,
            &quot;name&quot;: &quot;bug&quot;,
            &quot;color&quot;: &quot;f29513&quot;
        }
        ],
        &quot;assignee&quot;: {
            &quot;login&quot;: &quot;octocat&quot;,
            &quot;id&quot;: 1,
            &quot;gravatar_url&quot;: &quot;https://github.com/images/error/octocat_happy.gif&quot;,
            &quot;url&quot;: &quot;https://api.github.com/users/octocat&quot;
        },
        &quot;milestone&quot;: {
            &quot;url&quot;: &quot;https://api.github.com/repos/octocat/Hello-World/milestones/1&quot;,
            &quot;number&quot;: 1,
            &quot;state&quot;: &quot;open&quot;,
            &quot;title&quot;: &quot;v1.0&quot;,
            &quot;description&quot;: &quot;&quot;,
            &quot;creator&quot;: {
                &quot;login&quot;: &quot;octocat&quot;,
                &quot;id&quot;: 1,
                &quot;gravatar_url&quot;: &quot;https://github.com/images/error/octocat_happy.gif&quot;,
                &quot;url&quot;: &quot;https://api.github.com/users/octocat&quot;
            },
            &quot;open_issues&quot;: 4,
            &quot;closed_issues&quot;: 8,
            &quot;created_at&quot;: &quot;2011-04-10T20:09:31Z&quot;,
            &quot;due_on&quot;: null
        },
        &quot;comments&quot;: 0,
        &quot;pull_request&quot;: {
            &quot;html_url&quot;: &quot;https://github.com/octocat/Hello-World/issues/1&quot;,
            &quot;diff_url&quot;: &quot;https://github.com/octocat/Hello-World/issues/1.diff&quot;,
            &quot;patch_url&quot;: &quot;https://github.com/octocat/Hello-World/issues/1.patch&quot;
        },
        &quot;closed_at&quot;: null,
        &quot;created_at&quot;: &quot;2011-04-22T13:33:48Z&quot;,
        &quot;updated_at&quot;: &quot;2011-04-22T13:33:48Z&quot;
    }
</pre> <h3>events</h3>
<p>Provides access to Pithub::Issues::Events.</p> <h3>get</h3>
<dl> 
<dt>•</dt> 
<dd>Get a single issue  <pre>    GET /repos/:user/:repo/issues/:id
    </pre> <p>Parameters:</p> </dd>
</dl> <ul> <li><b>user</b>: mandatory string</li> <li><b>repo</b>: mandatory string</li> <li><b>issue_id</b>: mandatory integer</li>
</ul> <p>Examples:</p>

<pre>    my $i = Pithub::Issues-&gt;new;
    my $result = $i-&gt;get(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
        issue_id =&gt; 1,
    );
</pre>
<p>Response: <b>Status: 200 OK</b></p>

<pre>    {
        &quot;url&quot;: &quot;https://api.github.com/repos/octocat/Hello-World/issues/1&quot;,
        &quot;html_url&quot;: &quot;https://github.com/octocat/Hello-World/issues/1&quot;,
        &quot;number&quot;: 1347,
        &quot;state&quot;: &quot;open&quot;,
        &quot;title&quot;: &quot;Found a bug&quot;,
        &quot;body&quot;: &quot;I'm having a problem with this.&quot;,
        &quot;user&quot;: {
            &quot;login&quot;: &quot;octocat&quot;,
            &quot;id&quot;: 1,
            &quot;gravatar_url&quot;: &quot;https://github.com/images/error/octocat_happy.gif&quot;,
            &quot;url&quot;: &quot;https://api.github.com/users/octocat&quot;
        },
        &quot;labels&quot;: [
        {
            &quot;url&quot;: &quot;https://api.github.com/repos/octocat/Hello-World/labels/bug&quot;,
            &quot;name&quot;: &quot;bug&quot;,
            &quot;color&quot;: &quot;f29513&quot;
        }
        ],
        &quot;assignee&quot;: {
            &quot;login&quot;: &quot;octocat&quot;,
            &quot;id&quot;: 1,
            &quot;gravatar_url&quot;: &quot;https://github.com/images/error/octocat_happy.gif&quot;,
            &quot;url&quot;: &quot;https://api.github.com/users/octocat&quot;
        },
        &quot;milestone&quot;: {
            &quot;url&quot;: &quot;https://api.github.com/repos/octocat/Hello-World/milestones/1&quot;,
            &quot;number&quot;: 1,
            &quot;state&quot;: &quot;open&quot;,
            &quot;title&quot;: &quot;v1.0&quot;,
            &quot;description&quot;: &quot;&quot;,
            &quot;creator&quot;: {
                &quot;login&quot;: &quot;octocat&quot;,
                &quot;id&quot;: 1,
                &quot;gravatar_url&quot;: &quot;https://github.com/images/error/octocat_happy.gif&quot;,
                &quot;url&quot;: &quot;https://api.github.com/users/octocat&quot;
            },
            &quot;open_issues&quot;: 4,
            &quot;closed_issues&quot;: 8,
            &quot;created_at&quot;: &quot;2011-04-10T20:09:31Z&quot;,
            &quot;due_on&quot;: null
        },
        &quot;comments&quot;: 0,
        &quot;pull_request&quot;: {
            &quot;html_url&quot;: &quot;https://github.com/octocat/Hello-World/issues/1&quot;,
            &quot;diff_url&quot;: &quot;https://github.com/octocat/Hello-World/issues/1.diff&quot;,
            &quot;patch_url&quot;: &quot;https://github.com/octocat/Hello-World/issues/1.patch&quot;
        },
        &quot;closed_at&quot;: null,
        &quot;created_at&quot;: &quot;2011-04-22T13:33:48Z&quot;,
        &quot;updated_at&quot;: &quot;2011-04-22T13:33:48Z&quot;
    }
</pre> <h3>labels</h3>
<p>Provides access to Pithub::Issues::Labels.</p> <h3>list</h3>
<dl> 
<dt>•</dt> 
<dd>List the issues of the authenticated user  <pre>    GET /issues
    </pre> <p>This API call can be influenced via the &quot;params&quot; hashref with following parameters:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>filter</b>: one of the following:</dd>
</dl> <ul> <li><b>assigned</b>: Issues assigned to you (default)</li> <li><b>created</b>: Issues created by you</li> <li><b>mentioned</b>: Issues mentioning you</li> <li><b>subscribed</b>: Issues you're subscribed to updates for</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd><b>state</b>: one of the following:</dd>
</dl> <ul> <li><b>open</b> (default)</li> <li><b>closed</b></li>
</ul> 
<ul> <li><b>labels</b>: String list of comma separated Label names. Example: &quot;bug,ui,@high&quot;</li> <li><b>sort</b>: one of the following:</li>
</ul> <ul> <li><b>created</b> (default)</li> <li><b>updated</b></li> <li><b>comments</b></li>
</ul> 
<dl> 
<dt>•</dt> 
<dd><b>direction</b>: one of the following:</dd>
</dl> <ul> <li><b>asc</b></li> <li><b>desc</b> (default)</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd><b>since</b>: optional string of a timestamp in ISO 8601 format: YYYY-MM-DDTHH:MM:SSZ</dd>
</dl> <p>Examples:</p>

<pre>    my $i      = Pithub::Issues-&gt;new;
    my $result = $i-&gt;list(
        params =&gt; {
            filter    =&gt; 'assigned',
            state     =&gt; 'open',
            labels    =&gt; 'bug',
            sort      =&gt; 'updated',
            direction =&gt; 'asc',
        }
    );
</pre>
<p>Response: <b>Status: 200 OK</b></p>

<pre>    [
        {
            &quot;url&quot;: &quot;https://api.github.com/repos/octocat/Hello-World/issues/1&quot;,
            &quot;html_url&quot;: &quot;https://github.com/octocat/Hello-World/issues/1&quot;,
            &quot;number&quot;: 1347,
            &quot;state&quot;: &quot;open&quot;,
            &quot;title&quot;: &quot;Found a bug&quot;,
            &quot;body&quot;: &quot;I'm having a problem with this.&quot;,
            &quot;user&quot;: {
                &quot;login&quot;: &quot;octocat&quot;,
                &quot;id&quot;: 1,
                &quot;gravatar_url&quot;: &quot;https://github.com/images/error/octocat_happy.gif&quot;,
                &quot;url&quot;: &quot;https://api.github.com/users/octocat&quot;
            },
            &quot;labels&quot;: [
            {
                &quot;url&quot;: &quot;https://api.github.com/repos/octocat/Hello-World/labels/bug&quot;,
                &quot;name&quot;: &quot;bug&quot;,
                &quot;color&quot;: &quot;f29513&quot;
            }
            ],
            &quot;assignee&quot;: {
                &quot;login&quot;: &quot;octocat&quot;,
                &quot;id&quot;: 1,
                &quot;gravatar_url&quot;: &quot;https://github.com/images/error/octocat_happy.gif&quot;,
                &quot;url&quot;: &quot;https://api.github.com/users/octocat&quot;
            },
            &quot;milestone&quot;: {
                &quot;url&quot;: &quot;https://api.github.com/repos/octocat/Hello-World/milestones/1&quot;,
                &quot;number&quot;: 1,
                &quot;state&quot;: &quot;open&quot;,
                &quot;title&quot;: &quot;v1.0&quot;,
                &quot;description&quot;: &quot;&quot;,
                &quot;creator&quot;: {
                    &quot;login&quot;: &quot;octocat&quot;,
                    &quot;id&quot;: 1,
                    &quot;gravatar_url&quot;: &quot;https://github.com/images/error/octocat_happy.gif&quot;,
                    &quot;url&quot;: &quot;https://api.github.com/users/octocat&quot;
                },
                &quot;open_issues&quot;: 4,
                &quot;closed_issues&quot;: 8,
                &quot;created_at&quot;: &quot;2011-04-10T20:09:31Z&quot;,
                &quot;due_on&quot;: null
            },
            &quot;comments&quot;: 0,
            &quot;pull_request&quot;: {
                &quot;html_url&quot;: &quot;https://github.com/octocat/Hello-World/issues/1&quot;,
                &quot;diff_url&quot;: &quot;https://github.com/octocat/Hello-World/issues/1.diff&quot;,
                &quot;patch_url&quot;: &quot;https://github.com/octocat/Hello-World/issues/1.patch&quot;
            },
            &quot;closed_at&quot;: null,
            &quot;created_at&quot;: &quot;2011-04-22T13:33:48Z&quot;,
            &quot;updated_at&quot;: &quot;2011-04-22T13:33:48Z&quot;
        }
    ]
</pre> <dl> 
<dt>•</dt> 
<dd>List issues for a repository  <pre>    GET /repos/:user/:repo/issues
    </pre> <p>Parameters:</p> </dd>
</dl> <ul> <li><b>user</b>: mandatory string</li> <li><b>repo</b>: mandatory string</li>
</ul> <p>This API call can be influenced via the &quot;params&quot; hashref with following parameters:</p>
<dl> 
<dt>•</dt> 
<dd><b>milestone</b>: one of the following:</dd>
</dl> <ul> <li>&quot;Integer&quot; Milestone number</li> <li>&quot;none&quot; for Issues with no Milestone</li> <li>&quot;*&quot; for Issues with any Milestone</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd><b>state</b>: one of the following:</dd>
</dl> <ul> <li><b>open</b> (default)</li> <li><b>closed</b></li>
</ul> 
<dl> 
<dt>•</dt> 
<dd><b>assignee</b>: one of the following:</dd>
</dl> <ul> <li>&quot;String&quot; User login</li> <li>&quot;none&quot; for Issues with no assigned User</li> <li>&quot;*&quot; for Issues with any assigned User</li>
</ul> 
<ul> <li><b>mentioned</b>: String User login</li> <li><b>labels</b>: String list of comma separated Label names. Example: &quot;bug,ui,@high&quot;</li> <li><b>sort</b>: one of the following:</li>
</ul> <ul> <li><b>created</b> (default)</li> <li><b>updated</b></li> <li><b>comments</b></li>
</ul> 
<dl> 
<dt>•</dt> 
<dd><b>direction</b>: one of the following:</dd>
</dl> <ul> <li><b>asc</b></li> <li><b>desc</b> (default)</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd><b>since</b>: optional string of a timestamp in ISO 8601 format: YYYY-MM-DDTHH:MM:SSZ</dd>
</dl> <p>Examples:</p>

<pre>    my $i      = Pithub::Issues-&gt;new;
    my $result = $i-&gt;list(
        user    =&gt; 'plu',
        repo    =&gt; 'Pithub',
        params =&gt; {
            milestone =&gt; 42,
            state     =&gt; 'open',
            labels    =&gt; 'bug',
            sort      =&gt; 'updated',
            direction =&gt; 'asc',
        }
    );
</pre>
<p>Response: <b>Status: 200 OK</b></p>

<pre>    [
        {
            &quot;url&quot;: &quot;https://api.github.com/repos/octocat/Hello-World/issues/1&quot;,
            &quot;html_url&quot;: &quot;https://github.com/octocat/Hello-World/issues/1&quot;,
            &quot;number&quot;: 1347,
            &quot;state&quot;: &quot;open&quot;,
            &quot;title&quot;: &quot;Found a bug&quot;,
            &quot;body&quot;: &quot;I'm having a problem with this.&quot;,
            &quot;user&quot;: {
                &quot;login&quot;: &quot;octocat&quot;,
                &quot;id&quot;: 1,
                &quot;gravatar_url&quot;: &quot;https://github.com/images/error/octocat_happy.gif&quot;,
                &quot;url&quot;: &quot;https://api.github.com/users/octocat&quot;
            },
            &quot;labels&quot;: [
            {
                &quot;url&quot;: &quot;https://api.github.com/repos/octocat/Hello-World/labels/bug&quot;,
                &quot;name&quot;: &quot;bug&quot;,
                &quot;color&quot;: &quot;f29513&quot;
            }
            ],
            &quot;assignee&quot;: {
                &quot;login&quot;: &quot;octocat&quot;,
                &quot;id&quot;: 1,
                &quot;gravatar_url&quot;: &quot;https://github.com/images/error/octocat_happy.gif&quot;,
                &quot;url&quot;: &quot;https://api.github.com/users/octocat&quot;
            },
            &quot;milestone&quot;: {
                &quot;url&quot;: &quot;https://api.github.com/repos/octocat/Hello-World/milestones/1&quot;,
                &quot;number&quot;: 1,
                &quot;state&quot;: &quot;open&quot;,
                &quot;title&quot;: &quot;v1.0&quot;,
                &quot;description&quot;: &quot;&quot;,
                &quot;creator&quot;: {
                    &quot;login&quot;: &quot;octocat&quot;,
                    &quot;id&quot;: 1,
                    &quot;gravatar_url&quot;: &quot;https://github.com/images/error/octocat_happy.gif&quot;,
                    &quot;url&quot;: &quot;https://api.github.com/users/octocat&quot;
                },
                &quot;open_issues&quot;: 4,
                &quot;closed_issues&quot;: 8,
                &quot;created_at&quot;: &quot;2011-04-10T20:09:31Z&quot;,
                &quot;due_on&quot;: null
            },
            &quot;comments&quot;: 0,
            &quot;pull_request&quot;: {
                &quot;html_url&quot;: &quot;https://github.com/octocat/Hello-World/issues/1&quot;,
                &quot;diff_url&quot;: &quot;https://github.com/octocat/Hello-World/issues/1.diff&quot;,
                &quot;patch_url&quot;: &quot;https://github.com/octocat/Hello-World/issues/1.patch&quot;
            },
            &quot;closed_at&quot;: null,
            &quot;created_at&quot;: &quot;2011-04-22T13:33:48Z&quot;,
            &quot;updated_at&quot;: &quot;2011-04-22T13:33:48Z&quot;
        }
    ]
</pre> <h3>milestones</h3>
<p>Provides access to Pithub::Issues::Milestones.</p> <h3>update</h3>
<dl> 
<dt>•</dt> 
<dd>Edit an issue  <pre>    PATCH /repos/:user/:repo/issues/:id
    </pre> <p>Parameters:</p> </dd>
</dl> <ul> <li><b>user</b>: mandatory string</li> <li><b>repo</b>: mandatory string</li> <li><b>data</b>: mandatory hashref, having following keys:</li>
</ul> <ul> <li><b>title</b>: mandatory string</li> <li><b>body</b>: optional string</li> <li><b>assignee</b>: optional string - Login for the user that this issue should be assigned to.</li> <li><b>milestone</b>: optional number - Milestone to associate this issue with.</li> <li><b>labels</b>: optional arrayref of strings - Labels to associate with this issue. Pass one or more Labels to replace the set of Labels on this Issue. Send an empty arrayref (&quot;[]&quot;) to clear all Labels from the Issue.</li>
</ul>  <p>Examples:</p>

<pre>    my $i = Pithub::Issues-&gt;new;
    my $result = $i-&gt;update(
        user     =&gt; 'plu',
        repo     =&gt; 'Pithub',
        issue_id =&gt; 1,
        data     =&gt; {
            assignee  =&gt; 'octocat',
            body      =&gt; &quot;I'm having a problem with this.&quot;,
            labels    =&gt; [ 'Label1', 'Label2' ],
            milestone =&gt; 1,
            state     =&gt; 'open',
            title     =&gt; 'Found a bug'
        }
    );
</pre> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

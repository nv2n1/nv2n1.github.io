---
title: "Net::GitHub::V3::Actions(3)"
name: "net-github-v3-actions"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-github-v3-actions/"
description: "Net::GitHub::V3::Actions – GitHub Actions API"
---

<p>Net::GitHub::V3::Actions – GitHub Actions API</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::GitHub::V3;
    my $gh = Net::GitHub::V3-&gt;new; # read L&lt;Net::GitHub::V3&gt; to set right authentication info
    my $actions = $gh-&gt;actions;
    # set :user/:repo for simple calls
    $actions-&gt;set_default_user_repo('fayland', 'perl-net-github');
    $actions-&gt;workflows();
    $actions-&gt;workflows( { owner =&gt; 'xxx', repo =&gt; 'repo' } );</code></pre><h2>DESCRIPTION</h2> <h3>METHODS</h3>
<p><i>GitHub Actions</i></p>
<p>&lt;https://developer.github.com/v3/actions/&gt;</p>
<p><i>Artifacts</i></p>
<p>&lt;https://developer.github.com/v3/actions/artifacts/&gt;</p>
<dl> 
<dt>artifacts</dt> 
<dd>List artifacts for a repository  <pre>    $actions-&gt;artifacts( { owner =&gt; 'xxx', repo =&gt; 'repo' } );
    </pre> </dd> 
<dt>run_artifacts</dt> 
<dd> <pre>    $actions-&gt;run_artifacts( { owner =&gt; 'xxx', repo =&gt; 'repo', run_id =&gt; XXX } );
    </pre> </dd> 
<dt>artifact</dt> 
<dd> <pre>    $actions-&gt;artifacts( { owner =&gt; 'xxx', repo =&gt; 'repo', artifact_id =&gt; 'ID' } );
    </pre> </dd>
</dl>
<p><i>Workflows</i></p>
<p>&lt;https://developer.github.com/v3/actions/workflows/&gt;</p>
<dl> 
<dt>workflows</dt> 
<dd>List repository workflows  <pre>    $actions-&gt;workflows( { owner =&gt; 'xxx', repo =&gt; 'repo' } );
    </pre> </dd> 
<dt>workflow</dt> 
<dd>Get a workflow  <pre>    $actions-&gt;workflow( { owner =&gt; 'xxx', repo =&gt; 'repo', workflow_id =&gt; 1234 } );
    </pre> </dd>
</dl>
<p><i>Workflow Jobs</i></p>
<p>&lt;https://developer.github.com/v3/actions/workflow-jobs/&gt;</p>
<dl> 
<dt>jobs</dt> 
<dd>List jobs for a workflow run</dd> 
<dt>job</dt> 
<dd>Get a workflow job</dd>
</dl> <h2>AUTHOR &amp; COPYRIGHT &amp; LICENSE</h2>
<p>Refer Net::GitHub</p>

---
title: "Net::GitHub::V3::GitData(3)"
name: "net-github-v3-gitdata"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-github-v3-gitdata/"
description: "Net::GitHub::V3::GitData – GitHub Git DB API"
---

<p>Net::GitHub::V3::GitData – GitHub Git DB API</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::GitHub::V3;
    my $gh = Net::GitHub::V3-&gt;new; # read L&lt;Net::GitHub::V3&gt; to set right authentication info
    my $git_data = $gh-&gt;git_data;</code></pre><h2>DESCRIPTION</h2>
<p><b>To ease the keyboard, we provied two ways to call any method which starts with :user/:repo</b></p>
<p>1. SET user/repos before call methods below</p>

<pre>    $gh-&gt;set_default_user_repo('fayland', 'perl-net-github'); # take effects for all $gh-&gt;
    $git_data-&gt;set_default_user_repo('fayland', 'perl-net-github'); # only take effect to $gh-&gt;pull_request
    my $blob = $git_data-&gt;blob($sha);
</pre>
<p>2. If it is just for once, we can pass :user, :repo before any arguments</p>

<pre>    my $blob = $git_data-&gt;blob($user, $repo, $sha);
</pre> <h3>METHODS</h3>
<p><i>Git Data</i></p>
<p>&lt;http://developer.github.com/v3/git/&gt;</p>
<p><i>Blob</i></p>
<dl> 
<dt>blob</dt> 
<dd> <pre>    my $blob = $git_data-&gt;blob('5a1faac3ad54da26be60970ddbbdfbf6b08fdc57');
    </pre> </dd> 
<dt>create_blob</dt> 
<dd> <pre>    my $result = $git_data-&gt;create_blob( {
        content =&gt; $content,
        encoding =&gt; 'utf-8',
    } );
    </pre> </dd>
</dl>
<p><i>Commits</i></p>
<p>&lt;http://developer.github.com/v3/git/commits/&gt;</p>
<dl> 
<dt>commit</dt> 
<dd> <pre>    my $commit = $git_data-&gt;commit('5a1faac3ad54da26be60970ddbbdfbf6b08fdc57');
    </pre> </dd> 
<dt>create_commit</dt> 

</dl>
<p><i>Refs</i></p>
<p>&lt;http://developer.github.com/v3/git/refs/&gt;</p>
<dl> 
<dt>refs</dt> 
 
<dt>ref</dt> 
 
<dt>create_ref</dt> 
 
<dt>update_ref</dt> 
 
<dt>delete_ref</dt> 
<dd> <pre>    my @refs = $git_data-&gt;refs;
    my $ref  = $git_data-&gt;ref($ref_id);
    my $ref  = $git_data-&gt;create_ref($ref_data);
    my $ref  = $git_data-&gt;update_ref($ref_id, $ref_data);
    $git_data-&gt;delete_ref($ref_id);
    </pre> </dd>
</dl>
<p><i>Tags</i></p>
<p>&lt;http://developer.github.com/v3/git/tags/&gt;</p>
<dl> 
<dt>tag</dt> 
 
<dt>create_tag</dt> 
<dd> <pre>    my $tag = $git_data-&gt;tag($sha);
    my $tag = $git_data-&gt;create_tag($tag_data);
    </pre> </dd>
</dl>
<p><i></i></p>
<p>&lt;http://developer.github.com/v3/git/trees/&gt;</p>
<dl> 
<dt>tree</dt> 
 
<dt>trees</dt> 
 
<dt>create_tree</dt> 
<dd> <pre>    my $tree = $git_data-&gt;tree($sha);
    my $trees = $git_data-&gt;trees($sha);
    my $tree = $git_data-&gt;create_tree($tree_data);
    </pre> </dd>
</dl> <h2>AUTHOR &amp; COPYRIGHT &amp; LICENSE</h2>
<p>Refer Net::GitHub</p>

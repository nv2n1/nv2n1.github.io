---
title: "Net::GitHub::V3::Gists(3)"
name: "net-github-v3-gists"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-github-v3-gists/"
description: "Net::GitHub::V3::Gists – GitHub Gists API"
---

<p>Net::GitHub::V3::Gists – GitHub Gists API</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::GitHub::V3;
    my $gh = Net::GitHub::V3-&gt;new; # read L&lt;Net::GitHub::V3&gt; to set right authentication info
    my $gist = $gh-&gt;gist;</code></pre><h2>DESCRIPTION</h2> <h3>METHODS</h3>
<p><i>Git Data</i></p>
<p>&lt;http://developer.github.com/v3/gists/&gt;</p>
<dl> 
<dt>gists</dt> 
<dd> <pre>    my @gists = $gist-&gt;gists;
    my @gists = $gist-&gt;gists('nothingmuch');
    while (my $g = $gist-&gt;next_gist) { ...; }
    </pre> </dd> 
<dt>public_gists</dt> 
 
<dt>starred_gists</dt> 
<dd> <pre>    my @gists = $gist-&gt;public_gists;
    my @gists = $gist-&gt;starred_gists;
    while (my $g = $gist-&gt;next_public_gist) { ...; }
    while (my $g = $gist-&gt;next_starred_gist) { ...; }
    </pre> </dd> 
<dt>gist</dt> 
<dd> <pre>    my $gist = $gist-&gt;gist($gist_id);
    </pre> </dd> 
<dt>create</dt> 
<dd> <pre>    my $gist = $gist-&gt;create( {
      &quot;description&quot; =&gt; &quot;the description for this gist&quot;,
      &quot;public&quot; =&gt; 'true',
      &quot;files&quot;  =&gt;  {
        &quot;file1.txt&quot; =&gt; {
            &quot;content&quot; =&gt; &quot;String file contents&quot;
        }
      }
    } );
    </pre> </dd> 
<dt>update</dt> 
<dd> <pre>    my $g = $gist-&gt;update( $gist_id, {
        description =&gt; &quot;edited desc&quot;
    } );
    </pre> </dd> 
<dt>star</dt> 
 
<dt>unstar</dt> 
 
<dt>is_starred</dt> 
<dd> <pre>    my $st = $gist-&gt;star($gist_id);
    my $st = $gist-&gt;unstar($gist_id);
    my $st = $gist-&gt;is_starred($gist_id);
    </pre> </dd> 
<dt>fork</dt> 
 
<dt>delete</dt> 
<dd> <pre>    my $g  = $gist-&gt;fork($gist_id);
    my $st = $gist-&gt;delete($gist_id);
    </pre> </dd>
</dl>
<p><i>Gist Comments API</i></p>
<p>&lt;http://developer.github.com/v3/gists/comments/&gt;</p>
<dl> 
<dt>comments</dt> 
 
<dt>comment</dt> 
 
<dt>create_comment</dt> 
 
<dt>update_comment</dt> 
 
<dt>delete_comment</dt> 
<dd> <pre>    my @comments = $gist-&gt;comments();
    while (my $c = $gist-&gt;next_comment) { ...; }
    my $comment  = $gist-&gt;comment($comment_id);
    my $comment  = $gist-&gt;create_comment($gist_id, {
        &quot;body&quot; =&gt; &quot;a new comment&quot;
    });
    my $comment = $gist-&gt;update_comment($gist_id, $comment_id, {
        &quot;body&quot; =&gt; &quot;Nice change&quot;
    });
    my $st = $gist-&gt;delete_comment($gist_id, $comment_id);
    </pre> </dd>
</dl> <h2>AUTHOR &amp; COPYRIGHT &amp; LICENSE</h2>
<p>Refer Net::GitHub</p>

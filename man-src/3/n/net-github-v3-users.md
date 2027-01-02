---
title: "Net::GitHub::V3::Users(3)"
name: "net-github-v3-users"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-github-v3-users/"
description: "Net::GitHub::V3::Users – GitHub Users API"
---

<p>Net::GitHub::V3::Users – GitHub Users API</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::GitHub::V3;
    my $gh = Net::GitHub::V3-&gt;new; # read L&lt;Net::GitHub::V3&gt; to set right authentication info
    my $user = $gh-&gt;user;</code></pre><h2>DESCRIPTION</h2> <h3>METHODS</h3>
<p><i>Users</i></p>
<p>&lt;http://developer.github.com/v3/users/&gt;</p>
<dl> 
<dt>show</dt> 
<dd> <pre>    my $uinfo = $user-&gt;show(); # /user
    my $uinfo = $user-&gt;show( 'nothingmuch' ); # /users/:user
    </pre> </dd> 
<dt>update</dt> 
<dd> <pre>    $user-&gt;update(
        bio  =&gt; 'another Perl programmer and Father',
    );
    </pre> </dd>
</dl>
<p><i>Emails</i></p>
<p>&lt;http://developer.github.com/v3/users/emails/&gt;</p>
<dl> 
<dt>emails</dt> 
 
<dt>add_email</dt> 
 
<dt>remove_email</dt> 
<dd> <pre>    $user-&gt;add_email( 'another@email.com' );
    $user-&gt;add_email( 'batch1@email.com', 'batch2@email.com' );
    my $emails = $user-&gt;emails;
    while ($email = $user-&gt;next_email) { ...; }
    $user-&gt;remove_email( 'another@email.com' );
    $user-&gt;remove_email( 'batch1@email.com', 'batch2@email.com' );
    </pre> </dd>
</dl>
<p><i>Followers</i></p>
<p>&lt;http://developer.github.com/v3/users/followers/&gt;</p>
<dl> 
<dt>followers</dt> 
 
<dt>following</dt> 
 
<dt>next_follower</dt> 
 
<dt>next_following</dt> 
<dd> <pre>    my $followers = $user-&gt;followers;
    my $followers = $user-&gt;followers($user);
    my $following = $user-&gt;following;
    my $following = $user-&gt;following($user);
    my $next_follower = $user-&gt;next_follower
    my $next_follower = $user-&gt;next_follower($user)
    my $next_following = $user-&gt;next_following
    my $next_following = $user-&gt;next_following($user)
    </pre> </dd> 
<dt>is_following</dt> 
<dd> <pre>    my $is_following = $user-&gt;is_following($user);
    </pre> </dd> 
<dt>follow</dt> 
 
<dt>unfollow</dt> 
<dd> <pre>    $user-&gt;follow( 'nothingmuch' );
    $user-&gt;unfollow( 'nothingmuch' );
    </pre> </dd>
</dl>
<p><i>Keys</i></p>
<p>&lt;http://developer.github.com/v3/users/keys/&gt;</p>
<dl> 
<dt>keys</dt> 
 
<dt>key</dt> 
 
<dt>create_key</dt> 
 
<dt>update_key</dt> 
 
<dt>delete_key</dt> 
<dd> <pre>    my $keys = $user-&gt;keys;
    while (my $key = $user-&gt;next_key) { ...; }
    my $key  = $user-&gt;key($key_id); # get key
    $user-&gt;create_key({
        title =&gt; 'title',
        key   =&gt; $key
    });
    $user-&gt;update_key($key_id, {
        title =&gt; $title,
        key   =&gt; $key
    });
    $user-&gt;delete_key($key_id);
    </pre> </dd> 
<dt>contributions</dt> 
<dd> <pre>    my $contributions = $user-&gt;contributions($username);
    # $contributions = ( ..., ['2013/09/22', 3], [ '2013/09/23', 2 ] )
    </pre> <p>Unpublished GitHub API used to build the 'Public contributions' graph on a users' profile page. The data structure is a list of 365 arrayrefs, one per day. Each array has two elements, the date in YYYY/MM/DD format is the first element, the second is the number of contrubtions for that day.stree .</p> </dd>
</dl> <h2>AUTHOR &amp; COPYRIGHT &amp; LICENSE</h2>
<p>Refer Net::GitHub</p>

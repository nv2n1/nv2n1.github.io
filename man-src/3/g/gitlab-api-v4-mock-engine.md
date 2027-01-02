---
title: "GitLab::API::v4::Mock::Engine(3)"
name: "gitlab-api-v4-mock-engine"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gitlab-api-v4-mock-engine/"
description: "GitLab::API::v4::Mock::Engine – Mocking the internals of a GitLab server."
---

<p>GitLab::API::v4::Mock::Engine – Mocking the internals of a GitLab server.</p> <h2>SYNOPSIS</h2>
<pre><code>    use GitLab::API::v4::Mock::Engine;
    
    my $engine = GitLab::API::v4::Mock::Engine-&gt;new();
    
    my $user = $engine-&gt;create_user({
        email    =&gt; $email,
        username =&gt; $username,
        name     =&gt; $name,
        ...,
    });
    
    print "User created with ID: $user-&gt;{id}\n";</code></pre><h2>DESCRIPTION</h2>
<p>This module provides the tooling to run a mock of the internal state of a GitLab server.</p>
<p>At this time very little is validated. For example, when you create a user with &quot;create_user&quot; there is no logic which double checks that you specify the required &quot;email&quot; field or that you don't put in fields that are unexpected.</p> <h2>ATTRIBUTES</h2> <h3>next_ids</h3>
<pre>    my $ids = $engine-&gt;next_ids();
</pre>
<p>A hash reference containing object types to the next ID.</p>
<p>Used by &quot;next_id_for&quot;.</p> <h3>users</h3>
<pre>    my $users = $engine-&gt;users();
    foreach my $user (@$users) { ... }
</pre>
<p>Returns the full array reference of all users hash references.</p> <h2>METHODS</h2> <h3>next_id_for</h3>
<pre>    my $id = $engine-&gt;next_id_for( 'user' );
</pre>
<p>Given an object type this will return the next unused ID.</p> <h2>USER METHODS</h2> <h3>user</h3>
<pre>    my $user = $engine-&gt;user( $id );
</pre>
<p>Returns a user hash reference for the given ID.</p>
<p>If no user is found with the ID then &quot;undef&quot; is returned.</p> <h3>create_user</h3>
<pre>    my $user = $engine-&gt;create_user( $user );
    my $id = $user-&gt;{id};
</pre>
<p>Takes a user hash reference, sets the &quot;id&quot; field, and stores it in &quot;users&quot;.</p>
<p>Returns the updated user hash reference.</p> <h3>update_user</h3>
<pre>    my $user = $engine-&gt;update_user( $id, $new_user_data );
</pre>
<p>Takes the ID of the user to update and a hash reference of fields to update.</p>
<p>Returns the updated user hash reference.</p> <h3>delete_user</h3>
<pre>    my $user = $engine-&gt;delete_user( $id );
</pre>
<p>Deletes the user with the specified ID from &quot;users&quot;.</p>
<p>If no user is found with the ID then &quot;undef&quot; is returned. Otherwise the user hash reference is returned.</p> <h2>SUPPORT</h2>
<p>See &quot;SUPPORT&quot; in GitLab::API::v4.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in GitLab::API::v4.</p> <h2>LICENSE</h2>
<p>See &quot;LICENSE&quot; in GitLab::API::v4.</p>

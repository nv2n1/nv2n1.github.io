---
title: "Catalyst::Authentication::Store(3)"
name: "catalyst-authentication-store"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-authentication-store/"
description: "Catalyst::Authentication::Store – All about authentication stores"
---

<p>Catalyst::Authentication::Store – All about authentication stores</p> <h2>MULTIPLE BACKENDS</h2>
<p><b>NOTE</b> This is documentation for the old store system used in versions of Catalyst::Plugin::Authentication prior to 0.10. This is NOT how the new realm-based stores work. This is here for reference only.</p>
<p>See Catalyst::Plugin::Authentication::Internals instead.</p> <h2>OLD STORE DOCUMENTATION BELOW</h2>
<p>A key issue to understand about authentication stores is that there are potentially many of them. Each one is registered into the application, and has a name.</p>
<p>For most applications, there is only one, and in this framework it is called 'default'.</p>
<p>When you use a plugin, like</p>

<pre>    use Catalyst qw/
        Authentication
        Authentication::Store::Foo
    /;
</pre>
<p>the Store plugins typically only act at setup time. They rarely do more than check out the configuration, and register e.g. Store::Foo, and set it as the default store.</p>

<pre>    __PACKAGE__-&gt;default_auth_store( $store );
    # the same as
    __PACKAGE__-&gt;register_auth_stores( default =&gt; $store );
</pre> <h2>WORKING WITH USERS</h2>
<p>All credential verifiers should accept either a user object, or a user ID.</p>
<p>If a user ID is provided, then they will fetch the user object from the default store, and check against it.</p>
<p>This should be pretty much DWIM all the time.</p>
<p>When you need multiple authentication backends per application then you must fetch things yourself. For example:</p>

<pre>    my $user = $c-&gt;get_auth_store(&quot;other_store&quot;)-&gt;get_user($id);
    $c-&gt;login( $user, $supplied_password );
</pre>
<p>Instead of just:</p>

<pre>    $c-&gt;login( $id, $supplied_password );
</pre>
<p>which will go to the default store.</p> <h2>WRITING A BACKEND</h2>
<p>Writing an authentication storage backend is a very simple matter.</p>
<p>The only method you really need to support is &quot;get_user&quot;.</p>
<p>This method should accept an arbitrary list of parameters (determined by you or the credential verifyer), and return an object inheriting Catalyst::Authentication::User.</p>
<p>For introspection purposes you can also define the &quot;user_supports&quot; method. See below for optional features. This is not necessary, but might be in the future.</p> <h3>Integrating with Catalyst::Plugin::Session</h3>
<p>If your users support sessions, your store should also define the &quot;from_session&quot; method. When the user object is saved in the session the &quot;for_session&quot; method is called, and that is used as the value in the session (typically a user id). The store is also saved in the hash. If &quot;$user-&gt;store&quot; returns something registered, that store's name is used. If not, the user's class is used as if it were a store (and must also support &quot;from_session&quot;).</p> <h3>Optional Features</h3>
<p>Each user has the &quot;supports&quot; method. For example:</p>

<pre>    $user-&gt;supports(qw/password clear/);
</pre>
<p>should return a true value if this specific user has a clear text password.</p>
<p>This is on a per user (not necessarily a per store) basis. To make assumptions about the store as a whole,</p>

<pre>    $store-&gt;user_supports(qw/password clear/);
</pre>
<p>is supposed to be the lowest common denominator.</p>
<p>The standardization of these values is to be goverened by the community, typically defined by the credential verification plugins.</p> <h3>Stores implying certain credentials</h3>
<p>Sometimes a store is agnostic to the credentials (DB storage, for example), but sometimes it isn't (like an Htpasswd file).</p>
<p>If you are writing a backend that wraps around a module, like Catalyst::Authentication::Store::Htpasswd wraps around Authen::Htpasswd, it makes sense to delegate the credential checks.</p>
<p>This particular example caused the following &quot;feature&quot; to be added:</p>

<pre>    $user-&gt;supports(qw/password self_check/);
</pre> <h3>Writing a plugin to go with the backend</h3>
<p>Typically the backend will do the heavy lifting, by registering a store.</p>
<p>These plugins should look something like this:</p>

<pre>    sub setup {
        my $c = shift;
        $c-&gt;default_auth_store(
            # a store can be an object or a class
            Catalyst::Authentication::Store::Foo::Backend-&gt;new(
                ...
            )
        );
        $c-&gt;NEXT::setup(@_);
    }
</pre>

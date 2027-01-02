---
title: "Catalyst::Authentication::Store::Minimal(3)"
name: "catalyst-authentication-store-minimal"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-authentication-store-minimal/"
description: "Catalyst::Authentication::Store::Minimal – Minimal authentication store"
---

<p>Catalyst::Authentication::Store::Minimal – Minimal authentication store</p> <h2>SYNOPSIS</h2>
<pre><code>    # you probably just want Store::Minimal under most cases,
    # but if you insist you can instantiate your own store:
    use Catalyst::Authentication::Store::Minimal;
    use Catalyst qw/
        Authentication
    /;
    __PACKAGE__-&gt;config( 'Plugin::Authentication' =&gt;
                    {
                        default_realm =&gt; 'members',
                        realms =&gt; {
                            members =&gt; {
                                credential =&gt; {
                                    class =&gt; 'Password',
                                    password_field =&gt; 'password',
                                    password_type =&gt; 'clear'
                                },
                                store =&gt; {
                                    class =&gt; 'Minimal',
                                    users =&gt; {
                                        bob =&gt; {
                                            password =&gt; "s00p3r",
                                            editor =&gt; 'yes',
                                            roles =&gt; [qw/edit delete/],
                                        },
                                        william =&gt; {
                                            password =&gt; "s3cr3t",
                                            roles =&gt; [qw/comment/],
                                        }
                                    }
                                }
                            }
                        }
                    }
    );</code></pre><h2>DESCRIPTION</h2>
<p>This authentication store lets you create a very quick and dirty user database in your application's config hash.</p>
<p>You will need to include the Authentication plugin, and at least one Credential plugin to use this Store. Credential::Password is reccommended.</p>
<p>It's purpose is mainly for testing, and it should probably be replaced by a more &quot;serious&quot; store for production.</p>
<p>The hash in the config, as well as the user objects/hashes are freely mutable at runtime.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>class</dt> 
<dd>The classname used for the store. This is part of Catalyst::Plugin::Authentication and is the method by which Catalyst::Authentication::Store::Minimal is loaded as the user store. For this module to be used, this must be set to 'Minimal'.</dd> 
<dt>user_class</dt> 
<dd>The class used for the user object. If you don't specify a class name, the default Catalyst::Authentication::User::Hash will be used. If you define your own class, it must inherit from Catalyst::Authentication::User::Hash.</dd> 
<dt>users</dt> 
<dd>This is a simple hash of users, the keys are the usenames, and the values are hashrefs containing a password key/value pair, and optionally, a roles/list of role-names pair. If using roles, you will also need to add the Authorization::Roles plugin. <p>See the SYNOPSIS for an example.</p> </dd>
</dl> <h2>METHODS</h2>
<p>There are no publicly exported routines in the Minimal store (or indeed in most authentication stores) However, below is a description of the routines required by Catalyst::Plugin::Authentication for all authentication stores.</p> <h3>new( $config, $app, $realm )</h3>
<p>Constructs a new store object, which uses the user element of the supplied config hash ref as it's backing structure.</p> <h3>find_user( $authinfo, $c )</h3>
<p>Keys the hash by the 'id' or 'username' element in the authinfo hash and returns the user.</p>
<p>... documentation fairy stopped here. ...</p>
<p>If the return value is unblessed it will be blessed as Catalyst::Authentication::User::Hash.</p> <h3>from_session( $id )</h3>
<p>Delegates to &quot;get_user&quot;.</p> <h3>user_supports( )</h3>
<p>Chooses a random user from the hash and delegates to it.</p> <h3>get_user( )</h3>
<p>Deprecated</p> <h3>setup( )</h3>

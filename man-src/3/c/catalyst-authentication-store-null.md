---
title: "Catalyst::Authentication::Store::Null(3)"
name: "catalyst-authentication-store-null"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-authentication-store-null/"
description: "Catalyst::Authentication::Store::Null – Null authentication store"
---

<p>Catalyst::Authentication::Store::Null – Null authentication store</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catalyst qw(
        Authentication
    );
    __PACKAGE__-&gt;config( 'Plugin::Authentication' =&gt; {
        default_realm =&gt; 'remote',
        realms =&gt; {
            remote =&gt; {
                credential =&gt; {
                    class =&gt; 'TypeKey',
                    key_url =&gt; 'http://example.com/regkeys.txt',
                },
                store =&gt; {
                    class =&gt; 'Null',
                }
            }
        }
    });</code></pre><h2>DESCRIPTION</h2>
<p>The Null store is a transparent store where any supplied user data is accepted. This is mainly useful for remotely authenticating credentials (e.g. TypeKey, OpenID) which may not be tied to any local storage. It also helps facilitate integration with the Session plugin.</p> <h2>METHODS</h2> <h3>new( )</h3>
<p>Creates a new instance of the store.</p> <h3>for_session( )</h3>
<p>Returns the user object passed to the method.</p> <h3>from_session( )</h3>
<p>Returns the user object passed to the method.</p> <h3>find_user( )</h3>
<p>Since this store isn't tied to any real set of users, this method just returns the user info bless as a Catalyst::Authentication::User::Hash object.</p> <h3>user_supports( )</h3>
<p>Delegates to Catalyst::Authentication::User::Hash.</p>

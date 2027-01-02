---
title: "Catalyst::Authentication::Realm::Progressive(3)"
name: "catalyst-authentication-realm-progressive"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-authentication-realm-progressive/"
description: "Catalyst::Authentication::Realm::Progressive – Authenticate against multiple realms"
---

<p>Catalyst::Authentication::Realm::Progressive – Authenticate against multiple realms</p> <h2>SYNOPSIS</h2>
<p>This Realm allows an application to use a single authenticate() call during which multiple realms are used and tried incrementally until one performs a successful authentication is accomplished.</p><p>A simple use case is a Temporary Password that looks and acts exactly as a regular password. Without changing the authentication code, you can authenticate against multiple realms.</p><p>Another use might be to support a legacy website authentication system, trying the current auth system first, and upon failure, attempting authentication against the legacy system.</p><h3>EXAMPLE</h3><p>If your application has multiple realms to authenticate, such as a temporary password realm and a normal realm, you can configure the progressive realm as the default, and configure it to iteratively call the temporary realm and then the normal realm.</p><pre><code> __PACKAGE__-&gt;config(
    'Plugin::Authentication' =&gt; {
        default_realm =&gt; 'progressive',
        realms =&gt; {
            progressive =&gt; {
                class =&gt; 'Progressive',
                realms =&gt; [ 'temp', 'normal' ],
                # Modify the authinfo passed into authenticate by merging
                # these hashes into the realm's authenticate call:
                authinfo_munge =&gt; {
                    normal =&gt; { 'type' =&gt; 'normal' },
                    temp   =&gt; { 'type' =&gt; 'temporary' },
                }
            },
            normal =&gt; {
                credential =&gt; {
                    class =&gt; 'Password',
                    password_field =&gt; 'secret',
                    password_type  =&gt; 'hashed',
                    password_hash_type =&gt; 'SHA-1',
                },
                store =&gt; {
                    class      =&gt; 'DBIx::Class',
                    user_model =&gt; 'Schema::Person::Identity',
                    id_field   =&gt; 'id',
                }
            },
            temp =&gt; {
                credential =&gt; {
                    class =&gt; 'Password',
                    password_field =&gt; 'secret',
                    password_type  =&gt; 'hashed',
                    password_hash_type =&gt; 'SHA-1',
                },
                store =&gt; {
                    class    =&gt; 'DBIx::Class',
                    user_model =&gt; 'Schema::Person::Identity',
                    id_field   =&gt; 'id',
                }
            },
        }
    }
 );</code></pre><p>Then, in your controller code, to attempt authentication against both realms you just have to do a simple authenticate call:</p><pre><code> if ( $c-&gt;authenticate({ id =&gt; $username, password =&gt; $password }) ) {
     if ( $c-&gt;user-&gt;type eq 'temporary' ) {
         # Force user to change password
     }
 }</code></pre><h2>CONFIGURATION</h2>
<dl> 
<dt>realms</dt> 
<dd>An array reference consisting of each realm to attempt authentication against, in the order listed. If the realm does not exist, calling authenticate will die.</dd> 
<dt>authinfo_munge</dt> 
<dd>A hash reference keyed by realm names, with values being hash references to merge into the authinfo call that is subsequently passed into the realm's authenticate method. This is useful if your store uses the same class for each realm, separated by some other token (in the EXAMPLE authinfo_mungesection, the 'realm' is a column on &quot;Schema::Person::Identity&quot; that will be either 'temp' or 'local', to ensure the query to fetch the user finds the right Identity record for that realm.</dd>
</dl> <h2>METHODS</h2> <h3>new ($realmname, $config, $app)</h3>
<p>Constructs an instance of this realm.</p> <h3>authenticate</h3>
<p>This method iteratively calls each realm listed in the &quot;realms&quot; configuration key. It returns after the first successful authentication call is done.</p> <h2>AUTHORS</h2>
<p>J. Shirley &quot;&lt;jshirley@cpan.org&gt;&quot;</p>
<p>Jay Kuri &quot;&lt;jayk@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2008 the aforementioned authors. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

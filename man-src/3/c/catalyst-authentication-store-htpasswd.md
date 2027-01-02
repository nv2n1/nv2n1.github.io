---
title: "Catalyst::Authentication::Store::Htpasswd(3)"
name: "catalyst-authentication-store-htpasswd"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-authentication-store-htpasswd/"
description: "Catalyst::Authentication::Store::Htpasswd – Authen::Htpasswd based user storage/authentication"
---

<p>Catalyst::Authentication::Store::Htpasswd – Authen::Htpasswd based user storage/authentication</p> <h2>VERSION</h2>
<p>version 1.006</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catalyst qw/
      Authentication
    /;
    __PACKAGE__-&gt;config(
        authentication =&gt; {
            default_realm =&gt; 'test',
            realms =&gt; {
                test =&gt; {
                    credential =&gt; {
                        class          =&gt; 'Password',
                        password_field =&gt; 'password',
                        password_type  =&gt; 'self_check',
                    },
                    store =&gt; {
                        class =&gt; 'Htpasswd',
                        file =&gt; 'htpasswd',
                    },
                },
            },
        },
    );
    sub login : Global {
        my ( $self, $c ) = @_;
        $c-&gt;authenticate({ username =&gt; $c-&gt;req-&gt;param("login"), password =&gt; $c-&gt;req-&gt;param("password") });
    }</code></pre><h2>DESCRIPTION</h2>
<p>This plugin uses Authen::Htpasswd to let your application use &quot;.htpasswd&quot; files for it's authentication storage.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Simple constructor, dies if the htpassword file can't be found</p> <h3>find_user</h3>
<p>Looks up the user, and returns a Catalyst::Authentication::Store::Htpasswd::User object.</p> <h3>user_supports</h3>
<p>Delegates to Catalyst::Authentication::User-&gt;supports or an override in user_class.</p> <h3>from_session</h3>
<p>Delegates the user lookup to find_user</p> <h2>CONFIGURATION</h2> <h3>file</h3>
<p>The path to the htpasswd file. If the path starts with a slash, then it is assumed to be a fully qualified path, otherwise the path is fed through &quot;$c-&gt;path_to&quot; and so normalised to the application root.</p>
<p>Alternatively, it is possible to pass in an Authen::Htpasswd object here, and this will be used as the htpasswd file.</p> <h3>user_class</h3>
<p>Change the user class which this store returns. Defaults to Catalyst::Authentication::Store::Htpasswd::User. This can be used to add additional functionality to the user class by sub-classing it, but will not normally be needed.</p> <h3>user_field</h3>
<p>Change the field that the username is found in in the information passed into the call to &quot;$c-&gt;authenticate()&quot;.</p>
<p>This defaults to <i> username </i>, and generally you should be able to use the module as shown in the synopsis, however if you need a different field name then this setting can change the default.</p>
<p>Example:</p>

<pre>    __PACKAGE__-&gt;config( authentication =&gt; { realms =&gt; { test =&gt; {
                    store =&gt; {
                        class =&gt; 'Htpasswd',
                        user_field =&gt; 'email_address',
                    },
    }}});
    # Later in your code
    $c-&gt;authenticate({ email_address =&gt; $c-&gt;req-&gt;param(&quot;email&quot;), password =&gt; $c-&gt;req-&gt;param(&quot;password&quot;) });
</pre> <h2>SEE ALSO</h2>
<p>Authen::Htpasswd.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Catalyst-Authentication-Store-Htpasswd&gt; (or bug-Catalyst-Authentication-Store-Htpasswd@rt.cpan.org &lt;mailto:bug-Catalyst-Authentication-Store-Htpasswd@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.scsys.co.uk/cgi-bin/mailman/listinfo/catalyst&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#catalyst&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#catalyst&gt;.</p> <h2>AUTHOR</h2>
<p>XXXX XXX'XX (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>David Kamholz &lt;dkamholz@cpan.org&gt;</li> <li>Tomas Doran &lt;bobtfish@bobtfish.net&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Tom Bloor &lt;t.bloor@shadowcat.co.uk&gt;</li> <li>Christopher Hoskin &lt;christopher.hoskin@gmail.com&gt;</li> <li>Ilmari Vacklin &lt;ilmari.vacklin@cs.helsinki.fi&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2005 by XXXX XXX'XX (Yuval Kogman).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

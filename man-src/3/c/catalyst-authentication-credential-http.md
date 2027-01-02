---
title: "Catalyst::Authentication::Credential::HTTP(3)"
name: "catalyst-authentication-credential-http"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-authentication-credential-http/"
description: "Catalyst::Authentication::Credential::HTTP – HTTP Basic and Digest authentication for Catalyst"
---

<p>Catalyst::Authentication::Credential::HTTP – HTTP Basic and Digest authentication for Catalyst</p> <h2>VERSION</h2>
<p>version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catalyst qw/
        Authentication
    /;
    __PACKAGE__-&gt;config( authentication =&gt; {
        default_realm =&gt; 'example',
        realms =&gt; {
            example =&gt; {
                credential =&gt; {
                    class =&gt; 'HTTP',
                    type  =&gt; 'any', # or 'digest' or 'basic'
                    password_type  =&gt; 'clear',
                    password_field =&gt; 'password'
                },
                store =&gt; {
                    class =&gt; 'Minimal',
                    users =&gt; {
                        Mufasa =&gt; { password =&gt; "Circle Of Life", },
                    },
                },
            },
        }
    });
    sub foo : Local {
        my ( $self, $c ) = @_;
        $c-&gt;authenticate({}, "example");
        # either user gets authenticated or 401 is sent
        # Note that the authentication realm sent to the client (in the
        # RFC 2617 sense) is overridden here, but this *does not*
        # effect the Catalyst::Authentication::Realm used for
        # authentication - to do that, you need
        # $c-&gt;authenticate({}, 'otherrealm')
        do_stuff();
    }
    sub always_auth : Local {
        my ( $self, $c ) = @_;
        # Force authorization headers onto the response so that the user
        # is asked again for authentication, even if they successfully
        # authenticated.
        my $realm = $c-&gt;get_auth_realm('example');
        $realm-&gt;credential-&gt;authorization_required_response($c, $realm);
    }
    # with ACL plugin
    __PACKAGE__-&gt;deny_access_unless("/path", sub { $_[0]-&gt;authenticate });</code></pre><h2>DESCRIPTION</h2>
<p>This module lets you use HTTP authentication with Catalyst::Plugin::Authentication. Both basic and digest authentication are currently supported.</p>
<p>When authentication is required, this module sets a status of 401, and the body of the response to 'Authorization required.'. To override this and set your own content, check for the $c-&gt;res-&gt;status == 401 in your &quot;end&quot; action, and change the body accordingly.</p> <h3>TERMS</h3>
<dl> 
<dt>Nonce</dt> 
<dd>A nonce is a one-time value sent with each digest authentication request header. The value must always be unique, so per default the last value of the nonce is kept using Catalyst::Plugin::Cache. To change this behaviour, override the &quot;store_digest_authorization_nonce&quot; and &quot;get_digest_authorization_nonce&quot; methods as shown below.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>new $config, $c, $realm</dt> 
<dd>Simple constructor.</dd> 
<dt>init</dt> 
<dd>Validates that $config is ok.</dd> 
<dt>authenticate $c, $realm, \%auth_info</dt> 
<dd>Tries to authenticate the user, and if that fails calls &quot;authorization_required_response&quot; and detaches the current action call stack. <p>Looks inside &quot;$c-&gt;request-&gt;headers&quot; and processes the digest and basic (badly named) authorization header.</p> <p>This will only try the methods set in the configuration. First digest, then basic.</p> <p>The %auth_info hash can contain a number of keys which control the authentication behaviour:</p> </dd>
</dl> <dl> 
<dt>realm</dt> 
<dd>Sets the HTTP authentication realm presented to the client. Note this does not alter the Catalyst::Authentication::Realm object used for the authentication.</dd> 
<dt>domain</dt> 
<dd>Array reference to domains used to build the authorization headers. <p>This list of domains defines the protection space. If a domain URI is an absolute path (starts with /), it is relative to the root URL of the server being accessed. An absolute URI in this list may refer to a different server than the one being accessed.</p> <p>The client will use this list to determine the set of URIs for which the same authentication information may be sent.</p> <p>If this is omitted or its value is empty, the client will assume that the protection space consists of all URIs on the responding server.</p> <p>Therefore, if your application is not hosted at the root of this domain, and you want to prevent the authentication credentials for this application being sent to any other applications. then you should use the <i>use_uri_for</i> configuration option, and pass a domain of <i>/</i>.</p> </dd>
</dl> 
<dl> 
<dt>authenticate_basic $c, $realm, \%auth_info</dt> 
<dd>Performs HTTP basic authentication.</dd> 
<dt>authenticate_digest $c, $realm, \%auth_info</dt> 
<dd>Performs HTTP digest authentication. <p>The password_type <b>must</b> be <i>clear</i> for digest authentication to succeed. If you do not want to store your user passwords as clear text, you may instead store the MD5 digest in hex of the string '$username:$realm:$password'.</p> <p>Catalyst::Plugin::Cache is used for persistent storage of the nonce values (see &quot;Nonce&quot;). It must be loaded in your application, unless you override the &quot;store_digest_authorization_nonce&quot; and &quot;get_digest_authorization_nonce&quot; methods as shown below.</p> <p>Takes an additional parameter of <i>algorithm</i>, the possible values of which are 'MD5' (the default) and 'MD5-sess'. For more information about 'MD5-sess', see section 3.2.2.2 in RFC 2617.</p> </dd> 
<dt>authorization_required_response $c, $realm, \%auth_info</dt> 
<dd>Sets &quot;$c-&gt;response&quot; to the correct status code, and adds the correct header to demand authentication data from the user agent. <p>Typically used by &quot;authenticate&quot;, but may be invoked manually.</p> <p>%opts can contain &quot;domain&quot; and &quot;algorithm&quot;, which are used to build %the digest header.</p> </dd> 
<dt>store_digest_authorization_nonce $c, $key, $nonce</dt> 
 
<dt>get_digest_authorization_nonce $c, $key</dt> 
<dd>Set or get the $nonce object used by the digest auth mode. <p>You may override these methods. By default they will call &quot;get&quot; and &quot;set&quot; on &quot;$c-&gt;cache&quot;.</p> </dd> 
<dt>authentication_failed</dt> 
<dd>Sets the 401 response and calls &quot;$ctx-&gt;detach&quot;.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>All configuration is stored in &quot;YourApp-&gt;config('Plugin::Authentication' =&gt; { yourrealm =&gt; { credential =&gt; { class =&gt; 'HTTP', %config } } }&quot;.</p>
<p>This should be a hash, and it can contain the following entries:</p>
<dl> 
<dt>type</dt> 
<dd>Can be either &quot;any&quot; (the default), &quot;basic&quot; or &quot;digest&quot;. <p>This controls &quot;authorization_required_response&quot; and &quot;authenticate&quot;, but not the &quot;manual&quot; methods.</p> </dd> 
<dt>authorization_required_message</dt> 
<dd>Set this to a string to override the default body content &quot;Authorization required.&quot;, or set to undef to suppress body content being generated.</dd> 
<dt>password_type</dt> 
<dd>The type of password returned by the user object. Same usage as in Catalyst::Authentication::Credential::Password</dd> 
<dt>password_field</dt> 
<dd>The name of accessor used to retrieve the value of the password field from the user object. Same usage as in Catalyst::Authentication::Credential::Password</dd> 
<dt>username_field</dt> 
<dd>The field name that the user's username is mapped into when finding the user from the realm. Defaults to 'username'.</dd> 
<dt>use_uri_for</dt> 
<dd>If this configuration key has a true value, then the domain(s) for the authorization header will be run through $c-&gt;<b>uri_for()</b>. Use this configuration option if your application is not running at the root of your domain, and you want to ensure that authentication credentials from your application are not shared with other applications on the same server.</dd> 
<dt>require_ssl</dt> 
<dd>If this configuration key has a true value then authentication will be denied (and a 401 issued in normal circumstances) unless the request is via https.</dd> 
<dt>no_unprompted_authorization_required</dt> 
<dd>Causes authentication to fail as normal modules do, without calling &quot;$c-&gt;detach&quot;. This means that the basic auth credential can be used as part of the progressive realm. <p>However use like this is probably not optimum it also means that users in browsers ill never get a HTTP authenticate dialogue box (unless you manually return a 401 response in your application), and even some automated user agents (for APIs) will not send the Authorization header without specific manipulation of the request headers.</p> </dd> 
<dt>broken_dotnet_digest_without_query_string</dt> 
<dd>Enables support for .NET (or other similarly broken clients), which fails to include the query string in the uri in the digest Authorization header, contrary to rfc2617. <p>This option has no effect on clients that include the query string; they will continue to work as normal.</p> </dd>
</dl> <h2>RESTRICTIONS</h2>
<p>When using digest authentication, this module will only work together with authentication stores whose User objects have a &quot;password&quot; method that returns the plain-text password. It will not work together with Catalyst::Authentication::Store::Htpasswd, or Catalyst::Authentication::Store::DBIC stores whose &quot;password&quot; methods return a hashed or salted version of the password.</p> <h2>SEE ALSO</h2>
<p>RFC 2617 (or its successors), Catalyst::Plugin::Cache, Catalyst::Plugin::Authentication</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Catalyst-Authentication-Credential-HTTP&gt; (or bug-Catalyst-Authentication-Credential-HTTP@rt.cpan.org &lt;mailto:bug-Catalyst-Authentication-Credential-HTTP@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.scsys.co.uk/cgi-bin/mailman/listinfo/catalyst&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#catalyst&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#catalyst&gt;.</p> <h2>AUTHOR</h2>
<p>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Tomas Doran &lt;bobtfish@bobtfish.net&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Sascha Kiefer &lt;esskar@cpan.org&gt;</li> <li>Alexander Hartmaier &lt;abraxxa@cpan.org&gt;</li> <li>Devin Austin &lt;devin.austin@gmail.com&gt;</li> <li>Jess Robinson &lt;cpan@desert-island.me.uk&gt;</li> <li>Ronald J Kimball &lt;rjk@linguist.dartmouth.edu&gt;</li> <li>Ronald J Kimball &lt;rjk@tamias.net&gt;</li> <li>Tomas Doran &lt;tdoran@yelp.com&gt;</li> <li>Ton Voon &lt;ton.voon@opsera.com&gt;</li> <li>Brian Cassidy &lt;bricas@cpan.org&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Jonathan Rockway &lt;jon@jrock.us&gt;</li> <li>J. Shirley &lt;jshirley+cpan@gmail.com&gt;</li> <li>Robert Rothenberg &lt;rrwo@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2006 by יובל קוג'מן (Yuval Kogman).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

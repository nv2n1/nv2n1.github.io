---
title: "Catalyst::Authentication::Credential::Password(3)"
name: "catalyst-authentication-credential-password"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-authentication-credential-password/"
description: "Catalyst::Authentication::Credential::Password – Authenticate a user with a password."
---

<p>Catalyst::Authentication::Credential::Password – Authenticate a user with a password.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catalyst qw/
      Authentication
      /;
    package MyApp::Controller::Auth;
    sub login : Local {
        my ( $self, $c ) = @_;
        $c-&gt;authenticate( { username =&gt; $c-&gt;req-&gt;param('username'),
                            password =&gt; $c-&gt;req-&gt;param('password') });
    }</code></pre><h2>DESCRIPTION</h2>
<p>This authentication credential checker takes authentication information (most often a username) and a password, and attempts to validate the password provided against the user retrieved from the store.</p> <h2>CONFIGURATION</h2>
<pre>    # example
    __PACKAGE__-&gt;config('Plugin::Authentication' =&gt;
                {
                    default_realm =&gt; 'members',
                    realms =&gt; {
                        members =&gt; {
                            credential =&gt; {
                                class =&gt; 'Password',
                                password_field =&gt; 'password',
                                password_type =&gt; 'hashed',
                                password_hash_type =&gt; 'SHA-1'
                            },
                            ...
</pre>
<p>The password module is capable of working with several different password encryption/hashing algorithms. The one the module uses is determined by the credential configuration.</p>
<p>Those who have used Catalyst::Plugin::Authentication prior to the 0.10 release should note that the password field and type information is no longer part of the store configuration and is now part of the Password credential configuration.</p>
<dl> 
<dt>class</dt> 
<dd>The classname used for Credential. This is part of Catalyst::Plugin::Authentication and is the method by which Catalyst::Authentication::Credential::Password is loaded as the credential validator. For this module to be used, this must be set to 'Password'.</dd> 
<dt>password_field</dt> 
<dd>The field in the user object that contains the password. This will vary depending on the storage class used, but is most likely something like 'password'. In fact, this is so common that if this is left out of the config, it defaults to 'password'. This field is obtained from the user object using the <b>get()</b> method. Essentially: $user-&gt;get('passwordfieldname'); <b>NOTE</b> If the password_field is something other than 'password', you must be sure to use that same field name when calling $c-&gt;<b>authenticate()</b>.</dd> 
<dt>password_type</dt> 
<dd>This sets the password type. Often passwords are stored in crypted or hashed formats. In order for the password module to verify the plaintext password passed in, it must be told what format the password will be in when it is retrieved from the user object. The supported options are:</dd>
</dl> <dl> 
<dt>none</dt> 
<dd>No password check is done. An attempt is made to retrieve the user based on the information provided in the $c-&gt;<b>authenticate()</b> call. If a user is found, authentication is considered to be successful.</dd> 
<dt>clear</dt> 
<dd>The password in user is in clear text and will be compared directly.</dd> 
<dt>self_check</dt> 
<dd>This option indicates that the password should be passed to the <b>check_password()</b> routine on the user object returned from the store.</dd> 
<dt>crypted</dt> 
<dd>The password in user is in UNIX crypt hashed format.</dd> 
<dt>salted_hash</dt> 
<dd>The password in user is in salted hash format, and will be validated using Crypt::SaltedHash. If this password type is selected, you should also provide the <b>password_salt_len</b> config element to define the salt length.</dd> 
<dt>hashed</dt> 
<dd>If the user object supports hashed passwords, they will be used in conjunction with Digest. The following config elements affect the hashed configuration:</dd>
</dl> <dl> 
<dt>password_hash_type</dt> 
<dd>The hash type used, passed directly to &quot;new&quot; in Digest.</dd> 
<dt>password_pre_salt</dt> 
<dd>Any pre-salt data to be passed to &quot;add&quot; in Digest before processing the password.</dd> 
<dt>password_post_salt</dt> 
<dd>Any post-salt data to be passed to &quot;add&quot; in Digest after processing the password.</dd>
</dl>   <h2>USAGE</h2>
<p>The Password credential module is very simple to use. Once configured as indicated above, authenticating using this module is simply a matter of calling $c-&gt;<b>authenticate()</b> with an authinfo hashref that includes the <b>password</b> element. The password element should contain the password supplied by the user to be authenticated, in clear text. The other information supplied in the auth hash is ignored by the Password module, and simply passed to the auth store to be used to retrieve the user. An example call follows:</p>

<pre>    if ($c-&gt;authenticate({ username =&gt; $username,
                           password =&gt; $password} )) {
        # authentication successful
    } else {
        # authentication failed
    }
</pre> <h2>METHODS</h2>
<p>There are no publicly exported routines in the Password module (or indeed in most credential modules.) However, below is a description of the routines required by Catalyst::Plugin::Authentication for all credential modules.</p> <h3>new( $config, $app, $realm )</h3>
<p>Instantiate a new Password object using the configuration hash provided in $config. A reference to the application is provided as the second argument. Note to credential module authors: <b>new()</b> is called during the application's plugin setup phase, which is before the application specific controllers are loaded. The practical upshot of this is that things like $c-&gt;model(...) will not function as expected.</p> <h3>authenticate( $authinfo, $c )</h3>
<p>Try to log a user in, receives a hashref containing authentication information as the first argument, and the current context as the second.</p> <h3>check_password( )</h3>

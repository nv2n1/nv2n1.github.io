---
title: "Catalyst::Authentication::Credential::Remote(3)"
name: "catalyst-authentication-credential-remote"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-authentication-credential-remote/"
description: "Catalyst::Authentication::Credential::Remote – Let the webserver (e.g. Apache) authenticate Catalyst application users"
---

<p>Catalyst::Authentication::Credential::Remote – Let the webserver (e.g. Apache) authenticate Catalyst application users</p> <h2>SYNOPSIS</h2>
<pre><code>    # in your MyApp.pm
    __PACKAGE__-&gt;config(
        'Plugin::Authentication' =&gt; {
            default_realm =&gt; 'remoterealm',
            realms =&gt; {
                remoterealm =&gt; {
                    credential =&gt; {
                        class        =&gt; 'Remote',
                        allow_regexp =&gt; '^(user.*|admin|guest)$',
                        deny_regexp  =&gt; 'test',
                    },
                    store =&gt; {
                        class =&gt; 'Null',
                        # if you want to have some additional user attributes
                        # like user roles, user full name etc. you can specify
                        # here the store where you keep this data
                    }
                },
            },
        },
        
    );
    
    # in your Controller/Root.pm you can implement "auto-login" in this way
    sub begin : Private {
        my ( $self, $c ) = @_;        
        unless ($c-&gt;user_exists) {
            # authenticate() for this module does not need any user info
            # as the username is taken from $c-&gt;req-&gt;remote_user and
            # password is not needed     
            unless ($c-&gt;authenticate( {} )) {
              # return 403 forbidden or kick out the user in other way
            };
        }   
    }
    # or you can implement in any controller an ordinary login action like this
    sub login : Global {
        my ( $self, $c ) = @_;
        $c-&gt;authenticate( {} );
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module allows you to authenticate the users of your Catalyst application on underlaying webserver. The complete list of authentication method available via this module depends just on what your webserver (e.g. Apache, IIS, Lighttpd) is able to handle.</p>
<p>Besides the common methods like HTTP Basic and Digest authentication you can also use sophisticated ones like so called &quot;integrated authentication&quot; via NTLM or Kerberos (popular in corporate intranet applications running in Windows Active Directory environment) or even the SSL authentication when users authenticate themself using their client SSL certificates.</p>
<p>The main idea of this module is based on a fact that webserver passes the name of authenticated user into Catalyst application as REMOTE_USER variable (or in case of SSL client authentication in other variables like SSL_CLIENT_S_DN on Apache + mod_ssl) - from this point referenced as WEBUSER. This module simply takes this value - perfoms some optional checks (see below) - and if everything is OK the WEBUSER is declared as authenticated on Catalyst level. In fact this module does not perform any check for password or other credential; it simply believes the webserver that user was properly authenticated.</p> <h2>CONFIG</h2> <h3>class</h3>
<p>This config item is <b>REQUIRED</b>.</p>
<p><b>class</b> is part of the core Catalyst::Plugin::Authentication module, it contains the class name of the store to be used.</p>
<p>The classname used for Credential. This is part of Catalyst::Plugin::Authentication and is the method by which Catalyst::Authentication::Credential::Remote is loaded as the credential validator. For this module to be used, this must be set to 'Remote'.</p> <h3>source</h3>
<p>This config item is <b>OPTIONAL</b> - default is REMOTE_USER.</p>
<p><b>source</b> contains a name of a variable passed from webserver that contains the user identification.</p>
<p>Supported values: REMOTE_USER, SSL_CLIENT_*, CERT_*, AUTH_USER</p>
<p><b>BEWARE:</b> Support for using different variables than REMOTE_USER does not work properly with Catalyst 5.8004 and before (if you want details see source code).</p>
<p>Note1: Apache + mod_ssl uses SSL_CLIENT_S_DN, SSL_CLIENT_S_DN_* etc. (has to be enabled by 'SSLOption +StdEnvVars') or you can also let Apache make a copy of this value into REMOTE_USER (Apache option 'SSLUserName SSL_CLIENT_S_DN').</p>
<p>Note2: Microsoft IIS uses CERT_SUBJECT, CERT_SERIALNUMBER etc. for storing info about client authenticated via SSL certificate. AUTH_USER on IIS seems to have the same value as REMOTE_USER (but there might be some differences I am not aware of).</p> <h3>deny_regexp</h3>
<p>This config item is <b>OPTIONAL</b> - no default value.</p>
<p><b>deny_regexp</b> contains a regular expression used for check against WEBUSER (see details below)</p> <h3>allow_regexp</h3>
<p>This config item is <b>OPTIONAL</b> - no default value.</p>
<p><b>deny_regexp</b> contains a regular expression used for check against WEBUSER.</p>
<p>Allow/deny checking of WEBUSER values goes in this way:</p>
<p>1) If <b>deny_regexp</b> is defined and WEBUSER matches deny_regexp then authentication FAILS otherwise continues with next step. If deny_regexp is not defined or is an empty string we skip this step.</p>
<p>2) If <b>allow_regexp</b> is defined and WEBUSER matches allow_regexp then authentication PASSES otherwise FAILS. If allow_regexp is not defined or is an empty string we skip this step.</p>
<p>The order deny-allow is fixed.</p> <h3>cutname_regexp</h3>
<p>This config item is <b>OPTIONAL</b> - no default value.</p>
<p>If param <b>cutname_regexp</b> is specified we try to cut the final usename passed to Catalyst application as a substring from WEBUSER. This is useful for example in case of SSL authentication when WEBUSER looks like this 'CN=john, OU=Unit Name, O=Company, C=CZ' - from this format we can simply cut pure usename by cutname_regexp set to 'CN=(.*), OU=Unit Name, O=Company, C=CZ'.</p>
<p>Substring is always taken as '$1' regexp substring. If WEBUSER does not match cutname_regexp at all or if '$1' regexp substring is empty we pass the original WEBUSER value (without cutting) to Catalyst application.</p> <h3>username_field</h3>
<p>This config item is <b>OPTIONAL</b> - default is <i>username</i></p>
<p>The key name in the authinfo hash that the user's username is mapped into. This is useful for using a store which requires a specific unusual field name for the username. The username is additionally mapped onto the <i>id</i> key.</p> <h2>METHODS</h2> <h3>new ( $config, $app, $realm )</h3>
<p>Instantiate a new Catalyst::Authentication::Credential::Remote object using the configuration hash provided in $config. In case of invalid value of any configuration parameter (e.g. invalid regular expression) throws an exception.</p> <h3>authenticate ( $realm, $authinfo )</h3>
<p>Takes the username form WEBUSER set by webserver, performs additional checks using optional allow_regexp/deny_regexp configuration params, optionaly takes substring from WEBUSER and the sets the resulting value as a Catalyst username.</p> <h2>COMPATIBILITY</h2>
<p>It is <b>strongly recommended</b> to use this module with Catalyst 5.80005 and above as previous versions have some bugs related to $c-&gt;engine-&gt;env and do not support $c-&gt;req-&gt;remote_user.</p>
<p>This module tries some workarounds when it detects an older version and should work as well.</p> <h2>USING WITH A REVERSE PROXY</h2>
<p>If you are using a reverse proxy, then the WEBUSER will not be directly accessible by the Catalyst server. To use remote authentication, you will have to modify the web server to set a header containing the WEBUSER. You would then need to modify the PSGI configuration to map the header back to the WEBUSER variable.</p>
<p>For example, in Apache you would add the configuration</p>

<pre>  RequestHeader unset X-Forwarded-User
  RewriteEngine On
  RewriteCond %{LA-U:REMOTE_USER} (.+)
  RewriteRule . - [E=RU:%1]
  RequestHeader set X-Forwarded-User %{RU}e
</pre>
<p>You then need to create a Plack::Middleware module to map the header back to the WEBUSER:</p>

<pre>  package Plack::Middleware::MyRemote;
  use parent qw( Plack::Middleware );
  use Plack::Util;
  sub call {
      my ($self, $env) = @_;
      my $user = $env-&gt;{HTTP_X_FORWARDED_USER} // &quot;&quot;;
      $env-&gt;{REMOTE_USER} = $user
        if ($user &amp;&amp; ($user ne '(null)'));
      my $res = $self-&gt;app-&gt;($env);
      return $res;
  }
  1;
</pre>
<p>Finally, you need to modify <i>myapp.psgi</i> to use the custom middleware:</p>

<pre>  use strict;
  use warnings;
  use MyApp;
  use Plack::Builder;
  my $app = Drain-&gt;apply_default_middlewares(Drain-&gt;psgi_app);
  builder {
     enable &quot;Plack::Middleware::MyRemote&quot;;
     $app;
  };
</pre>

---
title: "Net::OAuth2::AuthorizationServer::Manual(3)"
name: "net-oauth2-authorizationserver-manual"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-oauth2-authorizationserver-manual/"
description: "Net::OAuth2::AuthorizationServer::Manual – How to use Net::OAuth2::AuthorizationServer"
---

<p>Net::OAuth2::AuthorizationServer::Manual – How to use Net::OAuth2::AuthorizationServer</p> <h2>DESCRIPTION</h2>
<p>The modules within the Net::OAuth2::AuthorizationServer namespace implement the various OAuth2 grant type flows. Each module implements a specific grant flow and is designed to &quot;just work&quot; with minimal detail and effort.</p>
<p>However there are some limitations in using the grant modules in a minimal way, such as inability to store tokens across restarts or multi-proc and losing tokens over a restart. You can get around these limitations by supplying a &quot;jwt_secret&quot; or by supplying your own overrides. The overrides are detailed in the &quot;CALLBACK FUNCTIONS&quot; section below - each grant module's docs lists the supported callback functions.</p>
<p>If you would still like to use the grant modules in an easy way, but also have tokens persistent across restarts and shared between multi processes then you can supply a jwt_secret. What you lose when doing this is the ability for tokens to be revoked. You could implement the verify_auth_code and verify_access_token methods to handle the revoking in your app. So that would be halfway between the &quot;simple&quot; and the &quot;realistic&quot; way. &quot;CLIENT SECRET, TOKEN SECURITY, AND JWT&quot; has more detail about JWTs.</p> <h2>WHICH GRANT TYPE SHOULD I USE?</h2>
<p>You are advised to read &lt;https://tools.ietf.org/html/rfc6749&gt; and figure that out depending on your needs, but to simplify - if you are implementing an app server and need to give out access tokens you should be using the &quot;Authorization Code Grant&quot; as this is the most secure flow. If you need to do a call from javascript then the &quot;Implicit Grant&quot; is probably what you need. You should <b>not</b> use the &quot;Password Grant&quot; or &quot;Client Credentials Grant&quot; unless your client/server apps are non-public facing or you <b>really</b> know what you are doing.</p>
<p>The &quot;Authorization Code Grant&quot; is used to obtain both access tokens and refresh tokens and is optimized for confidential clients. Since this is a redirection-based flow, the client must be capable of interacting with the resource owner's user-agent (typically a web browser) and capable of receiving incoming requests (via redirection) from the authorization server.</p>
<p>The &quot;Implicit Grant&quot; is used to obtain access tokens (it does not support the issuance of refresh tokens) and is optimized for public clients known to operate a particular redirection URI. These clients are typically implemented in a browser using a scripting language such as JavaScript.</p>
<p>The &quot;Password Grant&quot; type MUST NOT be used according to recent draft RFC &lt;https://tools.ietf.org/html/draft-ietf-oauth-security-topics-15&gt;</p>
<p>The &quot;Client Credentials Grant&quot; can request an access token using only its client credentials (or other supported means of authentication) when the client is requesting access to the protected resources under its control, or those of another resource owner that have been previously arranged with the authorization server.</p> <h2>CONSTRUCTOR ARGUMENTS</h2>
<p>The following are accepted by all grant types</p> <h3>clients</h3>
<p>A hashref of client details keyed like so:</p>

<pre>  clients =&gt; {
    $client_id =&gt; {
      client_secret =&gt; $client_secret,
      redirect_uri  =&gt; $redirect_uri,  # in the case of &quot;Implicit Grant&quot;
      scopes        =&gt; {
        eat       =&gt; 1,
        drink     =&gt; 0,
        sleep     =&gt; 1,
      },
    },
  },
</pre>
<p>Note that setting a client_secret implies either &quot;Authorization Code Grant&quot; or &quot;Client Credentials Grant&quot;. if this is not set then &quot;Implicit Grant&quot; is implied (that has an optional redirect_uri parameter)</p>
<p>Note the clients config is not required if you add all of the necessary callback functions detailed below, but is necessary for running the grant types in their simplest form (when there are *no* callbacks provided)</p> <h3>users</h3>
<p>In the case of the &quot;Password Grant&quot; you should supply a hash of user to password mappings as well as the above client details:</p>

<pre>        users =&gt; {
                test_user =&gt; 'reallyletmein',
        }
</pre>
<p>Again, the users config is not required if you add all of the necessary callback functions detailed below.</p> <h3>jwt_secret</h3>
<p>This is optional. If set JWTs will be returned for the auth codes, access, and refresh tokens. JWTs allow you to validate tokens without doing a db lookup, but there are certain considerations (see &quot;CLIENT SECRET, TOKEN SECURITY, AND JWT&quot;)</p> <h3>jwt_algorithm</h3>
<p>This is optional, and sets the algorithm used in the creation of JWTs (see &quot;CLIENT SECRET, TOKEN SECURITY, AND JWT&quot;)</p> <h3>jwt_encoding</h3>
<p>This is optional, and sets the encoding used in the creation of JWTs (see &quot;CLIENT SECRET, TOKEN SECURITY, AND JWT&quot;)</p> <h3>access_token_ttl</h3>
<p>The validity period of the generated access token in seconds. Defaults to 3600 seconds (1 hour)</p> <h2>CALLBACK FUNCTIONS</h2>
<p>These are the callbacks necessary to use the grant modules in a more realistic way, and are required to make the auth code, access token, refresh token, etc available across several processes and persistent.</p>
<p>They should be passed to the grant module constructor, each should be a reference to a subroutine:</p>

<pre>  my $Grant = Net::OAuth2::AuthorizationServer::AuthorizationCodeGrant-&gt;new(
    ...
    confirm_by_resource_owner_cb =&gt; \&amp;your_subroutine,
  );
</pre>
<p>The examples below use monogodb (a db helper returns a MongoDB::Database object) for the code that would be bespoke to your application - such as finding access codes in the database, and so on. You can refer to the tests in t/ and examples in examples/ in this distribution for how it could be done and to actually play around with the code both in a browser and on the command line.</p>
<p>The examples below are also using a &quot;mojo_controller&quot; object within the args hash passed to the callbacks - you can pass any extra keys/values you want within the args hash so you can do the necessary things (e.g. logging) along with the required args</p> <h3>confirm_by_resource_owner_cb</h3>
<p>A callback to tell the grant module if the Resource Owner allowed or denied access to the Resource Server by the Client. The args hash should contain the client id, and an array reference of scopes requested by the client.</p>
<p>The callback should return a list with three elements. The first element is 1 if access is allowed, 0 if access is not allowed, otherwise undef if the flow was interrupted (e.g. calling redirect in a controller). The second element should be the error message in the case of problems with the confirmation of the scopes. The third element should be an array reference of scopes as the user may choose to modify the list of requested scopes when confirming them.</p>

<pre>  my $resource_owner_confirm_scopes_sub = sub {
    my ( %args ) = @_;
    my ( $obj,$client_id,$scopes_ref,$redirect_uri,$response_type )
        = @args{ qw/ mojo_controller client_id scopes redirect_uri response_type / };
    my $error;
    my $is_allowed = $obj-&gt;flash( &quot;oauth_${client_id}&quot; );
    # if user hasn't yet allowed the client access, or if they denied
    # access last time, we check [again] with the user for access
    if ( ! $is_allowed ) {
      $obj-&gt;flash( client_id =&gt; $client_id );
      $obj-&gt;flash( scopes    =&gt; $scopes_ref );
      # we need to redirect back to the /oauth/authorize route after
      # confirm/deny by resource owner (with the original params)
      my $uri = join( '?',$obj-&gt;url_for('current'),$obj-&gt;url_with-&gt;query );
      $obj-&gt;flash( 'redirect_after_login' =&gt; $uri );
      $obj-&gt;redirect_to( '/oauth/confirm_scopes' );
    }
    return ( $is_allowed,$error,$scopes_ref );
  };
</pre>
<p>Note that you need to pass on the current url (with query) so it can be returned to after the user has confirmed/denied access, and the confirm/deny result is stored in the flash (this could be stored in the user session if you do not want the user to confirm/deny every single time the Client requests access). Also note the caveat regarding flash and Path as documented above (login_resource_owner)</p> <h3>login_resource_owner_cb</h3>
<p>A callback to tell the grant module if the Resource Owner is logged in. You can pass a hash of arguments should you need to do anything within the callback It should return 1 if the Resource Owner is logged in, otherwise it should do the required things to login the resource owner (e.g. redirect) and return 0:</p>

<pre>  my $resource_owner_logged_in_sub = sub {
    my ( %args ) = @_;
    my $c = $args{mojo_controller};
    if ( ! $c-&gt;session( 'logged_in' ) ) {
      # we need to redirect back to the /oauth/authorize route after
      # login (with the original params)
      my $uri = join( '?',$c-&gt;url_for('current'),$c-&gt;url_with-&gt;query );
      $c-&gt;flash( 'redirect_after_login' =&gt; $uri );
      $c-&gt;redirect_to( '/oauth/login' );
      return 0;
    }
    return 1;
  };
</pre>
<p>Note that you need to pass on the current url (with query) so it can be returned to after the user has logged in. You can see that the flash is in use here - be aware that the default routes (if you don't pass them to grant module constructor) for authorize and access_token are under /oauth/ so it is possible that the flash may have a Path of /oauth/ - the consequence of this is that if your login route is under a different path (likely) you will not be able to access the value you set in the flash. The solution to this? Simply create another route under /oauth/ (so in this case /oauth/login) that points to the same route as the /login route</p> <h3>verify_client_cb</h3>
<p>References: &lt;http://tools.ietf.org/html/rfc6749#section-4.1.1&gt;, &lt;http://tools.ietf.org/html/rfc6749#section-4.2.1&gt;, &lt;http://tools.ietf.org/html/rfc6749#section-4.3.1&gt;, &lt;http://tools.ietf.org/html/rfc6749#section-4.4.1&gt;,</p>
<p>A callback to verify if the <b>client</b> asking for authorization is known to the <b>authorization server</b> and allowed to get authorization for the passed scopes.</p>
<p>The args hash will always contain the <b>client id</b> and an array reference of <b>requested scopes</b>. Additionally for a ClientCredentials Grant the args hash will also contain the <b>client secret</b> or for an Implicit Grant <b>response type</b> and optionally <b>redirect uri</b> will be present, or for a Code Grant <b>response type</b> will be present.</p>
<p>The callback should return a list with three elements. The first element is either 1 or 0 to say that the client is allowed or disallowed, the second element should be the error message in the case of the client being disallowed and the third should be the amended scopes_ref denoting the allowed scopes after filtering by the client allowed scopes:</p>

<pre>  my $verify_client_sub = sub {
    my ( %args ) = @_;
    my ( $obj,$client_id,$scopes_ref,$client_secret,$redirect_uri,$response_type )
        = @args{ qw/ mojo_controller client_id scopes client_secret redirect_uri response_type / };
    if (my $client = $obj-&gt;db-&gt;get_collection( 'clients' )-&gt;find_one({ client_id =&gt; $client_id })) {
        my $client_scopes = [];
        # Check scopes
        foreach my $scope ( @{ $scopes_ref // [] } ) {
          if ( ! exists( $client-&gt;{scopes}{$scope} ) ) {
            return ( 0,'invalid_scope' );
          } elsif ( $client-&gt;{scopes}{$scope} ) {
            push @{$client_scopes}, $scope;
          }
        }
        # Implicit Grant Checks
        if ( $response_type &amp;&amp; $response_type eq 'token' ) {
          # If 'credentials' have been assigned Implicit Grant should be prevented, so check for secret
          return (0, 'unauthorized_grant') if $client-&gt;{'secret'};
          # Check redirect_uri
          return (0, 'access_denied') 
              if ($client-&gt;{'redirect_uri'} &amp;&amp; (!$redirect_uri || $redirect_uri ne $client-&gt;{'redirect_uri'});
        }
        # Credentials Grant Checks
        if ($client_secret &amp;&amp; $client_secret ne $client-&gt;{'secret'}) {
            return (0, 'access_denied');
        }
        return ( 1, undef, $client_scopes );
    }
    return ( 0,'unauthorized_client' );
  };
</pre> <h3>store_auth_code_cb</h3>
<p>A callback to allow you to store the generated authorization code. The args hash should contain the client id, the auth code validity period in seconds, the Client redirect URI, and a list of the scopes requested by the Client.</p>
<p>You should save the information to your data store, it can then be retrieved by the verify_auth_code callback for verification:</p>

<pre>  my $store_auth_code_sub = sub {
    my ( %args ) = @_;
    my ( $obj,$auth_code,$client_id,$expires_in,$uri,$scopes_ref ) =
        @args{qw/ mojo_controller auth_code client_id expires_in redirect_uri scopes / };
    my $auth_codes = $obj-&gt;db-&gt;get_collection( 'auth_codes' );
    my $id = $auth_codes-&gt;insert({
      auth_code    =&gt; $auth_code,
      client_id    =&gt; $client_id,
      user_id      =&gt; $obj-&gt;session( 'user_id' ),
      expires      =&gt; time + $expires_in,
      redirect_uri =&gt; $uri,
      scope        =&gt; { map { $_ =&gt; 1 } @{ $scopes_ref // [] } },
    });
    return;
  };
</pre> <h3>verify_auth_code_cb</h3>
<p>Reference: &lt;http://tools.ietf.org/html/rfc6749#section-4.1.3&gt;</p>
<p>A callback to verify the authorization code passed from the Client to the Authorization Server. The args hash should contain the client_id, the client_secret, the authorization code, and the redirect uri.</p>
<p>The callback should verify the authorization code using the rules defined in the reference RFC above, and return a list with 4 elements. The first element should be a client identifier (a scalar, or reference) in the case of a valid authorization code or 0 in the case of an invalid authorization code. The second element should be the error message in the case of an invalid authorization code. The third element should be a hash reference of scopes as requested by the client in the original call for an authorization code. The fourth element should be a user identifier:</p>

<pre>  my $verify_auth_code_sub = sub {
    my ( %args ) = @_;
    my ( $obj,$client_id,$client_secret,$auth_code,$uri )
        = @args{qw/ mojo_controller client_id client_secret auth_code redirect_uri / };
    my $auth_codes      = $obj-&gt;db-&gt;get_collection( 'auth_codes' );
    my $ac              = $auth_codes-&gt;find_one({
      client_id =&gt; $client_id,
      auth_code =&gt; $auth_code,
    });
    my $client = $obj-&gt;db-&gt;get_collection( 'clients' )
      -&gt;find_one({ client_id =&gt; $client_id });
    $client || return ( 0,'unauthorized_client' );
    if (
      ! $ac
      or $ac-&gt;{verified}
      or ( $uri ne $ac-&gt;{redirect_uri} )
      or ( $ac-&gt;{expires} &lt;= time )
      or ( $client_secret ne $client-&gt;{client_secret} )
    ) {
      if ( $ac-&gt;{verified} ) {
        # the auth code has been used before - we must revoke the auth code
        # and access tokens
        $auth_codes-&gt;remove({ auth_code =&gt; $auth_code });
        $obj-&gt;db-&gt;get_collection( 'access_tokens' )-&gt;remove({
          access_token =&gt; $ac-&gt;{access_token}
        });
      }
      return ( 0,'invalid_grant' );
    }
    # scopes are those that were requested in the authorization request, not
    # those stored in the client (i.e. what the auth request restricted scopes
    # to and not everything the client is capable of)
    my $scope = $ac-&gt;{scope};
    $auth_codes-&gt;update( $ac,{ verified =&gt; 1 } );
    return ( $client_id,undef,$scope,$ac-&gt;{user_id} );
  };
</pre> <h3>store_access_token_cb</h3>
<p>A callback to allow you to store the generated access and refresh tokens. The args hash should contain the client identifier as returned from the verify_auth_code callback, the authorization code, the access token, the refresh_token, the validity period in seconds, the scope returned from the verify_auth_code callback, and the old refresh token,</p>
<p>Note that the passed authorization code could be undefined, in which case the access token and refresh tokens were requested by the Client by the use of an existing refresh token, which will be passed as the old refresh token variable. In this case you should use the old refresh token to find out the previous access token and revoke the previous access and refresh tokens (this is *not* a hard requirement according to the OAuth spec, but I would recommend it).</p>
<p>The callback does not need to return anything.</p>
<p>You should save the information to your data store, it can then be retrieved by the verify_access_token callback for verification:</p>

<pre>  my $store_access_token_sub = sub {
    my ( %args ) = @_;
    my (
      $obj,$client,$auth_code,$access_token,$refresh_token,
      $expires_in,$scope,$old_refresh_token
    ) = @args{qw/
      mojo_controller client_id auth_code access_token
      refresh_token expires_in scopes old_refresh_token
    / };
    my $access_tokens  = $obj-&gt;db-&gt;get_collection( 'access_tokens' );
    my $refresh_tokens = $obj-&gt;db-&gt;get_collection( 'refresh_tokens' );
    my $user_id;
    if ( ! defined( $auth_code ) &amp;&amp; $old_refresh_token ) {
      # must have generated an access token via refresh token so revoke the old
      # access token and refresh token (also copy required data if missing)
      my $prev_rt = $obj-&gt;db-&gt;get_collection( 'refresh_tokens' )-&gt;find_one({
        refresh_token =&gt; $old_refresh_token,
      });
      my $prev_at = $obj-&gt;db-&gt;get_collection( 'access_tokens' )-&gt;find_one({
        access_token =&gt; $prev_rt-&gt;{access_token},
      });
      # access tokens can be revoked, whilst refresh tokens can remain so we
      # need to get the data from the refresh token as the access token may
      # no longer exist at the point that the refresh token is used
      $scope //= $prev_rt-&gt;{scope};
      $user_id = $prev_rt-&gt;{user_id};
      # need to revoke the access token
      $obj-&gt;db-&gt;get_collection( 'access_tokens' )
        -&gt;remove({ access_token =&gt; $prev_at-&gt;{access_token} });
    } else {
      $user_id = $obj-&gt;db-&gt;get_collection( 'auth_codes' )-&gt;find_one({
        auth_code =&gt; $auth_code,
      })-&gt;{user_id};
    }
    if ( ref( $client ) ) {
      $scope  = $client-&gt;{scope};
      $client = $client-&gt;{client_id};
    }
    # if the client has an existing refresh token we need to revoke it
    $refresh_tokens-&gt;remove({ client_id =&gt; $client, user_id =&gt; $user_id });
    $access_tokens-&gt;insert({
      access_token  =&gt; $access_token,
      scope         =&gt; $scope,
      expires       =&gt; time + $expires_in,
      refresh_token =&gt; $refresh_token,
      client_id     =&gt; $client,
      user_id       =&gt; $user_id,
    });
    $refresh_tokens-&gt;insert({
      refresh_token =&gt; $refresh_token,
      access_token  =&gt; $access_token,
      scope         =&gt; $scope,
      client_id     =&gt; $client,
      user_id       =&gt; $user_id,
    });
    return;
  };
</pre> <h3>verify_access_token_cb</h3>
<p>Reference: &lt;http://tools.ietf.org/html/rfc6749#section-7&gt;</p>
<p>A callback to verify the access token. The args hash should contain the access token, an optional reference to a list of the scopes and if the access_token is actually a refresh token. Note that the access token could be the refresh token, as this method is also called when the client uses the refresh token to get a new access token (in which case the value of the $is_refresh_token variable will be true).</p>
<p>The callback should verify the access code using the rules defined in the reference RFC above, and return false if the access token is not valid otherwise it should return something useful if the access token is valid - since this method is called by the call to $c-&gt;oauth you probably need to return a hash of details that the access token relates to (client id, user id, etc).</p>
<p>In the event of an invalid, expired, etc, access or refresh token you should return a list where the first element is 0 and the second contains the error message (almost certainly 'invalid_grant' in this case)</p>

<pre>  my $verify_access_token_sub = sub {
    my ( %args ) = @_;
    my ( $obj,$access_token,$scopes_ref,$is_refresh_token )
          = @args{qw/ mojo_controller access_token scopes is_refresh_token /};
    my $rt = $obj-&gt;db-&gt;get_collection( 'refresh_tokens' )-&gt;find_one({
      refresh_token =&gt; $access_token
    });
    if ( $is_refresh_token &amp;&amp; $rt ) {
      if ( $scopes_ref ) {
        foreach my $scope ( @{ $scopes_ref // [] } ) {
          if ( ! exists( $rt-&gt;{scope}{$scope} ) or ! $rt-&gt;{scope}{$scope} ) {
            return ( 0,'invalid_grant' )
          }
        }
      }
      # $rt contains client_id, user_id, etc
      return $rt;
    }
    elsif (
      my $at = $obj-&gt;db-&gt;get_collection( 'access_tokens' )-&gt;find_one({
        access_token =&gt; $access_token,
      })
    ) {
      if ( $at-&gt;{expires} &lt;= time ) {
        # need to revoke the access token
        $obj-&gt;db-&gt;get_collection( 'access_tokens' )
          -&gt;remove({ access_token =&gt; $access_token });
        return ( 0,'invalid_grant' )
      } elsif ( $scopes_ref ) {
        foreach my $scope ( @{ $scopes_ref // [] } ) {
          if ( ! exists( $at-&gt;{scope}{$scope} ) or ! $at-&gt;{scope}{$scope} ) {
            return ( 0,'invalid_grant' )
          }
        }
      }
      # $at contains client_id, user_id, etc
      return $at;
    }
    return ( 0,'invalid_grant' )
  };
</pre> <h3>verify_user_password_cb</h3>
<p>A callback to verify a username and password. The args hash should contain the client_id, client_secret, username, password, an optional reference to a list of the scopes.</p>
<p>The callback should verify client details and username + password and return a a hash list with 2 elements. The first element should a hash containing the client id if the client details + username is valid + scopes + username. The second element should be the error message in the case of bad credentials.</p>

<pre>  my $verify_user_password_sub = sub {
    my ( $self, %args ) = @_;
    my ( $obj, $client_id, $client_secret, $username, $password, $scopes ) =
      @args{ qw/ mojo_controller client_id client_secret username password scopes / };
    my $client = $obj-&gt;db-&gt;get_collection( 'clients' )
      -&gt;find_one({ client_id =&gt; $client_id });
    $client || return ( 0, 'unauthorized_client' );
    my $user = $obj-&gt;db-&gt;get_collection( 'users' )
      -&gt;find_one({ username =&gt; $username });
    if (
      ! $user
      or $client_secret ne $client-&gt;{client_secret}
      # some routine to check the password against hashed + salted
      or ! $obj-&gt;passwords_match( $user-&gt;{password},$password )
    ) {
      return ( 0, 'invalid_grant' );
    }
    else {
      return ({
          client_id =&gt; $client_id,
          scopes    =&gt; $scopes,
          username  =&gt; $username,
      });
    }
  };
</pre> <h2>PUTTING IT ALL TOGETHER</h2>
<p>Having defined the above callbacks, customized to your app/data store/etc, you can configuration the grant module. This example is using the Net::OAuth2::AuthorizationServer::AuthorizationCodeGrant:</p>

<pre>  my $Grant = Net::OAuth2::AuthorizationServer::AuthorizationCodeGrant-&gt;new(
    login_resource_owner_cb      =&gt; $resource_owner_logged_in_sub,
    confirm_by_resource_owner_cb =&gt; $resource_owner_confirm_scopes_sub,
    verify_client_cb             =&gt; $verify_client_sub,
    store_auth_code_cb           =&gt; $store_auth_code_sub,
    verify_auth_code_cb          =&gt; $verify_auth_code_sub,
    store_access_token_cb        =&gt; $store_access_token_sub,
    verify_access_token_cb       =&gt; $verify_access_token_sub,
  );
</pre>
<p>Note because we are using the verify_client_cb above we do not need to pass a hashref of clients - this will be handled in the verify_client_cb sub</p> <h2>SCOPES</h2>
<p>Access tokens can have the concept of &quot;scopes&quot;, which you can roughly translate to permissions/privileges on your application side. The RFC covers the details: &lt;https://tools.ietf.org/html/rfc6749#section-3.3&gt;. You've probably seen this in action when logging into a service using a social login option, you see a list of things the service would like to be able to do on your behalf and in most cases you are allowed to uncheck certain permissions from the list.</p>
<p>The various grant types supported by the modules in this distribution fully support the use of scopes and the important thing to note is that the various grant types (as used with no overrides) will validate any requested scopes against the configured scopes with the following logic:</p>

<pre>  1) If a scope is requested that the client is not configured to have (does
  not exist in the client's scope list) then &quot;invalid_scope&quot; will be returned
  2) If a scope is requested that the client is not configured to use (exists
  in the client's scope list but is set to false) then &quot;access_denied&quot; wil be
  returned
</pre>
<p>Note that this may change slightly as we figure out the best implementation for various use cases when no overrides are supplied.</p> <h2>CLIENT SECRET, TOKEN SECURITY, AND JWT</h2>
<p>The auth codes and access tokens generated by the grant modules should be unique. When jwt_secret is <b>not</b> supplied they are generated using a combination of the generation time (to microsecond precision) + <b>rand()</b> + a call to Crypt::PRNG's random_string function. These are then base64 encoded to make sure there are no problems with URL encoding.</p>
<p>If jwt_secret is set, which should be a strong secret, the tokens are created with the Crypt::JWT module and each token should contain a jti using a call to Crypt::PRNG's random_string function. You can decode the tokens, typically with Crypt::JWT, to get the information about the client and scopes - but you should not trust the token unless the signature matches.</p>
<p>If you wish to encrypt JWT, that is to say generate JWE tokens, you can set the jwt_encoding and jwt_algorithm attributes, these map respectively to the Crypt::JWT enc and alg attributes - see that module's POD for more info</p>
<p>As the JWT contains the client information and scopes you can, in theory, use this information to validate an auth code / access token / refresh token without doing a database lookup. However, it gets somewhat more complicated when you need to revoke tokens. For more information about JWTs and revoking tokens see &lt;https://auth0.com/blog/2015/03/10/blacklist-json-web-token-api-keys/&gt; and &lt;https://tools.ietf.org/html/rfc7519&gt;. Ultimately you're going to have to use some shared store to revoke tokens, but using the jwt_secret config setting means you can simplify parts of the process as the JWT will contain the client, user, and scope information (JWTs are also easy to debug: &lt;http://jwt.io&gt;).</p>
<p>When using JWTs expiry dates will be automatically checked (Crypt::JWT has this built in to the decoding). The claims hash looks something like this:</p>

<pre>  {
    'iat'     =&gt; 1435225100,               # generation time
    'exp'     =&gt; 1435228700,               # expiry time
    'aud'     =&gt; undef                     # redirect uri in case of type: auth
    'jti'     =&gt; 'psclb1AcC2OjAKtVJRg1JjRJumkVTkDj', # unique
    'type'    =&gt; 'access',                 # auth, access, or refresh
    'scopes'  =&gt; [ 'list','of','scopes' ], # as requested by client
    'client'  =&gt; 'some client id',         # as returned from verify_auth_code
    'user_id' =&gt; 'some user id',           # as returned from verify_auth_code
  };
</pre>
<p>If you wish to override the details set above you can pass a <b>jwt_claims_cb</b> in the call to token. This will be passed the details that are used above, and any returned keys will override the defaults:</p>

<pre>  $Grant-&gt;token(
    ...
    jwt_claims_cb =&gt; sub {
      my ( $args ) = @_;
      return (
        user_id =&gt; 'foo', # override default user_id
        iss     =&gt; ...    # add extra claims
      );
    },
  );
</pre>
<p>the args hash passed to the callback looks like so:</p>

<pre>  {
    user_id      =&gt; $user_id,
    client_id    =&gt; $client_id,
    type         =&gt; $type,
    scopes       =&gt; $scopes_ref,
    redirect_uri =&gt; $redirect_uri,
    jti          =&gt; $jti,
  }
</pre>
<p>Since a call for an access token requires both the authorization code and the client secret you don't need to worry too much about protecting the authorization code - however you obviously need to make sure the client secret and resultant access tokens and refresh tokens are stored securely. Since if any of these are compromised you will have your app endpoints open to use by who or whatever has access to them.</p>
<p>You should therefore treat the client secret, access token, and refresh token as you would treat passwords - so hashed, salted, and probably encrypted. As with the various checking functions required by the grant module, the securing of this data is left to you. More information:</p>
<p>&lt;https://stackoverflow.com/questions/1626575/best-practices-around-generating-oauth-tokens&gt;</p>
<p>&lt;https://stackoverflow.com/questions/1878830/securly-storing-openid-identifiers-and-oauth-tokens&gt;</p>
<p>&lt;https://stackoverflow.com/questions/4419915/how-to-keep-the-oauth-consumer-secret-safe-and-how-to-react-when-its-compromis&gt;</p> <h2>FURTHER READING</h2>
<p>&lt;http://tools.ietf.org/html/rfc6749&gt; - The OAuth 2.0 Authorization Framework.</p>
<p>&lt;https://tools.ietf.org/html/rfc6819&gt; - OAuth 2.0 Threat Model and Security Considerations.</p>
<p>&lt;https://tools.ietf.org/html/rfc6750&gt; - The OAuth 2.0 Authorization Framework: Bearer Token Usage.</p>
<p>&lt;https://tools.ietf.org/html/rfc7521&gt; - Assertion Framework for OAuth 2.0.</p>
<p>&lt;https://tools.ietf.org/html/rfc7522&gt; - Security Assertion Markup Language (SAML) 2.0 Profile for OAuth 2.0 Client Authentication and Authorization Grants.</p>
<p>&lt;https://tools.ietf.org/html/rfc7523&gt; - JSON Web Token (JWT) Profile for OAuth 2.0 Client Authentication and Authorization Grants.</p>
<p>&lt;https://tools.ietf.org/html/rfc7636&gt; - Proof Key for Code Exchange by OAuth Public Clients</p>
<p>&lt;https://tools.ietf.org/html/rfc8705&gt; - OAuth 2.0 Mutual-TLS Client Authentication and Certificate-Bound Access Tokens,</p>
<p>&lt;https://tools.ietf.org/html/draft-ietf-oauth-security-topics-15&gt; - OAuth 2.0 Security Best Current Practice (Draft).</p> <h2>REFERENCES</h2>
<ul> <li>&lt;http://oauth.net/documentation/&gt;</li> <li>&lt;http://tools.ietf.org/html/rfc6749&gt;</li>
</ul> <h2>EXAMPLES</h2>
<p>There are examples included with this distribution in the examples/ dir. See examples/README for more information about these examples.</p> <h2>AUTHOR</h2>
<p>Lee Johnson - &quot;leejo@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. If you would like to contribute documentation or file a bug report then please raise an issue / pull request:</p>

<pre>    https://github.com/Humanstate/net-oauth2-authorizationserver
</pre>

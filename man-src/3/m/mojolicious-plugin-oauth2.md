---
title: "Mojolicious::Plugin::OAuth2(3)"
name: "mojolicious-plugin-oauth2"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-oauth2/"
description: "Mojolicious::Plugin::OAuth2 – Auth against OAuth2 APIs including OpenID Connect"
---

<p>Mojolicious::Plugin::OAuth2 – Auth against OAuth2 APIs including OpenID Connect</p> <h2>SYNOPSIS</h2>
<h3>Example application</h3><pre><code>  use Mojolicious::Lite;
  plugin OAuth2 =&gt; {
    providers =&gt; {
      facebook =&gt; {
        key    =&gt; 'some-public-app-id',
        secret =&gt; $ENV{OAUTH2_FACEBOOK_SECRET},
      },
    },
  };
  get '/connect' =&gt; sub {
    my $c         = shift;
    my %get_token = (redirect_uri =&gt; $c-&gt;url_for('connect')-&gt;userinfo(undef)-&gt;to_abs);
    return $c-&gt;oauth2-&gt;get_token_p(facebook =&gt; \%get_token)-&gt;then(sub {
      # Redirected to Facebook
      return unless my $provider_res = shift;
      # Token received
      $c-&gt;session(token =&gt; $provider_res-&gt;{access_token});
      $c-&gt;redirect_to('profile');
    })-&gt;catch(sub {
      $c-&gt;render('connect', error =&gt; shift);
    });
  };</code></pre><p>See "register" for more details about the configuration this plugin takes.</p><h3>Testing</h3><p>Code using this plugin can perform offline testing, using the "mocked" provider:</p><pre><code>  $app-&gt;plugin(OAuth2 =&gt; {mocked =&gt; {key =&gt; 42}});
  $app-&gt;routes-&gt;get('/profile' =&gt; sub {
    my $c = shift;
    state $mocked = $ENV{TEST_MOCKED} &amp;&amp; 'mocked';
    return $c-&gt;oauth2-&gt;get_token_p($mocked || 'facebook')-&gt;then(sub {
      ...
    });
  });</code></pre><p>See Mojolicious::Plugin::OAuth2::Mock for more details.</p><h3>Connect button</h3><p>You can add a "connect link" to your template using the "oauth2.auth_url" helper. Example template:</p><pre><code>  Click here to log in:
  &lt;%= link_to 'Connect!', $c-&gt;oauth2-&gt;auth_url('facebook', scope =&gt; 'user_about_me email') %&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This Mojolicious plugin allows you to easily authenticate against a OAuth2 &lt;http://oauth.net&gt; or OpenID Connect &lt;https://openid.net/connect/&gt; provider. It includes configurations for a few popular providers, but you can add your own as well.</p>
<p>See &quot;register&quot; for a full list of bundled providers.</p>
<p>To support &quot;OpenID Connect&quot;, the following optional modules must be installed manually: Crypt::OpenSSL::Bignum, Crypt::OpenSSL::RSA and Mojo::JWT. The modules can be installed with App::cpanminus:</p>

<pre>  $ cpanm Crypt::OpenSSL::Bignum Crypt::OpenSSL::RSA Mojo::JWT
</pre> <h2>HELPERS</h2> <h3>oauth2.auth_url</h3>
<pre>  $url = $c-&gt;oauth2-&gt;auth_url($provider_name =&gt; \%args);
</pre>
<p>Returns a Mojo::URL object which contain the authorize URL. This is useful if you want to add the authorize URL as a link to your webpage instead of doing a redirect like &quot;oauth2.get_token&quot; does. %args is optional, but can contain:</p>
<ul> <li>host <p>Useful if your provider uses different hosts for accessing different accounts. The default is specified in the provider configuration.</p>  <pre>  $url-&gt;host($host);
    </pre> </li> <li>authorize_query <p>Either a hash-ref or an array-ref which can be used to give extra query params to the URL.</p>  <pre>  $url-&gt;query($authorize_url);
    </pre> </li> <li>redirect_uri <p>Useful if you want to go back to a different page than what you came from. The default is:</p>  <pre>  $c-&gt;url_for-&gt;to_abs-&gt;to_string
    </pre> </li> <li>scope <p>Scope to ask for credentials to. Should be a space separated list.</p> </li> <li>state <p>A string that will be sent to the identity provider. When the user returns from the identity provider, this exact same string will be carried with the user, as a GET parameter called &quot;state&quot; in the URL that the user will return to.</p> </li>
</ul> <h3>oauth2.get_refresh_token_p</h3>
<pre>  $promise = $c-&gt;oauth2-&gt;get_refresh_token_p($provider_name =&gt; \%args);
</pre>
<p>When Mojolicious::Plugin::OAuth2 is being used in OpenID Connect mode this helper allows for a token to be refreshed by specifying a &quot;refresh_token&quot; in %args. Usage is similar to &quot;oauth2.get_token_p&quot;.</p> <h3>oauth2.get_token_p</h3>
<pre>  $promise = $c-&gt;oauth2-&gt;get_token_p($provider_name =&gt; \%args)
               -&gt;then(sub { my $provider_res = shift })
               -&gt;catch(sub { my $err = shift; });
</pre>
<p>&quot;oauth2.get_token_p&quot; is used to either fetch an access token from an OAuth2 provider, handle errors or redirect to OAuth2 provider. $err in the rejection handler holds a error description if something went wrong. $provider_res is a hash-ref containing the access token from the OAauth2 provider or &quot;undef&quot; if this plugin performed a 302 redirect to the provider's connect website.</p>
<p>In more detail, this method will do one of two things:</p>
<dl> 
<dt>1.</dt> 
<dd>When called from an action on your site, it will redirect you to the provider's &quot;authorize_url&quot;. This site will probably have some sort of &quot;Connect&quot; and &quot;Reject&quot; button, allowing the visitor to either connect your site with his/her profile on the OAuth2 provider's page or not.</dd> 
<dt>2.</dt> 
<dd>The OAuth2 provider will redirect the user back to your site after clicking the &quot;Connect&quot; or &quot;Reject&quot; button. $provider_res will then contain a key &quot;access_token&quot; on &quot;Connect&quot; and a false value on &quot;Reject&quot;.</dd>
</dl>
<p>The method takes these arguments: $provider_name need to match on of the provider names under &quot;Configuration&quot; or a custom provider defined when registering the plugin.</p>
<p>%args can have:</p>
<ul> <li>host <p>Useful if your provider uses different hosts for accessing different accounts. The default is specified in the provider configuration.</p> </li> <li>redirect <p>Set &quot;redirect&quot; to 0 to disable automatic redirect.</p> </li> <li>scope <p>Scope to ask for credentials to. Should be a space separated list.</p> </li>
</ul> <h3>oauth2.jwt_decode</h3>
<pre>  $claims = $c-&gt;oauth2-&gt;jwt_decode($provider, sub { my $jwt = shift; ... });
  $claims = $c-&gt;oauth2-&gt;jwt_decode($provider);
</pre>
<p>When Mojolicious::Plugin::OAuth2 is being used in OpenID Connect mode this helper allows you to decode the response data encoded with the JWKS discovered from &quot;well_known_url&quot; configuration.</p> <h3>oauth2.logout_url</h3>
<pre>  $url = $c-&gt;oauth2-&gt;logout_url($provider_name =&gt; \%args);
</pre>
<p>When Mojolicious::Plugin::OAuth2 is being used in OpenID Connect mode this helper creates the url to redirect to end the session. The OpenID Connect Provider will redirect to the &quot;post_logout_redirect_uri&quot; provided in %args. Additional keys for %args are &quot;id_token_hint&quot; and &quot;state&quot;.</p> <h3>oauth2.providers</h3>
<pre>  $hash_ref = $c-&gt;oauth2-&gt;providers;
</pre>
<p>This helper allow you to access the raw providers mapping, which looks something like this:</p>

<pre>  {
    facebook =&gt; {
      authorize_url =&gt; &quot;https://graph.facebook.com/oauth/authorize&quot;,
      token_url     =&gt; &quot;https://graph.facebook.com/oauth/access_token&quot;,
      key           =&gt; ...,
      secret        =&gt; ...,
    },
    ...
  }
</pre> <h2>ATTRIBUTES</h2> <h3>providers</h3>
<pre>  $hash_ref = $oauth2-&gt;providers;
</pre>
<p>Holds a hash of provider information. See &quot;oauth2.providers&quot;.</p> <h2>METHODS</h2> <h3>register</h3>
<pre>  $app-&gt;plugin(OAuth2 =&gt; \%provider_config);
  $app-&gt;plugin(OAuth2 =&gt; {providers =&gt; \%provider_config, proxy =&gt; 1, ua =&gt; Mojo::UserAgent-&gt;new});
</pre>
<p>Will register this plugin in your application with a given %provider_config. The keys in %provider_config are provider names and the values are configuration for each provider. Note that the value will be merged with the predefined providers below.</p>
<p>Instead of just passing in %provider_config, it is possible to pass in a more complex config, with these keys:</p>
<ul> <li>providers <p>The %provider_config must be present under this key.</p> </li> <li>proxy <p>Setting this to a true value will automatically detect proxy settings using &quot;detect&quot; in Mojo::UserAgent::Proxy.</p> </li> <li>ua <p>A custom Mojo::UserAgent, in case you want to change proxy settings, timeouts or other attributes.</p> </li>
</ul>
<p>Instead of just passing in %provider_config, it is possible to pass in a hash-ref &quot;providers&quot; (%provider_config) and &quot;ua&quot; (a custom Mojo::UserAgent object).</p>
<p>Here is an example to add adddition information like &quot;key&quot; and &quot;secret&quot;:</p>

<pre>  $app-&gt;plugin(OAuth2 =&gt; {
    providers =&gt; {
      custom_provider =&gt; {
        key           =&gt; 'APP_ID',
        secret        =&gt; 'SECRET_KEY',
        authorize_url =&gt; 'https://provider.example.com/auth',
        token_url     =&gt; 'https://provider.example.com/token',
      },
      github =&gt; {
        key    =&gt; 'APP_ID',
        secret =&gt; 'SECRET_KEY',
      },
    },
  });
</pre>
<p>For OpenID Connect &lt;https://openid.net/connect/&gt;, &quot;authorize_url&quot; and &quot;token_url&quot; are configured from the &quot;well_known_url&quot; so these are replaced by the &quot;well_known_url&quot; key.</p>

<pre>  $app-&gt;plugin(OAuth2 =&gt; {
    providers =&gt; {
      azure_ad =&gt; {
        key            =&gt; 'APP_ID',
        secret         =&gt; 'SECRET_KEY',
        well_known_url =&gt; 'https://login.microsoftonline.com/tenant-id/v2.0/.well-known/openid-configuration',
      },
    },
  });
</pre>
<p>To make it a bit easier the are already some predefined providers bundled with this plugin:</p>
<p><i>dailymotion</i></p>
<p>Authentication for &lt;https://www.dailymotion.com/&gt; video site.</p>
<p><i>debian_salsa</i></p>
<p>Authentication for &lt;https://salsa.debian.org/&gt;.</p>
<p><i>eventbrite</i></p>
<p>Authentication for &lt;https://www.eventbrite.com&gt; event site.</p>
<p>See also &lt;http://developer.eventbrite.com/docs/auth/&gt;.</p>
<p><i>facebook</i></p>
<p>OAuth2 for Facebook's graph API, &lt;http://graph.facebook.com/&gt;. You can find &quot;key&quot; (App ID) and &quot;secret&quot; (App Secret) from the app dashboard here: &lt;https://developers.facebook.com/apps&gt;.</p>
<p>See also &lt;https://developers.facebook.com/docs/reference/dialogs/oauth/&gt;.</p>
<p><i>instagram</i></p>
<p>OAuth2 for Instagram API. You can find &quot;key&quot; (Client ID) and &quot;secret&quot; (Client Secret) from the app dashboard here: &lt;https://www.instagram.com/developer/clients/manage/&gt;.</p>
<p>See also &lt;https://www.instagram.com/developer/authentication/&gt;.</p>
<p><i>github</i></p>
<p>Authentication with Github.</p>
<p>See also &lt;https://developer.github.com/v3/oauth/&gt;.</p>
<p><i>google</i></p>
<p>OAuth2 for Google. You can find the &quot;key&quot; (CLIENT ID) and &quot;secret&quot; (CLIENT SECRET) from the app console here under &quot;APIs &amp; Auth&quot; and &quot;Credentials&quot; in the menu at &lt;https://console.developers.google.com/project&gt;.</p>
<p>See also &lt;https://developers.google.com/+/quickstart/&gt;.</p>
<p><i>vkontakte</i></p>
<p>OAuth2 for Vkontakte. You can find &quot;key&quot; (App ID) and &quot;secret&quot; (Secure key) from the app dashboard here: &lt;https://vk.com/apps?act=manage&gt;.</p>
<p>See also &lt;https://vk.com/dev/authcode_flow_user&gt;.</p> <h2>AUTHOR</h2>
<p>Marcus Ramberg - &quot;mramberg@cpan.org&quot;</p>
<p>Jan Henning Thorsen - &quot;jhthorsen@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This software is licensed under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<ul> <li>&lt;http://oauth.net/documentation/&gt;</li> <li>&lt;http://aaronparecki.com/articles/2012/07/29/1/oauth2-simplified&gt;</li> <li>&lt;http://homakov.blogspot.jp/2013/03/oauth1-oauth2-oauth.html&gt;</li> <li>&lt;http://en.wikipedia.org/wiki/OAuth#OAuth_2.0&gt;</li> <li>&lt;https://openid.net/connect/&gt;</li>
</ul>

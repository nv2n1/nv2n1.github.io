---
title: "Net::Twitter::Lite(3)"
name: "net-twitter-lite"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-twitter-lite/"
description: "Net::Twitter::Lite – A perl interface to the Twitter API"
---

<p>Net::Twitter::Lite – A perl interface to the Twitter API</p> <h2>VERSION</h2>
<p>version 0.12008</p> <h2>STOP!</h2>
<p>You probably want Net::Twitter::Lite::WithAPIv1_1 which has support for Twitter API v1.1. If you're using a service with an API compatible with Twitter's deprecated API v1, then you're in the right place.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::Twitter::Lite;
  my $nt = Net::Twitter::Lite-&gt;new(
      username =&gt; $user,
      password =&gt; $password
      legacy_lists_api =&gt; 0,
  );
  my $result = eval { $nt-&gt;update('Hello, world!') };
  eval {
      my $statuses = $nt-&gt;friends_timeline({ since_id =&gt; $high_water, count =&gt; 100 });
      for my $status ( @$statuses ) {
          print "$status-&gt;{created_at} &lt;$status-&gt;{user}{screen_name}&gt; $status-&gt;{text}\n";
      }
  };
  warn "$@\n" if $@;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a perl interface to the Twitter API v1.</p>
<p>It uses the same API definitions as Net::Twitter, but without the extra bells and whistles and without the additional dependencies. Same great taste, less filling.</p>
<p>This module is related to, but is not part of the &quot;Net::Twitter&quot; distribution. It's API methods and API method documentation are generated from &quot;Net::Twitter&quot;'s internals. It exists for those who cannot, or prefer not to install Moose and its dependencies.</p>
<p>You should consider upgrading to &quot;Net::Twitter&quot; for additional functionality, finer grained control over features, backwards compatibility with older versions of &quot;Net::Twitter&quot;, and additional error handling options.</p> <h2>CLIENT CODE CHANGES REQUIRED</h2> <h3>Legacy Lists API</h3>
<p>Twitter re-implemented the Lists API using new endpoints and semantics. For backwards compatibility, this version of &quot;Net::Twitter::Lite&quot; defaults to the deprecated, legacy endpoints and semantics. It issues a warning if the &quot;legacy_lists_api&quot; option to new is not provided.</p>
<p>To enable the new Lists endpoints and semantics, pass &quot;(legacy_lists_api =&quot; 0)&gt; to &quot;new&quot;. To disable the warning, and keep the backwards compatible endpoints and semantics, pass &quot;(legacy_lists_api =&quot; 1)&gt; to &quot;new&quot;.</p>
<p>The &quot;legacy_lists_api&quot; option to &quot;new&quot; sets the default for all lists API method calls. You can override the default an each API call by passing a &quot;-legacy_lists_api&quot; option set to 1 or 0.</p>
<p>Support for &quot;legacy_lists_api&quot; option will be removed in a future version and the option to &quot;new&quot; will be silently ignored.</p> <h3>netrc option</h3>
<p>The default &quot;apiurl&quot; changed in version 0.08006. The change should be transparent to client code, unless you're using the &quot;netrc&quot; option. If so, you'll need to either update the &quot;.netrc&quot; entry and change the &quot;machine&quot; value from &quot;twitter.com&quot; to &quot;api.twitter.com&quot;, or set either the &quot;netrc&quot; or &quot;netrc_machine&quot; options to &quot;twitter.com&quot;.</p>

<pre>    $nt = Net::Twitter::Lite-&gt;new(netrc_machine =&gt; 'twitter.com', netrc =&gt; 1);
    # -or-
    $nt = Net::Twitter::Lite-&gt;new(netrc =&gt; 'twitter.com');
</pre> <h3>OAuth requires callback parameter</h3>
<p>Beginning with version 0.03, it is necessary for web applications using OAuth authentication to pass the &quot;callback&quot; parameter to &quot;get_authorization_url&quot;. In the absence of a callback parameter, when the user authorizes the application a PIN number is displayed rather than redirecting the user back to your site.</p> <h2>MIGRATING FROM NET::TWITTER 2.x</h2>
<p>If you are migrating from Net::Twitter 2.12 (or an earlier version), you may need to make some minor changes to your application code in order to user Net::Twitter::Lite successfully.</p>
<p>The primary difference is in error handling. Net::Twitter::Lite throws exceptions on error. It does not support the &quot;get_error&quot;, &quot;http_code&quot;, and &quot;http_message&quot; methods used in Net::Twitter 2.12 and prior versions.</p>
<p>Instead of</p>

<pre>  # DON'T!
  my $friends = $nt-&gt;friends();
  if ( $friends ) {
      # process $friends
  }
</pre>
<p>wrap the API call in an eval block:</p>

<pre>  # DO!
  my $friends = eval { $nt-&gt;friends() };
  if ( $friends ) {
      # process $friends
  }
</pre>
<p>Here's a much more complex example taken from application code using Net::Twitter 2.12:</p>

<pre>  # DON'T!
  my $friends = $nt-&gt;friends();
  if ( $friends ) {
      # process $friends
  }
  else {
      my $error = $nt-&gt;get_error;
      if ( ref $error ) {
          if ( ref($error) eq 'HASH' &amp;&amp; exists $error-&gt;{error} ) {
              $error = $error-&gt;{error};
          }
          else {
              $error = 'Unexpected error type ' . ref($error);
          }
      }
      else {
          $error = $nt-&gt;http_code() . &quot;: &quot; . $nt-&gt;http_message;
      }
      warn &quot;$error\n&quot;;
  }
</pre>
<p>The Net::Twitter::Lite equivalent is:</p>

<pre>  # DO!
  eval {
      my $friends = $nt-&gt;friends();
      # process $friends
  };
  warn &quot;$@\n&quot; if $@;
  return;
</pre>
<p>In Net::Twitter::Lite, an error can always be treated as a string. See Net::Twitter::Lite::Error. The HTTP Status Code and HTTP Message are both available. Rather than accessing them via the Net::Twitter::Lite instance, you access them via the Net::Twitter::Lite::Error instance thrown as an error.</p>
<p>For example:</p>

<pre>  # DO!
  eval {
     my $friends = $nt-&gt;friends();
     # process $friends
  };
  if ( my $error = $@ ) {
      if ( blessed $error &amp;&amp; $error-&gt;isa(&quot;Net::Twitter::Lite::Error)
           &amp;&amp; $error-&gt;code() == 502 ) {
          $error = &quot;Fail Whale!&quot;;
      }
      warn &quot;$error\n&quot;;
  }
</pre> <h3>Unsupported Net::Twitter 2.12 options to &quot;new&quot;</h3>
<p>Net::Twitter::Lite does not support the following Net::Twitter 2.12 options to &quot;new&quot;. It silently ignores them:</p>
<dl> 
<dt>no_fallback</dt> 
<dd>If Net::Twitter::Lite is unable to create an instance of the class specified in the &quot;useragent_class&quot; option to &quot;new&quot;, it dies, rather than falling back to an LWP::UserAgent object. You really don't want a failure to create the &quot;useragent_class&quot; you specified to go unnoticed.</dd> 
<dt>twittervision</dt> 
<dd>Net::Twitter::Lite does not support the TwitterVision API. Use Net::Twitter, instead, if you need it.</dd> 
<dt>skip_arg_validation</dt> 
<dd>Net::Twitter::Lite does not API parameter validation. This is a feature. If Twitter adds a new option to an API method, you can use it immediately by passing it in the HASH ref to the API call. <p>Net::Twitter::Lite relies on Twitter to validate its own parameters. An appropriate exception will be thrown if Twitter reports a parameter error.</p> </dd> 
<dt>die_on_validation</dt> 
<dd>See &quot;skip_arg_validation&quot;. If Twitter returns an bad parameter error, an appropriate exception will be thrown.</dd> 
<dt>arrayref_on_error</dt> 
<dd>This option allowed the following idiom in Net::Twitter 2.12:  <pre>  # DON'T!
  for my $friend ( @{ $nt-&gt;friends() } ) {
     # process $friend
  }
    </pre> <p>The equivalent Net::Twitter::Lite code is:</p>  <pre>  # DO!
  eval {
      for my $friend ( @{ $nt-&gt;friends() } ) {
          # process $friend
      }
  };
    </pre> </dd>
</dl> <h3>Unsupported Net::Twitter 2.12 methods</h3>
<dl> 
<dt>clone</dt> 
<dd>The &quot;clone&quot; method was added to Net::Twitter 2.x to allow safe error handling in an environment where concurrent requests are handled, for example, when using LWP::UserAgent::POE as the &quot;useragent_class&quot;. Since Net::Twitter::Lite throws exceptions instead of stashing them in the Net::Twitter::Lite instance, it is safe in a current request environment, obviating the need for &quot;clone&quot;.</dd> 
<dt>get_error</dt> 
 
<dt>http_code</dt> 
 
<dt>http_message</dt> 
<dd>These methods are replaced by Net::Twitter::Lite::Error. An instance of that class is thrown errors are encountered.</dd>
</dl> <h2>METHODS AND ARGUMENTS</h2>
<dl> 
<dt>new</dt> 
<dd>This constructs a &quot;Net::Twitter::Lite&quot; object. It takes several named parameters, all of them optional:</dd>
</dl> <dl> 
<dt>username</dt> 
<dd>This is the screen name or email used to authenticate with Twitter. Use this option for Basic Authentication, only.</dd> 
<dt>password</dt> 
<dd>This is the password used to authenticate with Twitter. Use this option for Basic Authentication, only.</dd> 
<dt>consumer_key</dt> 
<dd>A string containing the OAuth consumer key provided by Twitter when an application is registered. Use this option for OAuth authentication, only.</dd> 
<dt>consumer_secret</dt> 
<dd>A string containing the OAuth consumer secret. Use this option for OAuth authentication, only. the &quot;OAuth&quot; trait is included.</dd> 
<dt>oauth_urls</dt> 
<dd>A HASH ref of URLs to be used with OAuth authentication. Defaults to:  <pre>  {
      request_token_url =&gt; &quot;http://twitter.com/oauth/request_token&quot;,
      authorization_url =&gt; &quot;http://twitter.com/oauth/authorize&quot;,
      access_token_url  =&gt; &quot;http://twitter.com/oauth/access_token&quot;,
      xauth_url         =&gt; &quot;https://twitter.com/oauth/access_token&quot;,
  }
    </pre> </dd> 
<dt>clientname</dt> 
<dd>The value for the &quot;X-Twitter-Client-Name&quot; HTTP header. It defaults to &quot;Perl Net::Twitter::Lite&quot;.</dd> 
<dt>clientver</dt> 
<dd>The value for the &quot;X-Twitter-Client-Version&quot; HTTP header. It defaults to current version of the &quot;Net::Twitter::Lite&quot; module.</dd> 
<dt>clienturl</dt> 
<dd>The value for the &quot;X-Twitter-Client-URL&quot; HTTP header. It defaults to the search.cpan.org page for the &quot;Net::Twitter::Lite&quot; distribution.</dd> 
<dt>useragent_class</dt> 
<dd>The &quot;LWP::UserAgent&quot; compatible class used internally by &quot;Net::Twitter::Lite&quot;. It defaults to &quot;LWP::UserAgent&quot;. For POE based applications, consider using &quot;LWP::UserAgent::POE&quot;.</dd> 
<dt>useragent_args</dt> 
<dd>An HASH ref of arguments to pass to constructor of the class specified with &quot;useragent_class&quot;, above. It defaults to {} (an empty HASH ref).</dd> 
<dt>useragent</dt> 
<dd>The value for &quot;User-Agent&quot; HTTP header. It defaults to &quot;Net::Twitter::Lite/0.11002 (Perl)&quot;.</dd> 
<dt>source</dt> 
<dd>The value used in the &quot;source&quot; parameter of API method calls. It is currently only used in the &quot;update&quot; method in the REST API. It defaults to &quot;twitterpm&quot;. This results in the text &quot;from Net::Twitter&quot; rather than &quot;from web&quot; for status messages posted from &quot;Net::Twitter::Lite&quot; when displayed via the Twitter web interface. The value for this parameter is provided by Twitter when a Twitter application is registered. See &lt;http://apiwiki.twitter.com/FAQ#HowdoIget%E2%80%9CfromMyApp%E2%80%9DappendedtoupdatessentfrommyAPIapplication&gt;.</dd> 
<dt>apiurl</dt> 
<dd>The URL for the Twitter API. This defaults to &quot;http://twitter.com&quot;.</dd> 
<dt>identica</dt> 
<dd>If set to 1 (or any value that evaluates to true), apiurl defaults to &quot;http://identi.ca/api&quot;.</dd> 
<dt>ssl</dt> 
<dd>If set to 1, an SSL connection will be used for all API calls. Defaults to 0.</dd> 
<dt>netrc</dt> 
<dd>(Optional) Sets the <i>machine</i> key to look up in &quot;.netrc&quot; to obtain credentials. If set to 1, Net::Twitter::Lite will use the value of the &quot;netrc_machine&quot; option (below).  <pre>   # in .netrc
   machine api.twitter.com
     login YOUR_TWITTER_USER_NAME
     password YOUR_TWITTER_PASSWORD
   machine semifor.twitter.com
     login semifor
     password SUPERSECRET
   # in your perl program
   $nt = Net::Twitter::Lite-&gt;new(netrc =&gt; 1);
   $nt = Net::Twitter::Lite-&gt;new(netrc =&gt; 'semifor.twitter.com');
    </pre> </dd> 
<dt>netrc_machine</dt> 
<dd>(Optional) Sets the &quot;machine&quot; entry to look up in &quot;.netrc&quot; when &quot;&lt;netrc =&quot; 1&gt;&gt; is used. Defaults to &quot;api.twitter.com&quot;.</dd> 
<dt>legacy_lists_api</dt> 
<dd>If set to 1, this option enables backwards compatibility by using the now deprecated endpoints and semantics for lists API methods. If set to 0, the new endpoints and semantics will be used. Only the new lists API methods are documented here. <p>If you do not provide this option to &quot;new&quot; a warning is issued. Support for this option and the legacy lists API methods will be removed in a future version.</p> </dd> 
<dt>wrap_result</dt> 
<dd>(Optional) If set to 1, this option will return an Net::Twitter::Lite::WrapResult object, which provides both the Twitter API result and the HTTP::Response object for the API call. See Net::Twitter::Lite::WrapResult for details.</dd>
</dl>  <h3>BASIC AUTHENTICATION METHODS</h3>
<dl> 
<dt>credentials($username, $password)</dt> 
<dd>Set the credentials for Basic Authentication. This is helpful for managing multiple accounts.</dd>
</dl> <h3>OAUTH METHODS</h3>
<dl> 
<dt>authorized</dt> 
<dd>Whether the client has the necessary credentials to be authorized. <p>Note that the credentials may be wrong and so the request may fail.</p> </dd> 
<dt>request_access_token</dt> 
<dd>Returns list including the access token, access token secret, user_id, and screen_name for this user. Takes a HASH of arguments. The &quot;verifier&quot; argument is required. See &quot;OAUTH EXAMPLES&quot;. <p>The user must have authorized this app at the url given by &quot;get_authorization_url&quot; first.</p> <p>For desktop applications, the Twitter authorization page will present the user with a PIN number. Prompt the user for the PIN number, and pass it as the &quot;verifier&quot; argument to request_access_token.</p> <p>Returns the access token and access token secret but also sets them internally so that after calling this method, you can immediately call API methods requiring authentication.</p> </dd> 
<dt>get_authorization_url(callback =&gt; $callback_url)</dt> 
<dd>Get the URL used to authorize the user. Returns a &quot;URI&quot; object. For web applications, pass your applications callback URL as the &quot;callback&quot; parameter. No arguments are required for desktop applications (&quot;callback&quot; defaults to &quot;oob&quot;, out-of-band).</dd> 
<dt>get_authentication_url(callback =&gt; $callback_url)</dt> 
<dd>Get the URL used to authenticate the user with &quot;Sign in with Twitter&quot; authentication flow. Returns a &quot;URI&quot; object. For web applications, pass your applications callback URL as the &quot;callback&quot; parameter. No arguments are required for desktop applications (&quot;callback&quot; defaults to &quot;oob&quot;, out-of-band).</dd> 
<dt>xauth($username, $password)</dt> 
<dd>Exchanges a username and password for OAuth tokens. Your application must be approved for XAuth access by Twitter for this method to work. Twitter does not grant XAuth access for web applications except for a brief period of time to allow them to switch form Basic authentication to OAuth authentication.</dd> 
<dt>access_token</dt> 
<dd>Get or set the access token.</dd> 
<dt>access_token_secret</dt> 
<dd>Get or set the access token secret.</dd> 
<dt>request_token</dt> 
<dd>Get or set the request token.</dd> 
<dt>request_token_secret</dt> 
<dd>Get or set the request token secret.</dd> 
<dt>access_token_url</dt> 
<dd>Get or set the access_token URL.</dd> 
<dt>authentication_url</dt> 
<dd>Get or set the authentication URL.</dd> 
<dt>authorization_url</dt> 
<dd>Get or set the authorization URL.</dd> 
<dt>request_token_url</dt> 
<dd>Get or set the request_token URL.</dd> 
<dt>xauth_url</dt> 
<dd>Get or set the XAuth access token request URL.</dd>
</dl> <h2>API METHODS AND ARGUMENTS</h2>
<p>Most Twitter API methods take parameters. All Net::Twitter::Lite API methods will accept a HASH ref of named parameters as specified in the Twitter API documentation. For convenience, many Net::Twitter::Lite methods accept simple positional arguments as documented, below. The positional parameter passing style is optional; you can always use the named parameters in a hash ref if you prefer.</p>
<p>For example, the REST API method &quot;update&quot; has one required parameter, &quot;status&quot;. You can call &quot;update&quot; with a HASH ref argument:</p>

<pre>    $nt-&gt;update({ status =&gt; 'Hello world!' });
</pre>
<p>Or, you can use the convenient form:</p>

<pre>    $nt-&gt;update('Hello world!');
</pre>
<p>The &quot;update&quot; method also has an optional parameter, &quot;in_reply_to_status_id&quot;. To use it, you <b>must</b> use the HASH ref form:</p>

<pre>    $nt-&gt;update({ status =&gt; 'Hello world!', in_reply_to_status_id =&gt; $reply_to });
</pre>
<p>Convenience form is provided for the required parameters of all API methods. So, these two calls are equivalent:</p>

<pre>    $nt-&gt;friendship_exists({ user_a =&gt; $fred, user_b =&gt; $barney });
    $nt-&gt;friendship_exists($fred, $barney);
</pre>
<p>Many API methods have aliases. You can use the API method name, or any of its aliases, as you prefer. For example, these calls are all equivalent:</p>

<pre>    $nt-&gt;friendship_exists($fred, $barney);
    $nt-&gt;relationship_exists($fred, $barney);
    $nt-&gt;follows($fred, $barney);
</pre>
<p>Aliases support both the HASH ref and convenient forms:</p>

<pre>    $nt-&gt;follows({ user_a =&gt; $fred, user_b =&gt; $barney });
</pre>
<p>Methods that support the &quot;page&quot; parameter expect page numbers &gt; 0. Twitter silently ignores invalid &quot;page&quot; values. So &quot;{ page =&gt; 0 }&quot; produces the same result as &quot;{ page =&gt; 1 }&quot;.</p>
<p>In addition to the arguments specified for each API method described below, an additional &quot;authenticate&quot; parameter can be passed. To request an &quot;Authorization&quot; header, pass &quot;authenticated =&gt; 1&quot;; to suppress an authentication header, pass &quot;authentication =&gt; 0&quot;. Even if requested, an Authorization header will not be added if there are no user credentials (username and password for Basic Authentication; access tokens for OAuth).</p>
<p>This is probably only useful for the &quot;rate_limit_status&quot; method in the REST API, since it returns different values for an authenticated and a non-authenticated call.</p> <h2>REST API Methods</h2>
<p>Several of these methods accept a user ID as the &quot;id&quot; parameter. The user ID can be either a screen name, or the users numeric ID. To disambiguate, use the &quot;screen_name&quot; or &quot;user_id&quot; parameters, instead.</p>
<p>For example, These calls are equivalent:</p>

<pre>    $nt-&gt;create_friend('perl_api');    # screen name
    $nt-&gt;create_friend(1564061);       # numeric ID
    $nt-&gt;create_friend({ id =&gt; 'perl_api' });
    $nt-&gt;create_friend({ screen_name =&gt; 'perl_api' });
    $nt-&gt;create_friend({ user_id     =&gt; 1564061 });
</pre>
<p>However user_id 911 and screen_name 911 are separate Twitter accounts. These calls are NOT equivalent:</p>

<pre>    $nt-&gt;create_friend(911); # interpreted as screen name
    $nt-&gt;create_friend({ user_id =&gt; 911 }); # screen name: richellis
</pre>
<p>Whenever the &quot;id&quot; parameter is required and &quot;user_id&quot; and &quot;screen_name&quot; are also parameters, using any one of them satisfies the requirement.</p>
<dl> 
<dt><b>account_settings</b></dt> 

</dl> <dl> 
<dt>Parameters: <i>none</i></dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the current trend, geo and sleep time information for the authenticating user.</p>
<p>Returns: HashRef</p> <dl> 
<dt><b>account_totals</b></dt> 

</dl> <dl> 
<dt>Parameters: <i>none</i></dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the current count of friends, followers, updates (statuses) and favorites of the authenticating user.</p>
<p>Returns: HashRef</p> <dl> 
<dt><b>add_list_member</b></dt> 

</dl> <dl> 
<dt>Parameters: list_id, slug, user_id, screen_name, owner_screen_name, owner_id</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Add a member to a list. The authenticated user must own the list to be able to add members to it. Note that lists can't have more than 500 members.</p>
<p>Returns: User</p> <dl> 
<dt><b>add_place</b></dt> 
 
<dt><b>add_place(name, contained_within, token, lat, long)</b></dt> 

</dl> <dl> 
<dt>Parameters: name, contained_within, token, lat, long, attribute:street_address, callback</dt> 
 
<dt>Required: name, contained_within, token, lat, long</dt> 

</dl> <p>Creates a new place object at the given latitude and longitude.</p>
<p>Before creating a place you need to query &quot;similar_places&quot; with the latitude, longitude and name of the place you wish to create. The query will return an array of places which are similar to the one you wish to create, and a token. If the place you wish to create isn't in the returned array you can use the token with this method to create a new one.</p>
<p>Returns: Place</p> <dl> 
<dt><b>all_subscriptions</b></dt> 
 
<dt>alias: all_lists</dt> 
 
<dt>alias: list_subscriptions</dt> 

</dl> <dl> 
<dt>Parameters: user_id, screen_name, count, cursor</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns all lists the authenticating or specified user subscribes to, including their own. The user is specified using the user_id or screen_name parameters. If no user is given, the authenticating user is used.</p>
<p>Returns: ArrayRef[List]</p> <dl> 
<dt><b>block_exists</b></dt> 
 
<dt><b>block_exists(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id, user_id, screen_name, include_entities</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Returns if the authenticating user is blocking a target user. Will return the blocked user's object if a block exists, and error with HTTP 404 response code otherwise.</p>
<p>Returns: BasicUser</p> <dl> 
<dt><b>blocking</b></dt> 

</dl> <dl> 
<dt>Parameters: page, include_entities</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns an array of user objects that the authenticating user is blocking.</p>
<p>Returns: ArrayRef[BasicUser]</p> <dl> 
<dt><b>blocking_ids</b></dt> 

</dl> <dl> 
<dt>Parameters: <i>none</i></dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns an array of numeric user ids the authenticating user is blocking.</p>
<p>Returns: ArrayRef[Int]</p> <dl> 
<dt><b>contributees</b></dt> 

</dl> <dl> 
<dt>Parameters: user_id, screen_name, include_entities, skip_satus</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns an array of users that the specified user can contribute to.</p>
<p>Returns: ArrayRef[User]</p> <dl> 
<dt><b>contributors</b></dt> 

</dl> <dl> 
<dt>Parameters: user_id, screen_name, include_entities, skip_satus</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns an array of users who can contribute to the specified account.</p>
<p>Returns: ArrayRef[User]</p> <dl> 
<dt><b>create_block</b></dt> 
 
<dt><b>create_block(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id, user_id, screen_name, include_entities</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Blocks the user specified in the ID parameter as the authenticating user. Returns the blocked user when successful. You can find out more about blocking in the Twitter Support Knowledge Base.</p>
<p>Returns: BasicUser</p> <dl> 
<dt><b>create_favorite</b></dt> 
 
<dt><b>create_favorite(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id, include_entities</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Favorites the status specified in the ID parameter as the authenticating user. Returns the favorite status when successful.</p>
<p>Returns: Status</p> <dl> 
<dt><b>create_friend</b></dt> 
 
<dt><b>create_friend(id)</b></dt> 
 
<dt>alias: follow_new</dt> 

</dl> <dl> 
<dt>Parameters: id, user_id, screen_name, follow, include_entities</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Befriends the user specified in the ID parameter as the authenticating user. Returns the befriended user when successful. Returns a string describing the failure condition when unsuccessful.</p>
<p>Returns: BasicUser</p> <dl> 
<dt><b>create_list</b></dt> 

</dl> <dl> 
<dt>Parameters: list_id, slug, name, mode, description, owner_screen_name, owner_id</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Creates a new list for the authenticated user. Note that you can't create more than 20 lists per account.</p>
<p>Returns: List</p> <dl> 
<dt><b>create_saved_search</b></dt> 
 
<dt><b>create_saved_search(query)</b></dt> 

</dl> <dl> 
<dt>Parameters: query</dt> 
 
<dt>Required: query</dt> 

</dl> <p>Creates a saved search for the authenticated user.</p>
<p>Returns: SavedSearch</p> <dl> 
<dt><b>delete_list</b></dt> 

</dl> <dl> 
<dt>Parameters: owner_screen_name, owner_id, list_id, slug</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Deletes the specified list. The authenticated user must own the list to be able to destroy it.</p>
<p>Returns: List</p> <dl> 
<dt><b>delete_list_member</b></dt> 
 
<dt>alias: remove_list_member</dt> 

</dl> <dl> 
<dt>Parameters: list_id, slug, user_id, screen_name, owner_screen_name, owner_id</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Removes the specified member from the list. The authenticated user must be the list's owner to remove members from the list.</p>
<p>Returns: User</p> <dl> 
<dt><b>destroy_block</b></dt> 
 
<dt><b>destroy_block(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id, user_id, screen_name</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Un-blocks the user specified in the ID parameter as the authenticating user. Returns the un-blocked user when successful.</p>
<p>Returns: BasicUser</p> <dl> 
<dt><b>destroy_direct_message</b></dt> 
 
<dt><b>destroy_direct_message(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id, include_entities</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Destroys the direct message specified in the required ID parameter. The authenticating user must be the recipient of the specified direct message.</p>
<p>Returns: DirectMessage</p> <dl> 
<dt><b>destroy_favorite</b></dt> 
 
<dt><b>destroy_favorite(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id, include_entities</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Un-favorites the status specified in the ID parameter as the authenticating user. Returns the un-favorited status.</p>
<p>Returns: Status</p> <dl> 
<dt><b>destroy_friend</b></dt> 
 
<dt><b>destroy_friend(id)</b></dt> 
 
<dt>alias: unfollow</dt> 

</dl> <dl> 
<dt>Parameters: id, user_id, screen_name, include_entities</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Discontinues friendship with the user specified in the ID parameter as the authenticating user. Returns the un-friended user when successful. Returns a string describing the failure condition when unsuccessful.</p>
<p>Returns: BasicUser</p> <dl> 
<dt><b>destroy_saved_search</b></dt> 
 
<dt><b>destroy_saved_search(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Destroys a saved search. The search, specified by &quot;id&quot;, must be owned by the authenticating user.</p>
<p>Returns: SavedSearch</p> <dl> 
<dt><b>destroy_status</b></dt> 
 
<dt><b>destroy_status(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id, trim_user, include_entities</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Destroys the status specified by the required ID parameter. The authenticating user must be the author of the specified status.</p>
<p>Returns: Status</p> <dl> 
<dt><b>direct_messages</b></dt> 
 
<dt><b>direct_messages(include_entities)</b></dt> 

</dl> <dl> 
<dt>Parameters: since_id, max_id, count, page, include_entities</dt> 
 
<dt>Required: include_entities</dt> 

</dl> <p>Returns a list of the 20 most recent direct messages sent to the authenticating user including detailed information about the sending and recipient users.</p>
<p>Returns: ArrayRef[DirectMessage]</p> <dl> 
<dt><b>disable_notifications</b></dt> 
 
<dt><b>disable_notifications(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id, screen_name, include_entities</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Disables notifications for updates from the specified user to the authenticating user. Returns the specified user when successful.</p>
<p>Returns: BasicUser</p> <dl> 
<dt><b>enable_notifications</b></dt> 
 
<dt><b>enable_notifications(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id, screen_name, include_entities</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Enables notifications for updates from the specified user to the authenticating user. Returns the specified user when successful.</p>
<p>Returns: BasicUser</p> <dl> 
<dt><b>end_session</b></dt> 

</dl> <dl> 
<dt>Parameters: <i>none</i></dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Ends the session of the authenticating user, returning a null cookie. Use this method to sign users out of client-facing applications like widgets.</p>
<p>Returns: Error</p> <dl> 
<dt><b>favorites</b></dt> 

</dl> <dl> 
<dt>Parameters: id, page, include_entities</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the 20 most recent favorite statuses for the authenticating user or user specified by the ID parameter.</p>
<p>Returns: ArrayRef[Status]</p> <dl> 
<dt><b>followers_ids</b></dt> 
 
<dt><b>followers_ids(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id, user_id, screen_name, cursor</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Returns a reference to an array of numeric IDs for every user following the specified user. The order of the IDs may change from call to call. To obtain the screen names, pass the arrayref to &quot;lookup_users&quot;.</p>
<p>Use the optional &quot;cursor&quot; parameter to retrieve IDs in pages of 5000. When the &quot;cursor&quot; parameter is used, the return value is a reference to a hash with keys &quot;previous_cursor&quot;, &quot;next_cursor&quot;, and &quot;ids&quot;. The value of &quot;ids&quot; is a reference to an array of IDS of the user's followers. Set the optional &quot;cursor&quot; parameter to -1 to get the first page of IDs. Set it to the prior return's value of &quot;previous_cursor&quot; or &quot;next_cursor&quot; to page forward or backwards. When there are no prior pages, the value of &quot;previous_cursor&quot; will be 0. When there are no subsequent pages, the value of &quot;next_cursor&quot; will be 0.</p>
<p>Returns: HashRef|ArrayRef[Int]</p> <dl> 
<dt><b>friends_ids</b></dt> 
 
<dt><b>friends_ids(id)</b></dt> 
 
<dt>alias: following_ids</dt> 

</dl> <dl> 
<dt>Parameters: id, user_id, screen_name, cursor</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Returns a reference to an array of numeric IDs for every user followed by the specified user. The order of the IDs is reverse chronological.</p>
<p>Use the optional &quot;cursor&quot; parameter to retrieve IDs in pages of 5000. When the &quot;cursor&quot; parameter is used, the return value is a reference to a hash with keys &quot;previous_cursor&quot;, &quot;next_cursor&quot;, and &quot;ids&quot;. The value of &quot;ids&quot; is a reference to an array of IDS of the user's friends. Set the optional &quot;cursor&quot; parameter to -1 to get the first page of IDs. Set it to the prior return's value of &quot;previous_cursor&quot; or &quot;next_cursor&quot; to page forward or backwards. When there are no prior pages, the value of &quot;previous_cursor&quot; will be 0. When there are no subsequent pages, the value of &quot;next_cursor&quot; will be 0.</p>
<p>Returns: HashRef|ArrayRef[Int]</p> <dl> 
<dt><b>friendship_exists</b></dt> 
 
<dt><b>friendship_exists(user_a, user_b)</b></dt> 
 
<dt>alias: relationship_exists</dt> 
 
<dt>alias: follows</dt> 

</dl> <dl> 
<dt>Parameters: user_id_a, user_id_b, screen_name_a, screen_name_b, user_a, user_b</dt> 
 
<dt>Required: user_a, user_b</dt> 

</dl> <p>Tests for the existence of friendship between two users. Will return true if user_a follows user_b, otherwise will return false.</p>
<p>Use of &quot;user_a&quot; and &quot;user_b&quot; is deprecated. It has been preserved for backwards compatibility, and is used for the two-argument positional form:</p>

<pre>    $nt-&gt;friendship_exists($user_a, $user_b);
</pre>
<p>Instead, you should use one of the named argument forms:</p>

<pre>    $nt-&gt;friendship_exists({ user_id_a =&gt; $id1, user_id_b =&gt; $id2 });
    $nt-&gt;friendship_exists({ screen_name_a =&gt; $name1, screen_name_b =&gt; $name2 });
</pre>
<p>Consider using &quot;show_friendship&quot; instead.</p>
<p>Returns: Bool</p> <dl> 
<dt><b>friendships_incoming</b></dt> 
 
<dt><b>friendships_incoming(cursor)</b></dt> 

</dl> <dl> 
<dt>Parameters: cursor</dt> 
 
<dt>Required: cursor</dt> 

</dl> <p>Returns an HASH ref with an array of numeric IDs in the &quot;ids&quot; element for every user who has a pending request to follow the authenticating user.</p>
<p>Returns: HashRef</p> <dl> 
<dt><b>friendships_outgoing</b></dt> 
 
<dt><b>friendships_outgoing(cursor)</b></dt> 

</dl> <dl> 
<dt>Parameters: cursor</dt> 
 
<dt>Required: cursor</dt> 

</dl> <p>Returns an HASH ref with an array of numeric IDs in the &quot;ids&quot; element for every protected user for whom the authenticating user has a pending follow request.</p>
<p>Returns: HashRef</p> <dl> 
<dt><b>geo_id</b></dt> 
 
<dt><b>geo_id(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Returns details of a place returned from the &quot;reverse_geocode&quot; method.</p>
<p>Returns: HashRef</p> <dl> 
<dt><b>geo_search</b></dt> 

</dl> <dl> 
<dt>Parameters: lat, long, query, ip, granularity, accuracy, max_results, contained_within, attribute:street_address, callback</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Search for places that can be attached to a statuses/update. Given a latitude and a longitude pair, an IP address, or a name, this request will return a list of all the valid places that can be used as the place_id when updating a status.</p>
<p>Conceptually, a query can be made from the user's location, retrieve a list of places, have the user validate the location he or she is at, and then send the ID of this location with a call to statuses/update.</p>
<p>This is the recommended method to use find places that can be attached to statuses/update. Unlike geo/reverse_geocode which provides raw data access, this endpoint can potentially re-order places with regards to the user who is authenticated. This approach is also preferred for interactive place matching with the user.</p>
<p>Returns: HashRef</p> <dl> 
<dt><b>get_configuration</b></dt> 

</dl> <dl> 
<dt>Parameters: <i>none</i></dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the current configuration used by Twitter including twitter.com slugs which are not usernames, maximum photo resolutions, and t.co URL lengths.</p>
<p>It is recommended applications request this endpoint when they are loaded, but no more than once a day.</p>
<p>Returns: HashRef</p> <dl> 
<dt><b>get_languages</b></dt> 

</dl> <dl> 
<dt>Parameters: <i>none</i></dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the list of languages supported by Twitter along with their ISO 639-1 code. The ISO 639-1 code is the two letter value to use if you include lang with any of your requests.</p>
<p>Returns: ArrayRef[Lanugage]</p> <dl> 
<dt><b>get_list</b></dt> 

</dl> <dl> 
<dt>Parameters: list_id, slug, owner_screen_name, owner_id</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the specified list. Private lists will only be shown if the authenticated user owns the specified list.</p>
<p>Returns: List</p> <dl> 
<dt><b>get_lists</b></dt> 
 
<dt>alias: list_lists</dt> 

</dl> <dl> 
<dt>Parameters: user_id, screen_name, cursor</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the lists of the specified (or authenticated) user. Private lists will be included if the authenticated user is the same as the user whose lists are being returned.</p>
<p>Returns: Hashref</p> <dl> 
<dt><b>get_privacy_policy</b></dt> 

</dl> <dl> 
<dt>Parameters: <i>none</i></dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns Twitter's privacy policy.</p>
<p>Returns: HashRef</p> <dl> 
<dt><b>get_tos</b></dt> 

</dl> <dl> 
<dt>Parameters: <i>none</i></dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the Twitter Terms of Service. These are not the same as the Developer Rules of the Road.</p>
<p>Returns: HashRef</p> <dl> 
<dt><b>home_timeline</b></dt> 

</dl> <dl> 
<dt>Parameters: since_id, max_id, count, page, skip_user, exclude_replies, contributor_details, include_rts, include_entities, trim_user, include_my_retweet</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the 20 most recent statuses, including retweets, posted by the authenticating user and that user's friends. This is the equivalent of /timeline/home on the Web.</p>
<p>Returns: ArrayRef[Status]</p> <dl> 
<dt><b>is_list_member</b></dt> 

</dl> <dl> 
<dt>Parameters: owner_screen_name, owner_id, list_id, slug, user_id, screen_name, include_entities, skip_status</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Check if the specified user is a member of the specified list. Returns the user or undef.</p>
<p>Returns: Maybe[User]</p> <dl> 
<dt><b>is_list_subscriber</b></dt> 
 
<dt>alias: is_subscribed_list</dt> 

</dl> <dl> 
<dt>Parameters: owner_screen_name, owner_id, list_id, slug, user_id, screen_name, include_entities, skip_status</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Check if the specified user is a subscriber of the specified list. Returns the user or undef.</p>
<p>Returns: Maybe[User]</p> <dl> 
<dt><b>list_members</b></dt> 

</dl> <dl> 
<dt>Parameters: list_id, slug, owner_screen_name, owner_id, cursor, include_entities, skip_status</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the members of the specified list. Private list members will only be shown if the authenticated user owns the specified list.</p>
<p>Returns: Hashref</p> <dl> 
<dt><b>list_memberships</b></dt> 

</dl> <dl> 
<dt>Parameters: user_id, screen_name, cursor, filter_to_owned_lists</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the lists the specified user has been added to. If user_id or screen_name are not provided the memberships for the authenticating user are returned.</p>
<p>Returns: Hashref</p> <dl> 
<dt><b>list_statuses</b></dt> 

</dl> <dl> 
<dt>Parameters: list_id, slug, owner_screen_name, owner_id, since_id, max_id, per_page, page, include_entities, include_rts</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns tweet timeline for members of the specified list. Historically, retweets were not available in list timeline responses but you can now use the include_rts=true parameter to additionally receive retweet objects.</p>
<p>Returns: ArrayRef[Status]</p> <dl> 
<dt><b>list_subscribers</b></dt> 

</dl> <dl> 
<dt>Parameters: list_id, slug, owner_screen_name, owner_id, cursor, include_entities, skip_status</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the subscribers of the specified list. Private list subscribers will only be shown if the authenticated user owns the specified list.</p>
<p>Returns: Hashref</p> <dl> 
<dt><b>lookup_friendships</b></dt> 

</dl> <dl> 
<dt>Parameters: user_id, screen_name</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the relationship of the authenticating user to the comma separated list or ARRAY ref of up to 100 screen_names or user_ids provided. Values for connections can be: following, following_requested, followed_by, none. Requires authentication.</p>
<p>Returns: ArrayRef</p> <dl> 
<dt><b>lookup_users</b></dt> 

</dl> <dl> 
<dt>Parameters: user_id, screen_name, include_entities</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Return up to 100 users worth of extended information, specified by either ID, screen name, or combination of the two. The author's most recent status (if the authenticating user has permission) will be returned inline. This method is rate limited to 1000 calls per hour.</p>
<p>This method will accept user IDs or screen names as either a comma delimited string, or as an ARRAY ref. It will also accept arguments in the normal HASHREF form or as a simple list of named arguments. I.e., any of the following forms are acceptable:</p>

<pre>    $nt-&gt;lookup_users({ user_id =&gt; '1234,6543,3333' });
    $nt-&gt;lookup_users(user_id =&gt; '1234,6543,3333');
    $nt-&gt;lookup_users({ user_id =&gt; [ 1234, 6543, 3333 ] });
    $nt-&gt;lookup_users({ screen_name =&gt; 'fred,barney,wilma' });
    $nt-&gt;lookup_users(screen_name =&gt; ['fred', 'barney', 'wilma']);
    $nt-&gt;lookup_users(
        screen_name =&gt; ['fred', 'barney' ],
        user_id     =&gt; '4321,6789',
    );
</pre>
<p>Returns: ArrayRef[User]</p> <dl> 
<dt><b>members_create_all</b></dt> 
 
<dt>alias: add_list_members</dt> 

</dl> <dl> 
<dt>Parameters: list_id, slug, owner_screen_name, owner_id</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Adds multiple members to a list, by specifying a reference to an array or a comma-separated list of member ids or screen names. The authenticated user must own the list to be able to add members to it. Note that lists can't have more than 500 members, and you are limited to adding up to 100 members to a list at a time with this method.</p>
<p>Returns: List</p> <dl> 
<dt><b>members_destroy_all</b></dt> 
 
<dt>alias: remove_list_members</dt> 

</dl> <dl> 
<dt>Parameters: list_id, slug, user_id, screen_name, owner_screen_name, owner_id</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Removes multiple members from a list, by specifying a reference to an array of member ids or screen names, or a string of comma separated user ids or screen names. The authenticated user must own the list to be able to remove members from it. Note that lists can't have more than 500 members, and you are limited to removing up to 100 members to a list at a time with this method.</p>
<p>Please note that there can be issues with lists that rapidly remove and add memberships. Take care when using these methods such that you are not too rapidly switching between removals and adds on the same list.</p>
<p>Returns: List</p> <dl> 
<dt><b>mentions</b></dt> 
 
<dt>alias: replies</dt> 

</dl> <dl> 
<dt>Parameters: since_id, max_id, count, page, trim_user, include_rts, include_entities</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the 20 most recent mentions (statuses containing @username) for the authenticating user.</p>
<p>Returns: ArrayRef[Status]</p> <dl> 
<dt><b>new_direct_message</b></dt> 
 
<dt><b>new_direct_message(user, text)</b></dt> 

</dl> <dl> 
<dt>Parameters: user, text, screen_name, user_id, include_entities</dt> 
 
<dt>Required: user, text</dt> 

</dl> <p>Sends a new direct message to the specified user from the authenticating user. Requires both the user and text parameters. Returns the sent message when successful. In order to support numeric screen names, the &quot;screen_name&quot; or &quot;user_id&quot; parameters may be used instead of &quot;user&quot;.</p>
<p>Returns: DirectMessage</p> <dl> 
<dt><b>no_retweet_ids</b></dt> 

</dl> <dl> 
<dt>Parameters: <i>none</i></dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns an ARRAY ref of user IDs for which the authenticating user does not want to receive retweets.</p>
<p>Returns: ArrayRef[UserIDs]</p> <dl> 
<dt><b>public_timeline</b></dt> 

</dl> <dl> 
<dt>Parameters: skip_user, trim_user, include_entities</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the 20 most recent statuses from non-protected users who have set a custom user icon. Does not require authentication. Note that the public timeline is cached for 60 seconds so requesting it more often than that is a waste of resources.</p>
<p>If user credentials are provided, &quot;public_timeline&quot; calls are authenticated, so they count against the authenticated user's rate limit. Use &quot;-&gt;public_timeline({ authenticate =&gt; 0 })&quot; to make an unauthenticated call which will count against the calling IP address' rate limit, instead.</p>
<p>Returns: ArrayRef[Status]</p> <dl> 
<dt><b>rate_limit_status</b></dt> 

</dl> <dl> 
<dt>Parameters: <i>none</i></dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the remaining number of API requests available to the authenticated user before the API limit is reached for the current hour.</p>
<p>Use &quot;-&gt;rate_limit_status({ authenticate =&gt; 0 })&quot; to force an unauthenticated call, which will return the status for the IP address rather than the authenticated user. (Note: for a web application, this is the server's IP address.)</p>
<p>Returns: RateLimitStatus</p> <dl> 
<dt><b>related_results</b></dt> 
 
<dt><b>related_results(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id</dt> 
 
<dt>Required: id</dt> 

</dl> <p>If available, returns an array of replies and mentions related to the specified status. There is no guarantee there will be any replies or mentions in the response. This method is only available to users who have access to #newtwitter. Requires authentication.</p>
<p>Returns: ArrayRef[Status]</p> <dl> 
<dt><b>report_spam</b></dt> 
 
<dt><b>report_spam(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id, user_id, screen_name, include_entities</dt> 
 
<dt>Required: id</dt> 

</dl> <p>The user specified in the id is blocked by the authenticated user and reported as a spammer.</p>
<p>Returns: User</p> <dl> 
<dt><b>retweet</b></dt> 
 
<dt><b>retweet(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id, include_entities, trim_user</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Retweets a tweet. Requires the id parameter of the tweet you are retweeting. Returns the original tweet with retweet details embedded.</p>
<p>Returns: Status</p> <dl> 
<dt><b>retweeted_by</b></dt> 
 
<dt><b>retweeted_by(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id, count, page, trim_user, include_entities</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Returns up to 100 users who retweeted the status identified by &quot;id&quot;.</p>
<p>Returns: ArrayRef[User]</p> <dl> 
<dt><b>retweeted_by_ids</b></dt> 
 
<dt><b>retweeted_by_ids(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id, count, page, trim_user, include_entities</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Returns the IDs of up to 100 users who retweeted the status identified by &quot;id&quot;.</p>
<p>Returns: ArrayRef[User]</p> <dl> 
<dt><b>retweeted_by_me</b></dt> 

</dl> <dl> 
<dt>Parameters: since_id, max_id, count, page, trim_user, include_entities</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the 20 most recent retweets posted by the authenticating user.</p>
<p>Returns: ArrayRef[Status]</p> <dl> 
<dt><b>retweeted_by_user</b></dt> 
 
<dt><b>retweeted_by_user(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id, user_id, screen_name</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Returns the 20 most recent retweets posted by the specified user. The user is specified using the user_id or screen_name parameters. This method is identical to &quot;retweeted_by_me&quot; except you can choose the user to view. Does not require authentication, unless the user is protected.</p>
<p>Returns: ArrayRef</p> <dl> 
<dt><b>retweeted_to_me</b></dt> 

</dl> <dl> 
<dt>Parameters: since_id, max_id, count, page</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the 20 most recent retweets posted by the authenticating user's friends.</p>
<p>Returns: ArrayRef[Status]</p> <dl> 
<dt><b>retweeted_to_user</b></dt> 
 
<dt><b>retweeted_to_user(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id, user_id, screen_name</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Returns the 20 most recent retweets posted by users the specified user follows. The user is specified using the user_id or screen_name parameters. This method is identical to &quot;retweeted_to_me&quot; except you can choose the user to view. Does not require authentication, unless the user is protected.</p>
<p>Returns: ArrayRef</p> <dl> 
<dt><b>retweets</b></dt> 
 
<dt><b>retweets(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id, count, trim_user, include_entities</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Returns up to 100 of the first retweets of a given tweet.</p>
<p>Returns: Arrayref[Status]</p> <dl> 
<dt><b>retweets_of_me</b></dt> 
 
<dt>alias: retweeted_of_me</dt> 

</dl> <dl> 
<dt>Parameters: since_id, max_id, count, page, trim_user, include_entities</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the 20 most recent tweets of the authenticated user that have been retweeted by others.</p>
<p>Returns: ArrayRef[Status]</p> <dl> 
<dt><b>reverse_geocode</b></dt> 
 
<dt><b>reverse_geocode(lat, long)</b></dt> 

</dl> <dl> 
<dt>Parameters: lat, long, accuracy, granularity, max_results</dt> 
 
<dt>Required: lat, long</dt> 

</dl> <p>Search for places (cities and neighborhoods) that can be attached to a statuses/update. Given a latitude and a longitude, return a list of all the valid places that can be used as a place_id when updating a status. Conceptually, a query can be made from the user's location, retrieve a list of places, have the user validate the location he or she is at, and then send the ID of this location up with a call to statuses/update.</p>
<p>There are multiple granularities of places that can be returned -- &quot;neighborhoods&quot;, &quot;cities&quot;, etc. At this time, only United States data is available through this method.</p>
<dl> 
<dt>lat</dt> 
<dd>Required. The latitude to query about. Valid ranges are -90.0 to +90.0 (North is positive) inclusive.</dd> 
<dt>long</dt> 
<dd>Required. The longitude to query about. Valid ranges are -180.0 to +180.0 (East is positive) inclusive.</dd> 
<dt>accuracy</dt> 
<dd>Optional. A hint on the &quot;region&quot; in which to search. If a number, then this is a radius in meters, but it can also take a string that is suffixed with ft to specify feet. If this is not passed in, then it is assumed to be 0m. If coming from a device, in practice, this value is whatever accuracy the device has measuring its location (whether it be coming from a GPS, WiFi triangulation, etc.).</dd> 
<dt>granularity</dt> 
<dd>Optional. The minimal granularity of data to return. If this is not passed in, then &quot;neighborhood&quot; is assumed. &quot;city&quot; can also be passed.</dd> 
<dt>max_results</dt> 
<dd>Optional. A hint as to the number of results to return. This does not guarantee that the number of results returned will equal max_results, but instead informs how many &quot;nearby&quot; results to return. Ideally, only pass in the number of places you intend to display to the user here.</dd>
</dl> <p>Returns: HashRef</p> <dl> 
<dt><b>saved_searches</b></dt> 

</dl> <dl> 
<dt>Parameters: <i>none</i></dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the authenticated user's saved search queries.</p>
<p>Returns: ArrayRef[SavedSearch]</p> <dl> 
<dt><b>sent_direct_messages</b></dt> 

</dl> <dl> 
<dt>Parameters: since_id, max_id, page, count, include_entities</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns a list of the 20 most recent direct messages sent by the authenticating user including detailed information about the sending and recipient users.</p>
<p>Returns: ArrayRef[DirectMessage]</p> <dl> 
<dt><b>show_direct_message</b></dt> 
 
<dt><b>show_direct_message(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id, include_entities</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Returns a single direct message, specified by an id parameter. Like the &quot;direct_messages&quot; request, this method will include the user objects of the sender and recipient. Requires authentication.</p>
<p>Returns: HashRef</p> <dl> 
<dt><b>show_friendship</b></dt> 
 
<dt><b>show_friendship(id)</b></dt> 
 
<dt>alias: show_relationship</dt> 

</dl> <dl> 
<dt>Parameters: source_id, source_screen_name, target_id, target_id_name</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Returns detailed information about the relationship between two users.</p>
<p>Returns: Relationship</p> <dl> 
<dt><b>show_saved_search</b></dt> 
 
<dt><b>show_saved_search(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Retrieve the data for a saved search, by &quot;id&quot;, owned by the authenticating user.</p>
<p>Returns: SavedSearch</p> <dl> 
<dt><b>show_status</b></dt> 
 
<dt><b>show_status(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id, trim_user, include_entities</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Returns a single status, specified by the id parameter. The status's author will be returned inline.</p>
<p>Returns: Status</p> <dl> 
<dt><b>show_user</b></dt> 
 
<dt><b>show_user(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id, screen_name, include_entities</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Returns extended information of a given user, specified by ID or screen name as per the required id parameter. This information includes design settings, so third party developers can theme their widgets according to a given user's preferences. You must be properly authenticated to request the page of a protected user.</p>
<p>Returns: ExtendedUser</p> <dl> 
<dt><b>similar_places</b></dt> 
 
<dt><b>similar_places(lat, long, name)</b></dt> 

</dl> <dl> 
<dt>Parameters: lat, long, name, contained_within, attribute:street_address, callback</dt> 
 
<dt>Required: lat, long, name</dt> 

</dl> <p>Locates places near the given coordinates which are similar in name.</p>
<p>Conceptually you would use this method to get a list of known places to choose from first. Then, if the desired place doesn't exist, make a request to &quot;add_place&quot; to create a new one.</p>
<p>The token contained in the response is the token needed to be able to create a new place.</p>
<p>Returns: HashRef</p> <dl> 
<dt><b>subscribe_list</b></dt> 

</dl> <dl> 
<dt>Parameters: owner_screen_name, owner_id, list_id, slug</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Subscribes the authenticated user to the specified list.</p>
<p>Returns: List</p> <dl> 
<dt><b>subscriptions</b></dt> 

</dl> <dl> 
<dt>Parameters: user_id, screen_name, count, cursor</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Obtain a collection of the lists the specified user is subscribed to, 20 lists per page by default. Does not include the user's own lists.</p>
<p>Returns: ArrayRef[List]</p> <dl> 
<dt><b>suggestion_categories</b></dt> 

</dl> <dl> 
<dt>Parameters: <i>none</i></dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the list of suggested user categories. The category slug can be used in the &quot;user_suggestions&quot; API method get the users in that category . Does not require authentication.</p>
<p>Returns: ArrayRef</p> <dl> 
<dt><b>test</b></dt> 

</dl> <dl> 
<dt>Parameters: <i>none</i></dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the string &quot;ok&quot; status code.</p>
<p>Returns: Str</p> <dl> 
<dt><b>trends_available</b></dt> 

</dl> <dl> 
<dt>Parameters: lat, long</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the locations with trending topic information. The response is an array of &quot;locations&quot; that encode the location's WOEID (a Yahoo! Where On Earth ID &lt;http://developer.yahoo.com/geo/geoplanet/&gt;) and some other human-readable information such as a the location's canonical name and country.</p>
<p>When the optional &quot;lat&quot; and &quot;long&quot; parameters are passed, the available trend locations are sorted by distance from that location, nearest to farthest.</p>
<p>Use the WOEID returned in the location object to query trends for a specific location.</p>
<p>Returns: ArrayRef[Location]</p> <dl> 
<dt><b>trends_current</b></dt> 
 
<dt><b>trends_current(exclude)</b></dt> 

</dl> <dl> 
<dt>Parameters: exclude</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the current top ten trending topics on Twitter. The response includes the time of the request, the name of each trending topic, and query used on Twitter Search results page for that topic.</p>
<p>Returns: HashRef</p> <dl> 
<dt><b>trends_daily</b></dt> 

</dl> <dl> 
<dt>Parameters: date, exclude</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the top 20 trending topics for each hour in a given day.</p>
<p>Returns: HashRef</p> <dl> 
<dt><b>trends_location</b></dt> 
 
<dt><b>trends_location(woeid)</b></dt> 

</dl> <dl> 
<dt>Parameters: woeid</dt> 
 
<dt>Required: woeid</dt> 

</dl> <p>Returns the top 10 trending topics for a specific location. The response is an array of &quot;trend&quot; objects that encode the name of the trending topic, the query parameter that can be used to search for the topic on Search, and the direct URL that can be issued against Search. This information is cached for five minutes, and therefore users are discouraged from querying these endpoints faster than once every five minutes. Global trends information is also available from this API by using a WOEID of 1.</p>
<p>Returns: ArrayRef[Trend]</p> <dl> 
<dt><b>trends_weekly</b></dt> 

</dl> <dl> 
<dt>Parameters: date, exclude</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the top 30 trending topics for each day in a given week.</p>
<p>Returns: HashRef</p> <dl> 
<dt><b>unsubscribe_list</b></dt> 

</dl> <dl> 
<dt>Parameters: list_id, slug, owner_screen_name, owner_id</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Unsubscribes the authenticated user from the specified list.</p>
<p>Returns: List</p> <dl> 
<dt><b>update</b></dt> 
 
<dt><b>update(status)</b></dt> 

</dl> <dl> 
<dt>Parameters: status, lat, long, place_id, display_coordinates, in_reply_to_status_id, trim_user, include_entities</dt> 
 
<dt>Required: status</dt> 

</dl> <p>Updates the authenticating user's status. Requires the status parameter specified. A status update with text identical to the authenticating user's current status will be ignored.</p>
<dl> 
<dt>status</dt> 
<dd>Required. The text of your status update. URL encode as necessary. Statuses over 140 characters will cause a 403 error to be returned from the API.</dd> 
<dt>in_reply_to_status_id</dt> 
<dd>Optional. The ID of an existing status that the update is in reply to. o Note: This parameter will be ignored unless the author of the tweet this parameter references is mentioned within the status text. Therefore, you must include @username, where username is the author of the referenced tweet, within the update.</dd> 
<dt>lat</dt> 
<dd>Optional. The location's latitude that this tweet refers to. The valid ranges for latitude is -90.0 to +90.0 (North is positive) inclusive. This parameter will be ignored if outside that range, if it is not a number, if geo_enabled is disabled, or if there not a corresponding long parameter with this tweet.</dd> 
<dt>long</dt> 
<dd>Optional. The location's longitude that this tweet refers to. The valid ranges for longitude is -180.0 to +180.0 (East is positive) inclusive. This parameter will be ignored if outside that range, if it is not a number, if geo_enabled is disabled, or if there not a corresponding lat parameter with this tweet.</dd> 
<dt>place_id</dt> 
<dd>Optional. The place to attach to this status update. Valid place_ids can be found by querying &quot;reverse_geocode&quot;.</dd> 
<dt>display_coordinates</dt> 
<dd>Optional. By default, geo-tweets will have their coordinates exposed in the status object (to remain backwards compatible with existing API applications). To turn off the display of the precise latitude and longitude (but keep the contextual location information), pass &quot;display_coordinates =&quot; 0&gt; on the status update.</dd>
</dl> <p>Returns: Status</p> <dl> 
<dt><b>update_delivery_device</b></dt> 
 
<dt><b>update_delivery_device(device)</b></dt> 

</dl> <dl> 
<dt>Parameters: device</dt> 
 
<dt>Required: device</dt> 

</dl> <p>Sets which device Twitter delivers updates to for the authenticating user. Sending none as the device parameter will disable IM or SMS updates.</p>
<p>Returns: BasicUser</p> <dl> 
<dt><b>update_friendship</b></dt> 
 
<dt><b>update_friendship(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id, user_id, screen_name, device, retweets</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Allows you enable or disable retweets and device notifications from the specified user. All other values are assumed to be false. Requires authentication.</p>
<p>Returns: HashRef</p> <dl> 
<dt><b>update_list</b></dt> 

</dl> <dl> 
<dt>Parameters: list_id, slug, name, mode, description, owner_screen_name, owner_id</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Updates the specified list. The authenticated user must own the list to be able to update it.</p>
<p>Returns: List</p> <dl> 
<dt><b>update_profile</b></dt> 

</dl> <dl> 
<dt>Parameters: name, email, url, location, description, include_entities</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Sets values that users are able to set under the &quot;Account&quot; tab of their settings page. Only the parameters specified will be updated; to only update the &quot;name&quot; attribute, for example, only include that parameter in your request.</p>
<p>Returns: ExtendedUser</p> <dl> 
<dt><b>update_profile_background_image</b></dt> 
 
<dt><b>update_profile_background_image(image)</b></dt> 

</dl> <dl> 
<dt>Parameters: image, use</dt> 
 
<dt>Required: image</dt> 

</dl> <p>Updates the authenticating user's profile background image. The &quot;image&quot; parameter must be an arrayref with the same interpretation as the &quot;image&quot; parameter in the &quot;update_profile_image&quot; method. The &quot;use&quot; parameter allows you to specify whether to use the uploaded profile background or not. See that method's documentation for details.</p>
<p>Returns: ExtendedUser</p> <dl> 
<dt><b>update_profile_colors</b></dt> 

</dl> <dl> 
<dt>Parameters: profile_background_color, profile_text_color, profile_link_color, profile_sidebar_fill_color, profile_sidebar_border_color</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Sets one or more hex values that control the color scheme of the authenticating user's profile page on twitter.com. These values are also returned in the /users/show API method.</p>
<p>Returns: ExtendedUser</p> <dl> 
<dt><b>update_profile_image</b></dt> 
 
<dt><b>update_profile_image(image)</b></dt> 

</dl> <dl> 
<dt>Parameters: image</dt> 
 
<dt>Required: image</dt> 

</dl> <p>Updates the authenticating user's profile image. The &quot;image&quot; parameter is an arrayref with the following interpretation:</p>

<pre>  [ $file ]
  [ $file, $filename ]
  [ $file, $filename, Content_Type =&gt; $mime_type ]
  [ undef, $filename, Content_Type =&gt; $mime_type, Content =&gt; $raw_image_data ]
</pre>
<p>The first value of the array ($file) is the name of a file to open. The second value ($filename) is the name given to Twitter for the file. If $filename is not provided, the basename portion of $file is used. If $mime_type is not provided, it will be provided automatically using <b>LWP::MediaTypes::guess_media_type()</b>.</p>
<p>$raw_image_data can be provided, rather than opening a file, by passing &quot;undef&quot; as the first array value.</p>
<p>Returns: ExtendedUser</p> <dl> 
<dt><b>update_with_media</b></dt> 
 
<dt><b>update_with_media(status, media)</b></dt> 

</dl> <dl> 
<dt>Parameters: status, media[], possibly_sensitive, in_reply_to_status_id, lat, long, place_id, display_coordinates</dt> 
 
<dt>Required: status, media</dt> 

</dl> <p>Updates the authenticating user's status and attaches media for upload.</p>
<p>The &quot;media[]&quot; parameter is an arrayref with the following interpretation:</p>

<pre>  [ $file ]
  [ $file, $filename ]
  [ $file, $filename, Content_Type =&gt; $mime_type ]
  [ undef, $filename, Content_Type =&gt; $mime_type, Content =&gt; $raw_image_data ]
</pre>
<p>The first value of the array ($file) is the name of a file to open. The second value ($filename) is the name given to Twitter for the file. If $filename is not provided, the basename portion of $file is used. If $mime_type is not provided, it will be provided automatically using <b>LWP::MediaTypes::guess_media_type()</b>.</p>
<p>$raw_image_data can be provided, rather than opening a file, by passing &quot;undef&quot; as the first array value.</p>
<p>The Tweet text will be rewritten to include the media URL(s), which will reduce the number of characters allowed in the Tweet text. If the URL(s) cannot be appended without text truncation, the tweet will be rejected and this method will return an HTTP 403 error.</p>
<p>Returns: Status</p> <dl> 
<dt><b>user_suggestions</b></dt> 
 
<dt><b>user_suggestions(category)</b></dt> 
 
<dt>alias: follow_suggestions</dt> 

</dl> <dl> 
<dt>Parameters: category, lang</dt> 
 
<dt>Required: category</dt> 

</dl> <p>Access the users in a given category of the Twitter suggested user list and return their most recent status if they are not a protected user. Currently supported values for optional parameter &quot;lang&quot; are &quot;en&quot;, &quot;fr&quot;, &quot;de&quot;, &quot;es&quot;, &quot;it&quot;. Does not require authentication.</p>
<p>Returns: ArrayRef</p> <dl> 
<dt><b>user_timeline</b></dt> 

</dl> <dl> 
<dt>Parameters: id, user_id, screen_name, since_id, max_id, count, page, skip_user, trim_user, include_entities, include_rts</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the 20 most recent statuses posted from the authenticating user. It's also possible to request another user's timeline via the id parameter. This is the equivalent of the Web /archive page for your own user, or the profile page for a third party.</p>
<p>Returns: ArrayRef[Status]</p> <dl> 
<dt><b>users_search</b></dt> 
 
<dt><b>users_search(q)</b></dt> 
 
<dt>alias: find_people</dt> 
 
<dt>alias: search_users</dt> 

</dl> <dl> 
<dt>Parameters: q, per_page, page, include_entities</dt> 
 
<dt>Required: q</dt> 

</dl> <p>Run a search for users similar to Find People button on Twitter.com; the same results returned by people search on Twitter.com will be returned by using this API (about being listed in the People Search). It is only possible to retrieve the first 1000 matches from this API.</p>
<p>Returns: ArrayRef[Users]</p> <dl> 
<dt><b>verify_credentials</b></dt> 
 
<dt><b>verify_credentials(include_entities)</b></dt> 

</dl> <dl> 
<dt>Parameters: include_entities</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns an HTTP 200 OK response code and a representation of the requesting user if authentication was successful; returns a 401 status code and an error message if not. Use this method to test if supplied user credentials are valid.</p>
<p>Returns: ExtendedUser</p> <h2>Search API Methods</h2>
<dl> 
<dt><b>search</b></dt> 
 
<dt><b>search(q)</b></dt> 

</dl> <dl> 
<dt>Parameters: q, callback, lang, locale, rpp, page, since_id, until, geocode, show_user, result_type</dt> 
 
<dt>Required: q</dt> 

</dl> <p>Returns a HASH reference with some meta-data about the query including the &quot;next_page&quot;, &quot;refresh_url&quot;, and &quot;max_id&quot;. The statuses are returned in &quot;results&quot;. To iterate over the results, use something similar to:</p>

<pre>    my $r = $nt-&gt;search($searh_term);
    for my $status ( @{$r-&gt;{results}} ) {
        print &quot;$status-&gt;{text}\n&quot;;
    }
</pre>
<p>Returns: HashRef</p> <h2>ERROR HANDLING</h2>
<p>When &quot;Net::Twitter::Lite&quot; encounters a Twitter API error or a network error, it throws a &quot;Net::Twitter::Lite::Error&quot; object. You can catch and process these exceptions by using &quot;eval&quot; blocks and testing $@:</p>

<pre>    eval {
        my $statuses = $nt-&gt;friends_timeline(); # this might die!
        for my $status ( @$statuses ) {
            #...
        }
    };
    if ( $@ ) {
        # friends_timeline encountered an error
        if ( blessed $@ &amp;&amp; $@-&gt;isa('Net::Twitter::Lite::Error' ) {
            #... use the thrown error obj
            warn $@-&gt;error;
        }
        else {
            # something bad happened!
            die $@;
        }
    }
</pre>
<p>&quot;Net::Twitter::Lite::Error&quot; stringifies to something reasonable, so if you don't need detailed error information, you can simply treat $@ as a string:</p>

<pre>    eval { $nt-&gt;update($status) };
    if ( $@ ) {
        warn &quot;update failed because: $@\n&quot;;
    }
</pre> <h2>AUTHENTICATION</h2>
<p>Net::Twitter::Lite currently supports both Basic Authentication and OAuth. The choice of authentication strategies is determined by the options passed to &quot;new&quot; or the use of the &quot;credentials&quot; method. An error will be thrown if options for both strategies are provided.</p> <h3>BASIC AUTHENTICATION</h3>
<p>To use Basic Authentication, pass the &quot;username&quot; and &quot;password&quot; options to &quot;new&quot;, or call &quot;credentials&quot; to set them. When Basic Authentication is used, the &quot;Authorization&quot; header is set on each authenticated API call.</p> <h3>OAUTH AUTHENTICATION</h3>
<p>To use OAuth authentication, pass the &quot;consumer_key&quot; and &quot;consumer_secret&quot; options to new.</p>
<p>Net::OAuth::Simple must be installed in order to use OAuth and an error will be thrown if OAuth is attempted without it. Net::Twitter::Lite does not <i>require</i> Net::OAuth::Simple, making OAuth an optional feature.</p> <h3>OAUTH EXAMPLES</h3>
<p>See the &quot;examples&quot; directory included in this distribution for full working examples using OAuth.</p>
<p>Here's how to authorize users as a desktop app mode:</p>

<pre>  use Net::Twitter::Lite;
  my $nt = Net::Twitter::Lite-&gt;new(
      consumer_key    =&gt; &quot;YOUR-CONSUMER-KEY&quot;,
      consumer_secret =&gt; &quot;YOUR-CONSUMER-SECRET&quot;,
  );
  # You'll save the token and secret in cookie, config file or session database
  my($access_token, $access_token_secret) = restore_tokens();
  if ($access_token &amp;&amp; $access_token_secret) {
      $nt-&gt;access_token($access_token);
      $nt-&gt;access_token_secret($access_token_secret);
  }
  unless ( $nt-&gt;authorized ) {
      # The client is not yet authorized: Do it now
      print &quot;Authorize this app at &quot;, $nt-&gt;get_authorization_url, &quot; and enter the PIN#\n&quot;;
      my $pin = &lt;STDIN&gt;; # wait for input
      chomp $pin;
      my($access_token, $access_token_secret, $user_id, $screen_name) =
          $nt-&gt;request_access_token(verifier =&gt; $pin);
      save_tokens($access_token, $access_token_secret); # if necessary
  }
  # Everything's ready
</pre>
<p>In a web application mode, you need to save the oauth_token and oauth_token_secret somewhere when you redirect the user to the OAuth authorization URL.</p>

<pre>  sub twitter_authorize : Local {
      my($self, $c) = @_;
      my $nt = Net::Twitter::Lite-&gt;new(%param);
      my $url = $nt-&gt;get_authorization_url(callback =&gt; $callbackurl);
      $c-&gt;response-&gt;cookies-&gt;{oauth} = {
          value =&gt; {
              token =&gt; $nt-&gt;request_token,
              token_secret =&gt; $nt-&gt;request_token_secret,
          },
      };
      $c-&gt;response-&gt;redirect($url);
  }
</pre>
<p>And when the user returns back, you'll reset those request token and secret to upgrade the request token to access token.</p>

<pre>  sub twitter_auth_callback : Local {
      my($self, $c) = @_;
      my %cookie = $c-&gt;request-&gt;cookies-&gt;{oauth}-&gt;value;
      my $nt = Net::Twitter::Lite-&gt;new(%param);
      $nt-&gt;request_token($cookie{token});
      $nt-&gt;request_token_secret($cookie{token_secret});
      my $verifier = $c-&gt;req-&gt;param-&gt;{oauth_verifier};
      my($access_token, $access_token_secret, $user_id, $screen_name) =
          $nt-&gt;request_access_token(verifier =&gt; $verifier);
      # Save $access_token and $access_token_secret in the database associated with $c-&gt;user
  }
</pre>
<p>Later on, you can retrieve and reset those access token and secret before calling any Twitter API methods.</p>

<pre>  sub make_tweet : Local {
      my($self, $c) = @_;
      my($access_token, $access_token_secret) = ...;
      my $nt = Net::Twitter::Lite-&gt;new(%param);
      $nt-&gt;access_token($access_token);
      $nt-&gt;access_token_secret($access_token_secret);
      # Now you can call any Net::Twitter::Lite API methods on $nt
      my $status = $c-&gt;req-&gt;param('status');
      my $res = $nt-&gt;update({ status =&gt; $status });
  }
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>Net::Twitter::Lite::WithAPIv1_1</dt> 
<dd>With support for Twitter API v1.1</dd> 
<dt>Net::Twitter::Lite::Error</dt> 
<dd>The &quot;Net::Twitter::Lite&quot; exception object.</dd> 
<dt>&lt;http://apiwiki.twitter.com/Twitter-API-Documentation&gt;</dt> 
<dd>This is the official Twitter API documentation. It describes the methods and their parameters in more detail and may be more current than the documentation provided with this module.</dd> 
<dt>LWP::UserAgent::POE</dt> 
<dd>This LWP::UserAgent compatible class can be used in POE based application along with Net::Twitter::Lite to provide concurrent, non-blocking requests.</dd>
</dl> <h2>SUPPORT</h2>
<p>Please report bugs to &quot;bug-net-twitter@rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Dist/Display.html?Queue=Net-Twitter&gt;.</p>
<p>Join the Net::Twitter IRC channel at &lt;irc://irc.perl.org/net-twitter&gt;.</p>
<p>Follow perl_api: &lt;http://twitter.com/perl_api&gt;.</p>
<p>Track Net::Twitter::Lite development at &lt;http://github.com/semifor/net-twitter-lite&gt;.</p> <h2>AUTHOR</h2>
<p>Marc Mims &lt;marc@questright.com&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Chris Page &lt;chris@starforge.co.uk&gt;</p> <h2>LICENSE</h2>
<p>Copyright (c) 2013 Marc Mims</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

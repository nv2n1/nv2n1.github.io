---
title: "LWP::Authen::OAuth2(3)"
name: "lwp-authen-oauth2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lwp-authen-oauth2/"
description: "LWP::Authen::OAuth2 – Make requests to OAuth2 APIs."
---

<p>LWP::Authen::OAuth2 – Make requests to OAuth2 APIs.</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>SYNOPSIS</h2>
<p>OAuth 2 is a protocol that lets a user tell a service provider that a consumer has permission to use the service provider's APIs to do things that require access to the user's account. This module tries to make life easier for someone who wants to write a consumer in Perl.</p><p>Specifically it provides convenience methods for all of the requests that are made to the service provider as part of the permission handshake, and after that will proxy off of LWP::UserAgent to let you send properly authenticated requests to the API that you are trying to use. When possible, this will include transparent refresh/retry logic for access tokens expiration.</p><p>For a full explanation of OAuth 2, common terminology, the requests that get made, and the necessary tasks that this module does not address, please see LWP::Authen::OAuth2::Overview</p><p>This module will not help with OAuth 1. See the similarly named but unrelated LWP::Authen::OAuth for a module that can help with that.</p><p>Currently LWP::Authen::OAuth2 provides ready-to-use classes to use OAuth2 with</p><ul> <li>Dwolla <p>LWP::Authen::OAuth2::ServiceProvider::Dwolla</p> <p>implemented by Adi Fairbank &lt;https://github.com/adifairbank&gt;</p> </li> <li>Google <p>LWP::Authen::OAuth2::ServiceProvider::Google</p> </li> <li>Line <p>LWP::Authen::OAuth2::ServiceProvider::Line</p> <p>implemented by Adam Millerchip &lt;https://github.com/amillerchip&gt;</p> </li> <li>Strava <p>LWP::Authen::OAuth2::ServiceProvider::Strava</p> <p>implemented by Leon Wright &lt;https://github.com/techman83&gt;</p> </li> <li>Withings <p>LWP::Authen::OAuth2::ServiceProvider::Withings</p> <p>implemented by Brian Foley &lt;https://github.com/foleybri&gt;</p> </li> <li>Yahoo <p>LWP::Authen::OAuth2::ServiceProvider::Yahoo</p> <p>implemented by Michael Stevens &lt;https://github.com/michael-stevens&gt;</p> </li>
</ul><p>You can also access any other OAuth2 service by setting up a plain "LWP::Authen::OAuth2" object. If you do, and the service provider might be of interest to other people, please submit a patch so we can include it in this distribution, or release it as a standalone package.</p><p>Here are examples of simple usage.</p><pre><code>    use LWP::Authen::OAuth2;
    # Constructor
    my $oauth2 = LWP::Authen::OAuth2-&gt;new(
                     client_id =&gt; "Public from service provider",
                     client_secret =&gt; "s3cr3t fr0m svc prov",
                     service_provider =&gt; "Google",
                     redirect_uri =&gt; "https://your.url.com/",
                     # Optional hook, but recommended.
                     save_tokens =&gt; \&amp;save_tokens,
                     save_tokens_args =&gt; [ $dbh ],
                     # This is for when you have tokens from last time.
                     token_string =&gt; $token_string.
                 );
    # URL for user to go to to start the process.
    my $url = $oauth2-&gt;authorization_url();
    # The authorization_url sends the user to the service provider to
    # say that you want to be authorized.  After the user confirms that
    # request, the service provider sends the user back to you with a
    # code.  This might be a CGI parameter, something that the user is
    # supposed to paste to you - that's between you and the service
    # provider.
    # Assuming that you have your code, get your tokens from the service
    # provider.
    $oauth2-&gt;request_tokens(code =&gt; $code);
    # Get your token as a string you can easily store, pass around, etc.
    # If you have a save_tokens callback, that gets passed this string
    # whenever the tokens change.
    #
    # This string bears a suspicious resemblance to serialized JSON.
    my $token_string = $oauth2-&gt;token_string,
    # Access the API.  Consult the service_provider's documentation for when
    # to use which type of request.  Note that argument processing is the
    # same as in LWP.  Thus the parameters array and headers hash are both
    # optional.
    $oauth2-&gt;get($url, %header);
    $oauth2-&gt;post($url, \@parameters, %header);
    $oauth2-&gt;put($url, %header);
    $oauth2-&gt;delete($url, %header);
    $oauth2-&gt;head($url, %header);
    # And if you need more flexibility, you can use LWP::UserAgent's request
    # method
    $oauth2-&gt;request($http_request, $content_file);
    # In some flows you can refresh tokens, in others you have to go through
    # the handshake yourself.  This method lets you know whether a refresh
    # looks possible.
    $oauth2-&gt;can_refresh_tokens();
    # This method lets you know when it is time to reauthorize so that you
    # can find out in a nicer way than failing an API call.
    $oauth2-&gt;should_refresh();</code></pre><h2>CONSTRUCTOR</h2>
<p>When you call &quot;LWP::Authen::OAuth2-&gt;new(...)&quot;, arguments are passed as a key/value list. They are processed in the following phases:</p>
<dl> 
<dt>Construct service provider</dt> 
 
<dt>Service provider collects arguments it wants</dt> 
 
<dt>LWP::Authen::OAuth2 overrides defaults from arguments</dt> 
 
<dt>Sanity check</dt> 

</dl>
<p>Here are those phases in more detail.</p>
<dl> 
<dt>Construct service provider</dt> 
<dd>There are two ways to construct a service provider.</dd>
</dl> <dl> 
<dt>Prebuilt class</dt> 
<dd>To load a prebuilt class you just need one or two arguments.</dd>
</dl> <dl> 
<dt>&quot;service_provider =&gt; $Foo,&quot;</dt> 
<dd>In the above construct, $Foo identifies the base class for your service provider. The actual class will be the first of the following two classes that can be loaded. Failure to find either is an error.  <pre>    LWP::Authen::OAuth2::ServiceProvider $Foo
    $Foo
    </pre> <p>A list of prebuilt service provider classes is in LWP::Authen::OAuth2::ServiceProvider as well as instructions for making a new one.</p> </dd> 
<dt>&quot;client_type =&gt; $name_of_client_type&quot;</dt> 
<dd>Some service providers will keep track of your client type (&quot;webserver&quot; application, &quot;installed&quot; application, etc), and will treat them differently. A base service provider class can choose to accept a &quot;client_type&quot; parameter to let it know what to expect. <p>Whether this is done, and the allowable values, are up to the service provider class.</p> </dd>
</dl> 
<dl> 
<dt>Built on the fly</dt> 
<dd>The behavior of simple service providers can be described on the fly without needing a prebuilt class. To do that, the following arguments can be filled with arguments from your service provider:</dd>
</dl> <dl> 
<dt>&quot;authorization_endpoint =&gt; $auth_url,&quot;</dt> 
<dd>This is the URL which the user is directed to in the authorization request.</dd> 
<dt>&quot;token_endpoint =&gt; $token_url,&quot;</dt> 
<dd>This is the URL which the consumer goes to for tokens.</dd> 
<dt>Various optional fields</dt> 
<dd>LWP::Authen::OAuth2::ServiceProvider documents many methods that are available to customize the actual requests made, and defaults available. Simple service providers can likely get by without this, but here is a list of those methods that can be specified instead in the constructor:  <pre>    # Arrayrefs
    required_init
    optional_init
    authorization_required_params
    authorization_optional_params
    request_required_params
    request_optional_params
    refresh_required_params
    refresh_optional_params
    # Hashrefs
    authorization_default_params
    request_default_params
    refresh_default_params
    </pre> </dd>
</dl> 
<dl> 
<dt>Service provider collects arguments it wants</dt> 
<dd>In general, arguments passed into the constructor do not have to be passed into individual method calls. Furthermore in order to be able to do the automatic token refresh for you, the constructor must include the arguments that will be required. <p>By default you are required to pass your &quot;client_id&quot; and &quot;client_secret&quot;. And optionally can pass a &quot;redirect_uri&quot; and &quot;scope&quot;. (The omission of &quot;state&quot; is a deliberate hint that if you use that field, you should be generating random values on the fly. And not trying to go to some reasonable default.)</p> <p>However what is required is up to the service provider.</p> </dd> 
<dt>LWP::Authen::OAuth2 overrides defaults from arguments</dt> 
<dd>The following defaults are available to be overridden in the constructor, or can be overridden later. In the unlikely event that there is a conflict with the service provider's arguments, these will have to be overridden later.</dd>
</dl> <dl> 
<dt>&quot;error_handler =&gt; \&amp;error_handler,&quot;</dt> 
<dd>Specifies the function that will be called when errors happen. The default is &quot;Carp::croak&quot;.</dd> 
<dt>&quot;is_strict =&gt; $bool,&quot;</dt> 
<dd>Is strict mode on? If it is, then excess parameters to requests that are part of the authorization process will trigger errors. If it is not, then excess arguments are passed to the service provider as is, who according to the specification is supposed to ignore them. <p>Strict mode is the default.</p> </dd> 
<dt>&quot;early_refresh_time =&gt; $seconds,&quot;</dt> 
<dd>How many seconds before the end of estimated access token expiration you will have &quot;should_refresh&quot; start returning true.</dd> 
<dt>&quot;prerefresh =&gt; \&amp;prerefresh,&quot;</dt> 
<dd>A handler to be called before attempting to refresh tokens. It is passed the $oauth2 object. If it returns a token string, that will be used to generate tokens instead of going to the service provider. <p>The purpose of this hook is so that, even if you have multiple processes accessing an API simultaneously, only one of them will try to refresh tokens with the service provider. (Service providers may dislike having multiple refresh requests arrive at once from the same consumer for the same user.)</p> <p>By default this is not provided.</p> </dd> 
<dt>&quot;save_tokens =&gt; \&amp;save_tokens,&quot;</dt> 
<dd>Whenever tokens are returned from the service provider, this callback will receive a token string that can be stored and then retrieved in another process that needs to construct a $oauth2 object. <p>By default this is not provided. However if you intend to access the API multiple times from multiple processes, it is recommended.</p> </dd> 
<dt>&quot;save_tokens_args =&gt; [ args ],&quot;</dt> 
<dd>Additional arguments passed to the save_tokens callback function after the token string. This can be used to pass things like database handles or other data to the callback along with the token string. Provide a reference to an array of arguments in the constructure. When the callback is called the arguments are passed to the callback as an array, so in the example below $arg1 will be &quot;foo&quot; and $arg2 will be &quot;bar&quot;  <pre>    ...
    save_tokens =&gt; \&amp;save_tokens,
    save_tokens_args =&gt; [ &quot;foo&quot;, &quot;bar&quot; ],
    ...
    sub save_tokens {
        my ($token_string, $arg1, $arg2) = @_;
        ...
    }
    </pre> </dd> 
<dt>&quot;token_string =&gt; $token_string,&quot;</dt> 
<dd>Supply tokens generated in a previous request so that you don't have to ask the service provider for new ones. Some service providers refuse to hand out tokens too quickly, so this can be important.</dd> 
<dt>&quot;user_agent =&gt; $ua,&quot;</dt> 
<dd>What user agent gets used under the hood? Defaults to a new LWP::UserAgent created on the fly.</dd>
</dl> 
<dl> 
<dt>Sanity check</dt> 
<dd>Any arguments that are left over are assumed to be mistakes and a fatal warning is generated.</dd>
</dl>  <h2>METHODS</h2>
<p>Once you have an object, the following methods may be useful for writing a consumer.</p> <h3>&quot;$oauth2-&gt;authorization_url(%opts)&quot;</h3>
<p>Generate a URL for the user to go to to request permissions. By default the &quot;response_type&quot; and &quot;client_id&quot; are defaulted, and all of &quot;redirect_uri&quot;, &quot;state&quot; and &quot;scope&quot; are optional but not required. However in practice this all varies by service provider and client type, so look for documentation on that for the actual list that you need.</p> <h3>&quot;$oauth2-&gt;request_tokens(%opts)&quot;</h3>
<p>Request tokens from the service provider (if possible). By default the &quot;grant_type&quot;, &quot;client_id&quot; and &quot;client_secret&quot; are defaulted, and the &quot;scope&quot; is required. However in practice this all varies by service provider and client type, so look for documentation on that for the actual list that you need.</p> <h3>&quot;$oauth2-&gt;get(...)&quot;</h3>
<p>Issue a &quot;get&quot; request to an OAuth 2 protected URL, just like you would using LWP::UserAgent to a normal URL.</p> <h3>&quot;$oauth2-&gt;head(...)&quot;</h3>
<p>Issue a &quot;head&quot; request to an OAuth 2 protected URL, just like you would using LWP::UserAgent to a normal URL.</p> <h3>&quot;$oauth2-&gt;post(...)&quot;</h3>
<p>Issue a &quot;post&quot; request to an OAuth 2 protected URL, just like you would using LWP::UserAgent to a normal URL.</p> <h3>&quot;$oauth2-&gt;delete(...)&quot;</h3>
<p>Issue a &quot;delete&quot; request to an OAuth 2 protected URL, similar to the previous examples. (This shortcut is not by default available with LWP::UserAgent.)</p> <h3>&quot;$oauth2-&gt;put(...)&quot;</h3>
<p>Issue a &quot;put&quot; request to an OAuth 2 protected URL, similar to the previous examples. (This shortcut is not by default available with LWP::UserAgent.)</p> <h3>&quot;$oauth2-&gt;request(...)&quot;</h3>
<p>Issue any &quot;request&quot; that you could issue with LWP::UserAgent, except that it will be properly signed to go to an OAuth 2 protected URL.</p> <h3>&quot;$oauth2-&gt;make_api_call($uri, $params, $headers)&quot;</h3>
<p>This is a convenience method which makes a call to an OAuth2 API endpoint given by $uri, and returns the JSON response decoded to a hash. If the $params hashref arg is set, its contents will be JSON encoded and sent as POST request content; otherwise it will make a GET request. Optional $headers may be sent which will be passed through to &quot;$oauth-&gt;get()&quot; or &quot;$oauth-&gt;post()&quot;.</p>
<p>If the call succeeds, it will return the response's JSON content decoded as hash, or if no response body was returned, a value of 1 to indicate success. On failure returns undef, and error message is available from &quot;$oauth2-&gt;api_call_error()&quot;.</p> <h3>&quot;$oauth2-&gt;api_call_error()&quot;</h3>
<p>If an error occurred in &quot;$oauth2-&gt;make_api_call()&quot;, this method will return it. The error message comes from &quot;HTTP::Response-&gt;error_as_HTML()&quot;.</p> <h3>&quot;$oauth2-&gt;api_url_base()&quot;</h3>
<p>Returns the base URL of the service provider, which is sometimes useful to be used in the content of OAuth2 API calls.</p> <h3>&quot;$oauth2-&gt;can_refresh_tokens&quot;</h3>
<p>Is sufficient information available to try to refresh tokens?</p> <h3>&quot;$oauth2-&gt;should_refresh()&quot;</h3>
<p>Is it time to refresh tokens?</p> <h3>&quot;$oauth2-&gt;set_early_refresh_time($seconds)&quot;</h3>
<p>Set how many seconds before the end of token expiration the method &quot;should_refresh&quot; will start turning true. Values over half the initial expiration time of access tokens will be ignored to avoid refreshing too often. This defaults to 300.</p> <h3>&quot;$oauth2-&gt;expires_time()&quot;</h3>
<p>Returns the raw epoch expiration time of the current access token. Typically this is 3600 seconds greater than the time of token creation.</p> <h3>&quot;$oauth2-&gt;set_is_strict($mode)&quot;</h3>
<p>Set strict mode on/off. See the discussion of &quot;is_strict&quot; in the constructor for an explanation of what it does.</p> <h3>&quot;$oauth2-&gt;set_error_handler(\&amp;error_handler)&quot;</h3>
<p>Set the error handler. See the discussion of &quot;error_handler&quot; in the constructor for an explanation of what it does.</p> <h3>&quot;$oauth2-&gt;set_prerefresh(\&amp;prerefresh)&quot;</h3>
<p>Set the prerefresh handler. See the discussion of &quot;prerefresh_handler&quot; in the constructor for an explanation of what it does.</p> <h3>&quot;$oauth2-&gt;set_save_tokens($ua)&quot;</h3>
<p>Set the save tokens handler. See the discussion of &quot;save_tokens&quot; in the constructor for an explanation of what it does.</p> <h3>&quot;$oauth2-&gt;set_user_agent($ua)&quot;</h3>
<p>Set the user agent. This should respond to the same methods that a LWP::UserAgent responds to.</p> <h3>&quot;$oauth2-&gt;user_agent()&quot;</h3>
<p>Get the user agent. The default if none was explicitly set is a new LWP::UserAgent object.</p> <h3>Contributors</h3>
<ul> <li>Leon Wright &lt;https://github.com/techman83&gt;</li> <li>Thomas Klausner &lt;https://github.com/domm&gt;</li> <li>Alex Dutton &lt;https://github.com/alexdutton&gt;</li> <li>Chris &lt;https://github.com/TheWatcher&gt;</li> <li>Adi Fairbank &lt;https://github.com/adifairbank&gt;</li> <li>Adam Millerchip &lt;https://github.com/amillerchip&gt;</li> <li>Andre Bras &lt;https://github.com/whity&gt;</li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Rent.com &lt;http://www.rent.com&gt; for their generous support in letting me develop and release this module. My thanks also to Nick Wellnhofer &lt;wellnhofer@aevum.de&gt; for Net::Google::Analytics::OAuth2 which was very enlightening while I was trying to figure out the details of how to connect to Google with OAuth2.</p>
<p>Thanks to</p>
<ul> <li>Thomas Klausner &lt;https://github.com/domm&gt; for reporting that client type specific parameters were not available when the client type was properly specified</li> <li>Alex Dutton &lt;https://github.com/alexdutton&gt; for making &quot;ServiceProvider&quot; work without requiring subclassing.</li> <li>Leon Wright &lt;https://github.com/techman83&gt; for adding a Strava Service Provider and various bug fixes</li> <li>Adi Fairbank &lt;https://github.com/adifairbank&gt; for adding a Dwolla Service Provider and some other improvements</li> <li>Adam Millerchip &lt;https://github.com/amillerchip&gt; for adding a Line Service Provider and some refactoring</li> <li>Michael Stevens &lt;https://github.com/mstevens&gt; for adding a &quot;Yahoo | https://developer.yahoo.com&quot; Service Provider and some dist cleanup</li> <li>Nick Morrott for fixing some documentation typos</li>
</ul> <h2>AUTHORS</h2>
<ul> <li>Ben Tilly, &lt;btilly at gmail.com&gt;</li> <li>Thomas Klausner &lt;domm@plix.at&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 - 2022 by Ben Tilly, Rent.com, Thomas Klausner.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

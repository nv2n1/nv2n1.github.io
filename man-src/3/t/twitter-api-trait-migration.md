---
title: "Twitter::API::Trait::Migration(3)"
name: "twitter-api-trait-migration"
section: "3"
letter: "t"
url: "/docs/linux/man/3-twitter-api-trait-migration/"
description: "Twitter::API::Trait::Migration – Migration support Net::Twitter/::Lite users"
---

<p>Twitter::API::Trait::Migration – Migration support Net::Twitter/::Lite users</p> <h2>VERSION</h2>
<p>version 1.0006</p> <h2>DESCRIPTION</h2>
<p>Twitter::API is a rewrite of Net::Twitter. It's leaner, lighter, and has fasterXfewer dependencies, and less baggage. This trait helps Net::Twitter and Net::Twitter::Lite users migrate to Twitter::API by providing Net::Twitter compatible behavior where possible and warning politely where code should be changed.</p> <h2>Migrating from Net::Twitter</h2>
<p>Twitter::API requires a minimum perl version of 5.14.1. Make sure you have that.</p>
<p>Just change your constructor call:</p>

<pre>        my $client = Net::Twitter-&gt;new(
                traits =&gt; [ qw/API::RESTv1_1 OAuth RetryOnError/ ],
                consumer_key        =&gt; $key,
                consumer_secret     =&gt; $secret,
                access_token        =&gt; $token,
                access_token_secret =&gt; $token_secret,
        );
</pre>
<p>Becomes:</p>

<pre>        my $client = Twitter::API-&gt;new_with_traits(
                traits =&gt; [ qw/Migration ApiMethods RetryOnError/ ],
                consumer_key        =&gt; $key,
                consumer_secret     =&gt; $secret,
                access_token        =&gt; $token,
                access_token_secret =&gt; $token_secret,
        );
</pre>
<p>Differences:</p>
<ul> <li>replace &quot;new&quot; with &quot;new_with_traits&quot;</li> <li>replace trait &quot;API::RESTv1_1&quot; with &quot;ApiMethods&quot;</li> <li>drop trait &quot;OAuth&quot;, Twitter::API's core includes it</li> <li>add the Migration trait so Twitter::API will handle oauth key management in a Net::Twitter compatible way and warn</li>
</ul> <h3>Traits</h3>
<p>Twitter::API supports the following traits:</p>
<ul> <li>ApiMethods</li> <li>AppAuth</li> <li>DecodeHtmlEntities</li> <li>NormalizeBooleans</li> <li>RetryOnError</li> <li>Enchilada</li>
</ul>
<p><b>ApiMethods </b>is a direct replacement for Net::Twitter's API::RESTv1_1 trait.</p>
<p>Net::Twitter's <b>InflateObjects</b> trait will be released as a separate distribution to minimize Twitter::API's dependencies.</p>
<p>If you are using the Net::Twitter's <b>WrapResults</b> trait, Twitter::API provides a better way to access the what it provides. In list context, API calls return both the API call results and a Twitter::API::Context object that provides the same accessors and attributes <b>WrapResult</b> provided, including the <b>result</b> accessor.</p>
<p>So, if you had:</p>

<pre>    my $r = $client-&gt;home_timeline;
    $r-&gt;result;
    $r-&gt;rate_limit_remaining;
</pre>
<p>You can change that to:</p>

<pre>    my ( $result, $context ) = $client-&gt;home_timeline;
    $result;
    $context-&gt;rate_limit_remaining;
</pre>
<p>Or for the smallest change to your code:</p>

<pre>    my ( undef, $r ) = $client-&gt;home_timeline;
    $r-&gt;result; i            # same as before
    $r-&gt;rate_limit_remaning; # same as before
</pre>
<p>However, there is migration support for <b>WrapResult</b>. Call the constructor with option &quot;wrap_result =&gt; 1&quot; and Twitter::API will return the context object, only, for API calls. This should give you the same behavior you had with <b>WrapResult</b> while you modify your code. Twitter::API will warn when this option is used. You may disale warnings with &quot;$ENV{TWITTER_API_NO_MIGRATION_WARNINGS} = 1&quot;.</p>
<p>If you are using any other Net::Twitter traits, please contact the author of Twitter::API. Additional traits may be added to Twitter::API or released as separate distributions.</p>
<p>If you are using &quot;decode_html_entities =&gt; 1&quot; in Net::Twitter, drop that option and add trait <b>DecodeHtmlEntities</b>. Traits <b>AppAuth</b> and <b>RetryOnError</b> provide the same functionality in Twitter::API as their Net::Twitter counterparts. So, no changes required, there, if you're using them. (Although there is a change to one of <b>AppAuth</b>'s methods. See the &quot;OAuth changes&quot; discussion.)</p>
<p>NormalizeBooleans is something you'll probably want. See the NormalizeBooleans documentation.</p>
<p>Enchilda just bundles ApiMethods, NormalizeBooleans, RetryOnError, and DecodeHtmlEntities.</p> <h3>Other constructor options</h3>
<p>Drop option &quot;ssl =&gt; 1&quot;. It is no longer necessary. By default, all connections use SSL.</p>
<p>If you are setting <b>useragent_lass</b> and/or <b>useragent_args</b> to customize the user agent, just construct your own pass it to new with &quot;user_agent =&gt; $custom_user_agent&quot;.</p>
<p>If you are using <b>ua</b> to set a custom user agent, the attribute name has changed to <b>usre_agent</b>. So, pass it to new with &quot;user_agent =&gt; $custom_user_agent&quot;.</p>
<p>By default, Twitter::API uses HTTP::Thin as its user agent. You should be able to use any user agent you like, as long as it has a <b>request</b> method that takes an HTTP::Request and returns an HTTP::Response.</p>
<p>If you used <b>clientname</b>, <b>clientver</b>, <b>clienturl</b>, or <b>useragent</b>, see &quot;agent&quot; in Twitter::API and &quot;default_headers&quot; in Twitter::API. If all you're after is a custom User-Agent header, just pass &quot;agent =&gt; $user_agent_string&quot;. It will be used for both User-Agent header and the X-Twitter-Client header on requests. If you want to include your own application version and url, pass &quot;default_headers =&gt; \%my_request_headers&quot;.</p> <h3>OAuth changes</h3>
<p>Net::Twitter saved request and access tokens in the client instance as part of the 3-legged OAuth handshake. That was a poor design decision. Twitter::API returns request and access tokens to the caller. It is the caller's responsibility to store and cache them appropriately. Hovever, transitional support is provided, with client instance storage, so your code can run unmodified while you make the transition.</p>
<p>The following methods exist only for migration from Net::Twitter and will be removed in a future release. A warning is issued on each call to these methods. To disable the warnings, set &quot;$ENV{TWITTER_API_NO_MIGRATION_WARNINGS} = 1&quot;.</p>
<ul> <li><b>get_authentication_url</b> <p>replace with oauth_authentication_url <br/> or oauth_request_token and <br/> oauth_authentication_url</p> </li> <li><b>get_authorization_url</b> <p>replace with oauth_authorization_url or <br/> oauth_request_token and <br/> oauth_authorization_url</p> </li> <li><b>get_access_token</b> <p>replace with oauth_access_token</p> </li>
</ul>
<p>If you are using the <b>AppAuth</b> trait, replace <b>request_access_token</b> calls with <b>oauth2_token</b> calls. Method <b>oauth2_token</b> does not set the &quot;access_token&quot; attribute. Method &quot;request_access_token&quot; is provided for transitional support, only. It warns like the OAuth methods discussed above, and it sets the &quot;access_token&quot; attribute so existing code should work as expected during migration. It will be removed in a future release.</p> <h2>Migrating from Net::Twitter::Lite</h2>
<p>The discussion, above applies for Net::Twitter::Lite with a few exceptions.</p>
<p>Net::Twitter::Lite does not use traits. Change your constructor call from:</p>

<pre>    my $client = Net::Twitter::Lite::WithAPIv1_1-&gt;new(%args);
</pre>
<p>To:</p>

<pre>    my $client = Twitter::API-&gt;new_with_traits(
        traits =&gt; [ qw/Migration ApiMethods/ ],
        %args,
    );
</pre>
<p>If you're using the option <b>wrap_result</b>, see the discussion above about the Net::Twitter WrapResult trait. There is migration support for <b>wrap_result</b>. It will be removed in a future release.</p> <h2>AUTHOR</h2>
<p>Marc Mims &lt;marc@questright.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015-2021 by Marc Mims.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

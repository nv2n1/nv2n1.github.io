---
title: "Net::Twitter::Lite::WithAPIv1_1(3)"
name: "net-twitter-lite-withapiv1_1"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-twitter-lite-withapiv1_1/"
description: "Net::Twitter::Lite::WithAPIv1_1 – A perl interface to the Twitter API v1.1"
---

<p>Net::Twitter::Lite::WithAPIv1_1 – A perl interface to the Twitter API v1.1</p> <h2>VERSION</h2>
<p>version 0.12008</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::Twitter::Lite::WithAPIv1_1;
  use Scalar::Util 'blessed';
  my $nt = Net::Twitter::Lite::WithAPIv1_1-&gt;new(
      consumer_key        =&gt; $consumer_key,
      consumer_secret     =&gt; $consumer_secret,
      access_token        =&gt; $token,
      access_token_secret =&gt; $token_secret,
  );
  my $result = $nt-&gt;update('Hello, world!');
  eval {
      my $statuses = $nt-&gt;home_timeline({ since_id =&gt; $high_water, count =&gt; 100 });
      for my $status ( @$statuses ) {
          print "$status-&gt;{created_at} &lt;$status-&gt;{user}{screen_name}&gt; $status-&gt;{text}\n";
      }
  };
  if ( my $err = $@ ) {
      die $@ unless blessed $err &amp;&amp; $err-&gt;isa('Net::Twitter::Lite::Error');
      warn "HTTP Response Code: ", $err-&gt;code, "\n",
           "HTTP Message......: ", $err-&gt;message, "\n",
           "Twitter error.....: ", $err-&gt;error, "\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a perl interface to the Twitter APIs. See &lt;https://dev.twitter.com/docs/api/1.1/overview&gt; for a full description of the Twitter APIs.</p> <h2>RETURN VALUES</h2>
<p>Net::Twitter::Lite decodes the data structures returned by the Twitter API into native perl data structures (HASH references and ARRAY references). The full layout of those data structures are not documented, here. They change often, usually with the addition of new elements, and documenting all of those changes would be a significant challenge.</p>
<p>Instead, rely on the online Twitter API documentation and inspection of the returned data.</p>
<p>The Twitter API online documentation is located at &lt;https://dev.twitter.com/docs/api/1.1/overview&gt;.</p>
<p>To inspect the data, use Data::Dumper or similar module of your choice. Here's a simple example using Data::Dumper:</p>

<pre>    use Data::Dumper;
    my $r = $nt-&gt;search($search_term);
    print Dumper $r;
</pre>
<p>For more information on perl data structures, see perlreftut, perldsc, and perllol.</p> <h2>METHODS AND ARGUMENTS</h2>
<dl> 
<dt>new</dt> 
<dd>This constructs a &quot;Net::Twitter::Lite::WithAPIv1_1&quot; object. It takes several named parameters, all of them optional:</dd>
</dl> <dl> 
<dt>clientname</dt> 
<dd>The value for the &quot;X-Twitter-Client-Name&quot; HTTP header. It defaults to &quot;Perl Net::Twitter::Lite::WithAPIv1_1&quot;. Note: This option has nothing to do with the &quot;via&quot; application byline.</dd> 
<dt>clientver</dt> 
<dd>The value for the &quot;X-Twitter-Client-Version&quot; HTTP header. It defaults to current version of this module.</dd> 
<dt>clienturl</dt> 
<dd>The value for the &quot;X-Twitter-Client-URL&quot; HTTP header. It defaults to the search.cpan.org page for the &quot;Net::Twitter::Lite&quot; distribution.</dd> 
<dt>useragent_class</dt> 
<dd>The &quot;LWP::UserAgent&quot; compatible class used internally to make HTTP requests. It defaults to &quot;LWP::UserAgent&quot;. For POE based applications, consider using &quot;LWP::UserAgent::POE&quot;.</dd> 
<dt>useragent_args</dt> 
<dd>An HASH ref of arguments to pass to constructor of the class specified with &quot;useragent_class&quot;, above. It defaults to {} (an empty HASH ref).</dd> 
<dt>useragent</dt> 
<dd>The value for &quot;User-Agent&quot; HTTP header. It defaults to &quot;Net::Twitter::Lite::WithAPIv1_1/$VERSION (Perl)&quot;, where $VERSION is the current version of this module.</dd> 
<dt>source</dt> 
<dd>Twitter on longer uses the &quot;source&quot; parameter. Support for it remains in this module for any compatible services that may use it. It was originally used by Twitter to provide an &quot;via&quot; application byline.</dd> 
<dt>apiurl</dt> 
<dd>The URL for the Twitter API. This defaults to &quot;http://api.twitter.com/1.1&quot;. This option is available when the &quot;API::RESTv1_1&quot; trait is included.</dd> 
<dt>upload_url</dt> 
<dd>Base URL for media uploads. Defaults to &quot;https://upload.twitter.com/1.1&quot;.</dd> 
<dt>apirealm</dt> 
<dd>A string containing the Twitter API realm used for Basic Authentication. It defaults to &quot;Twitter API&quot;. This option is available when the &quot;API::RESTv1_1&quot; trait is included.</dd> 
<dt>identica</dt> 
<dd>If set to 1, &quot;Net::Twitter::Lite::WithAPIv1_1&quot; overrides the defaults for &quot;apiurl&quot;, &quot;apihost&quot;, and &quot;apirealm&quot; to &quot;http://identi.ca/api&quot;, &quot;identi.ca:80&quot;, and &quot;Laconica API&quot; respectively. It defaults to 0.</dd> 
<dt>consumer_key</dt> 
<dd>A string containing the OAuth consumer key provided by Twitter when an application is registered. This option is available when the &quot;OAuth&quot; trait is included.</dd> 
<dt>consumer_secret</dt> 
<dd>A string containing the OAuth consumer secret. This option is available when the &quot;OAuth&quot; trait is included.</dd> 
<dt>ssl</dt> 
<dd>If set to 1, an SSL connection will be used for all API calls. Defaults to 1.</dd> 
<dt>netrc</dt> 
<dd>(Optional) Sets the <i>machine</i> key to look up in &quot;.netrc&quot; to obtain credentials. If set to 1, will use the value of the &quot;netrc_machine&quot; option (below).  <pre>   # in .netrc
   machine api.twitter.com
     login YOUR_TWITTER_USER_NAME
     password YOUR_TWITTER_PASSWORD
   machine semifor.twitter.com
     login semifor
     password SUPERSECRET
   # in your perl program
   $nt = Net::Twitter::Lite::WithAPIv1_1-&gt;new(netrc =&gt; 1);
   $nt = Net::Twitter::Lite::WithAPIv1_1-&gt;new(netrc =&gt; 'semifor.twitter.com');
    </pre> </dd> 
<dt>netrc_machine</dt> 
<dd>(Optional) Sets the &quot;machine&quot; entry to look up in &quot;.netrc&quot; when &quot;&lt;netrc =&quot; 1&gt;&gt; is used. Defaults to &quot;api.twitter.com&quot;.</dd> 
<dt>wrap_result</dt> 
<dd>(Optional) If set to 1, this option will return an Net::Twitter::Lite::WrapResult object, which provides both the Twitter API result and the HTTP::Response object for the API call. See Net::Twitter::Lite::WrapResult for details.</dd>
</dl> 
<dl> 
<dt>credentials($username, $password)</dt> 
<dd>Set the credentials for Basic Authentication. This is helpful for managing multiple accounts.</dd>
</dl> <h2>AUTHENTICATION</h2>
<p>With Twitter API version 1.1, all API calls require OAuth. Other Twitter compatible services, like Identi.ca, accept Basic Authentication. So, this module provides support for both.</p>
<p>For OAuth authentication, provide &quot;consumer_key&quot; and &quot;consumer_secret&quot; arguments to &quot;new&quot;. Set &quot;access_token&quot; and &quot;access_token_secret&quot; for each call, or provide them as arguments to &quot;new&quot;.</p>
<p>For Basic Authentication, provide the &quot;username&quot; and &quot;password&quot; options to &quot;new&quot; or call the &quot;credentials&quot; method.</p>
<p>In addition to the arguments specified for each API method described below, an additional &quot;authenticate&quot; parameter can be passed. To request an &quot;Authorization&quot; header, pass &quot;authenticate =&gt; 1&quot;; to suppress an authentication header, pass &quot;authenticate =&gt; 0&quot;. Even if requested, an Authorization header will not be added if there are no user credentials (username and password for Basic Authentication; access tokens for OAuth).</p>
<p>This is probably only useful for non-Twitter sites that use the Twitter API and support unauthenticated calls.</p> <h2>API METHODS AND ARGUMENTS</h2>
<p>Most Twitter API methods take parameters. All API methods will accept a HASH ref of named parameters as specified in the Twitter API documentation. For convenience, many methods accept simple positional arguments. The positional parameter passing style is optional; you can always use the named parameters in a HASH reference if you prefer.</p>
<p>You may pass any number of required parameters as positional parameters. You must pass them in the order specified in the documentation for each method. Optional parameters must be passed as named parameters in a HASH reference. The HASH reference containing the named parameters must be the final parameter to the method call. Any required parameters not passed as positional parameters, must be included in the named parameter HASH reference.</p>
<p>For example, the REST API method &quot;update&quot; has one required parameter, &quot;status&quot;. You can call &quot;update&quot; with a HASH ref argument:</p>

<pre>    $nt-&gt;update({ status =&gt; 'Hello world!' });
</pre>
<p>Or, you can use the convenient, positional parameter form:</p>

<pre>    $nt-&gt;update('Hello world!');
</pre>
<p>The &quot;update&quot; method also has an optional parameter, &quot;in_reply_to_status_id&quot;. To use it, you <b>must</b> use the HASH ref form:</p>

<pre>    $nt-&gt;update({ status =&gt; 'Hello world!', in_reply_to_status_id =&gt; $reply_to });
</pre>
<p>You may use the convenient positional form for the required &quot;status&quot; parameter with the optional parameters specified in the named parameter HASH reference:</p>

<pre>    $nt-&gt;update('Hello world!', { in_reply_to_status_id =&gt; $reply_to });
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
</pre> <h3>Synthetic Arguments</h3>
<p>In addition to the arguments described in the Twitter API Documentation for each API method, these additional <i>synthetic</i> arguments are supported.</p>
<dl> 
<dt>authenticate</dt> 
<dd>When set to 1, an Authorization header for the API call will be provided; when set to 0, it will suppress the Authentication header. This argument overrides the defined authentication behavior for the API method. It is probably only useful for the &quot;rate_limit_satus&quot; method which returns different values for authenticated and unauthenticated calls. See &quot;AUTHENTICATION&quot; for more details.</dd>
</dl> <h2>API Methods</h2>
<dl> 
<dt><b>account_settings</b></dt> 

</dl> <dl> 
<dt>Parameters: <i>none</i></dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the current trend, geo and sleep time information for the authenticating user.</p>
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
<dt><b>blocking</b></dt> 
 
<dt>alias: blocks_list</dt> 

</dl> <dl> 
<dt>Parameters: cursor, include_entities, skip_status</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns an array of user objects that the authenticating user is blocking.</p>
<p>Returns: ArrayRef[BasicUser]</p> <dl> 
<dt><b>blocking_ids</b></dt> 
 
<dt>alias: blocks_ids</dt> 

</dl> <dl> 
<dt>Parameters: cursor, stringify_ids</dt> 
 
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
<dt>Parameters: user_id, screen_name, include_entities, skip_status</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Blocks the user specified in the &quot;user_id&quot; or &quot;screen_name&quot; parameter as the authenticating user. Returns the blocked user when successful. You can find out more about blocking in the Twitter Support Knowledge Base.</p>
<p>Returns: BasicUser</p> <dl> 
<dt><b>create_favorite</b></dt> 
 
<dt><b>create_favorite(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id, include_entities</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Favorites the status specified in the ID parameter as the authenticating user. Returns the favorite status when successful.</p>
<p>Returns: Status</p> <dl> 
<dt><b>create_friend</b></dt> 
 
<dt>alias: follow</dt> 
 
<dt>alias: follow_new</dt> 
 
<dt>alias: create_friendship</dt> 

</dl> <dl> 
<dt>Parameters: user_id, screen_name, follow</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Follows the user specified in the &quot;user_id&quot; or &quot;screen_name&quot; parameter as the authenticating user. Returns the befriended user when successful. Returns a string describing the failure condition when unsuccessful.</p>
<p>Returns: BasicUser</p> <dl> 
<dt><b>create_list</b></dt> 
 
<dt><b>create_list(name)</b></dt> 

</dl> <dl> 
<dt>Parameters: list_id, slug, name, mode, description, owner_screen_name, owner_id</dt> 
 
<dt>Required: name</dt> 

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
<dt>Parameters: user_id, screen_name, include_entities, skip_status</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Un-blocks the user specified in the &quot;user_id&quot; or &quot;screen_name&quot; parameter as the authenticating user. Returns the un-blocked user when successful.</p>
<p>Returns: BasicUser</p> <dl> 
<dt><b>destroy_direct_message</b></dt> 
 
<dt><b>destroy_direct_message(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id, include_entities</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Destroys the direct message specified in the required ID parameter. The authenticating user must be the recipient of the specified direct message.</p>
<p>Important: this method requires an access token with RWD (read, write, and direct message) permissions.</p>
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
 
<dt>alias: destroy_friendship</dt> 

</dl> <dl> 
<dt>Parameters: user_id, screen_name</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Discontinues friendship with the user specified in the &quot;user_id&quot; or &quot;screen_name&quot; parameter as the authenticating user. Returns the un-friended user when successful. Returns a string describing the failure condition when unsuccessful.</p>
<p>Returns: BasicUser</p> <dl> 
<dt><b>destroy_saved_search</b></dt> 
 
<dt><b>destroy_saved_search(id)</b></dt> 
 
<dt>alias: delete_saved_search</dt> 

</dl> <dl> 
<dt>Parameters: id</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Destroys a saved search. The search, specified by &quot;id&quot;, must be owned by the authenticating user.</p>
<p>Returns: SavedSearch</p> <dl> 
<dt><b>destroy_status</b></dt> 
 
<dt><b>destroy_status(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id, trim_user</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Destroys the status specified by the required ID parameter. The authenticating user must be the author of the specified status.</p>
<p>Returns: Status</p> <dl> 
<dt><b>direct_messages</b></dt> 

</dl> <dl> 
<dt>Parameters: since_id, max_id, count, page, include_entities, skip_status</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns a list of the 20 most recent direct messages sent to the authenticating user including detailed information about the sending and recipient users.</p>
<p>Important: this method requires an access token with RWD (read, write, and direct message) permissions.</p>
<p>Returns: ArrayRef[DirectMessage]</p> <dl> 
<dt><b>favorites</b></dt> 

</dl> <dl> 
<dt>Parameters: user_id, screen_name, count, since_id, max_id, include_entities</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the 20 most recent favorite statuses for the authenticating user or user specified by the ID parameter.</p>
<p>Returns: ArrayRef[Status]</p> <dl> 
<dt><b>followers</b></dt> 
 
<dt>alias: followers_list</dt> 

</dl> <dl> 
<dt>Parameters: user_id, screen_name, cursor</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns a cursored collection of user objects for users following the specified user.</p>
<p>Returns: HashRef</p> <dl> 
<dt><b>followers_ids</b></dt> 

</dl> <dl> 
<dt>Parameters: user_id, screen_name, cursor, stringify_ids</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns a reference to an array of numeric IDs for every user following the specified user. The order of the IDs may change from call to call. To obtain the screen names, pass the arrayref to &quot;lookup_users&quot;.</p>
<p>Use the optional &quot;cursor&quot; parameter to retrieve IDs in pages of 5000. When the &quot;cursor&quot; parameter is used, the return value is a reference to a hash with keys &quot;previous_cursor&quot;, &quot;next_cursor&quot;, and &quot;ids&quot;. The value of &quot;ids&quot; is a reference to an array of IDS of the user's followers. Set the optional &quot;cursor&quot; parameter to -1 to get the first page of IDs. Set it to the prior return's value of &quot;previous_cursor&quot; or &quot;next_cursor&quot; to page forward or backwards. When there are no prior pages, the value of &quot;previous_cursor&quot; will be 0. When there are no subsequent pages, the value of &quot;next_cursor&quot; will be 0.</p>
<p>Returns: HashRef|ArrayRef[Int]</p> <dl> 
<dt><b>friends</b></dt> 
 
<dt>alias: friends_list</dt> 

</dl> <dl> 
<dt>Parameters: user_id, screen_name, cursor</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns a cursored collection of user objects for users followed by the specified user.</p>
<p>Returns: HashRef</p> <dl> 
<dt><b>friends_ids</b></dt> 
 
<dt>alias: following_ids</dt> 

</dl> <dl> 
<dt>Parameters: user_id, screen_name, cursor, stringify_ids</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns a reference to an array of numeric IDs for every user followed by the specified user. The order of the IDs is reverse chronological.</p>
<p>Use the optional &quot;cursor&quot; parameter to retrieve IDs in pages of 5000. When the &quot;cursor&quot; parameter is used, the return value is a reference to a hash with keys &quot;previous_cursor&quot;, &quot;next_cursor&quot;, and &quot;ids&quot;. The value of &quot;ids&quot; is a reference to an array of IDS of the user's friends. Set the optional &quot;cursor&quot; parameter to -1 to get the first page of IDs. Set it to the prior return's value of &quot;previous_cursor&quot; or &quot;next_cursor&quot; to page forward or backwards. When there are no prior pages, the value of &quot;previous_cursor&quot; will be 0. When there are no subsequent pages, the value of &quot;next_cursor&quot; will be 0.</p>
<p>Returns: HashRef|ArrayRef[Int]</p> <dl> 
<dt><b>friendships_incoming</b></dt> 
 
<dt>alias: incoming_friendships</dt> 

</dl> <dl> 
<dt>Parameters: cursor, stringify_ids</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns an HASH ref with an array of numeric IDs in the &quot;ids&quot; element for every user who has a pending request to follow the authenticating user.</p>
<p>Returns: HashRef</p> <dl> 
<dt><b>friendships_outgoing</b></dt> 
 
<dt>alias: outgoing_friendships</dt> 

</dl> <dl> 
<dt>Parameters: cursor, stringify_ids</dt> 
 
<dt>Required: <i>none</i></dt> 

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
 
<dt>alias: show_list</dt> 

</dl> <dl> 
<dt>Parameters: list_id, slug, owner_screen_name, owner_id</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the specified list. Private lists will only be shown if the authenticated user owns the specified list.</p>
<p>Returns: List</p> <dl> 
<dt><b>get_lists</b></dt> 
 
<dt>alias: all_subscriptions</dt> 
 
<dt>alias: list_lists all_subscriptions</dt> 

</dl> <dl> 
<dt>Parameters: user_id, screen_name reverse</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns all lists the authenticating or specified user subscribes to, including their own. The user is specified using the user_id or screen_name parameters. If no user is given, the authenticating user is used.</p>
<p>A maximum of 100 results will be returned by this call. Subscribed lists are returned first, followed by owned lists. This means that if a user subscribes to 90 lists and owns 20 lists, this method returns 90 subscriptions and 10 owned lists. The reverse method returns owned lists first, so with &quot;reverse =&quot; 1&gt;, 20 owned lists and 80 subscriptions would be returned. If your goal is to obtain every list a user owns or subscribes to, use &lt;list_ownerships&gt; and/or &quot;list_subscriptions&quot; instead.</p>
<p>Returns: ArrayRef[Lists]</p> <dl> 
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
<dt>Parameters: since_id, max_id, count, exclude_replies, contributor_details, include_entities, trim_user</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the 20 most recent statuses, including retweets, posted by the authenticating user and that user's friends.</p>
<p>Returns: ArrayRef[Status]</p> <dl> 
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
<dt>Parameters: list_id, slug, owner_screen_name, owner_id, since_id, max_id, count, include_entities, include_rts</dt> 
 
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
 
<dt>alias: mentions_timeline</dt> 

</dl> <dl> 
<dt>Parameters: since_id, max_id, count, trim_user, include_entities, contributor_details</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the 20 most recent mentions (statuses containing @username) for the authenticating user.</p>
<p>Returns: ArrayRef[Status]</p> <dl> 
<dt><b>new_direct_message</b></dt> 
 
<dt><b>new_direct_message(text)</b></dt> 

</dl> <dl> 
<dt>Parameters: user_id, screen_name, text</dt> 
 
<dt>Required: text</dt> 

</dl> <p>Sends a new direct message to the specified user from the authenticating user. Requires both the user and text parameters. Returns the sent message when successful. In order to support numeric screen names, the &quot;screen_name&quot; or &quot;user_id&quot; parameters may be used instead of &quot;user&quot;.</p>
<p>Important: this method requires an access token with RWD (read, write, and direct message) permissions.</p>
<p>Returns: DirectMessage</p> <dl> 
<dt><b>no_retweet_ids</b></dt> 

</dl> <dl> 
<dt>Parameters: <i>none</i></dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns an ARRAY ref of user IDs for which the authenticating user does not want to receive retweets.</p>
<p>Returns: ArrayRef[UserIDs]</p> <dl> 
<dt><b>oembed</b></dt> 

</dl> <dl> 
<dt>Parameters: id, url, maxwidth, hide_media, hide_thread, omit_script, align, related, lang</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns information allowing the creation of an embedded representation of a Tweet on third party sites. See the oEmbed &lt;http://oembed.com/&gt; specification for information about the response format.</p>
<p>While this endpoint allows a bit of customization for the final appearance of the embedded Tweet, be aware that the appearance of the rendered Tweet may change over time to be consistent with Twitter's Display Requirements &lt;https://dev.twitter.com/terms/display-requirements&gt;. Do not rely on any class or id parameters to stay constant in the returned markup.</p>
<p>Returns: Status</p> <dl> 
<dt><b>profile_banner</b></dt> 

</dl> <dl> 
<dt>Parameters: user_id, screen_name</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns a hash reference mapping available size variations to URLs that can be used to retrieve each variation of the banner.</p>
<p>Returns: HashRef</p> <dl> 
<dt><b>rate_limit_status</b></dt> 
 
<dt><b>rate_limit_status(resources)</b></dt> 

</dl> <dl> 
<dt>Parameters: resources</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the remaining number of API requests available to the authenticated user before the API limit is reached for the current hour.</p>
<p>Use &quot;-&gt;rate_limit_status({ authenticate =&gt; 0 })&quot; to force an unauthenticated call, which will return the status for the IP address rather than the authenticated user. (Note: for a web application, this is the server's IP address.)</p>
<p>Returns: RateLimitStatus</p> <dl> 
<dt><b>remove_profile_banner</b></dt> 

</dl> <dl> 
<dt>Parameters: <i>none</i></dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Removes the uploaded profile banner for the authenticating user.</p>
<p>Returns: Nothing</p> <dl> 
<dt><b>report_spam</b></dt> 
 
<dt><b>report_spam(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: user_id, screen_name</dt> 
 
<dt>Required: id</dt> 

</dl> <p>The user specified in the id is blocked by the authenticated user and reported as a spammer.</p>
<p>Returns: User</p> <dl> 
<dt><b>retweet</b></dt> 
 
<dt><b>retweet(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: idtrim_user</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Retweets a tweet.</p>
<p>Returns: Status</p> <dl> 
<dt><b>retweets</b></dt> 
 
<dt><b>retweets(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id, count, trim_user</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Returns up to 100 of the first retweets of a given tweet.</p>
<p>Returns: Arrayref[Status]</p> <dl> 
<dt><b>retweets_of_me</b></dt> 
 
<dt>alias: retweeted_of_me</dt> 

</dl> <dl> 
<dt>Parameters: since_id, max_id, count, trim_user, include_entities, include_user_entities</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the 20 most recent tweets of the authenticated user that have been retweeted by others.</p>
<p>Returns: ArrayRef[Status]</p> <dl> 
<dt><b>reverse_geocode</b></dt> 
 
<dt><b>reverse_geocode(lat, long)</b></dt> 

</dl> <dl> 
<dt>Parameters: lat, long, accuracy, granularity, max_results, callback</dt> 
 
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
<dt><b>search</b></dt> 
 
<dt><b>search(q)</b></dt> 

</dl> <dl> 
<dt>Parameters: q, count, callback, lang, locale, rpp, since_id, max_id, until, geocode, result_type, include_entities</dt> 
 
<dt>Required: q</dt> 

</dl> <p>Returns a HASH reference with some meta-data about the query including the &quot;next_page&quot;, &quot;refresh_url&quot;, and &quot;max_id&quot;. The statuses are returned in &quot;results&quot;. To iterate over the results, use something similar to:</p>

<pre>    my $r = $nt-&gt;search($searh_term);
    for my $status ( @{$r-&gt;{statuses}} ) {
        print &quot;$status-&gt;{text}\n&quot;;
    }
</pre>
<p>Returns: HashRef</p> <dl> 
<dt><b>sent_direct_messages</b></dt> 
 
<dt>alias: direct_messages_sent</dt> 

</dl> <dl> 
<dt>Parameters: since_id, max_id, page, count, include_entities</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns a list of the 20 most recent direct messages sent by the authenticating user including detailed information about the sending and recipient users.</p>
<p>Important: this method requires an access token with RWD (read, write, and direct message) permissions.</p>
<p>Returns: ArrayRef[DirectMessage]</p> <dl> 
<dt><b>show_direct_message</b></dt> 
 
<dt><b>show_direct_message(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Returns a single direct message, specified by an id parameter. Like the &quot;direct_messages&quot; request, this method will include the user objects of the sender and recipient. Requires authentication.</p>
<p>Important: this method requires an access token with RWD (read, write, and direct message) permissions.</p>
<p>Returns: HashRef</p> <dl> 
<dt><b>show_friendship</b></dt> 
 
<dt>alias: show_relationship</dt> 

</dl> <dl> 
<dt>Parameters: source_id, source_screen_name, target_id, target_screen_name</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns detailed information about the relationship between two users.</p>
<p>Returns: Relationship</p> <dl> 
<dt><b>show_list_member</b></dt> 
 
<dt>alias: is_list_member</dt> 

</dl> <dl> 
<dt>Parameters: owner_screen_name, owner_id, list_id, slug, user_id, screen_name, include_entities, skip_status</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Check if the specified user is a member of the specified list. Returns the user or undef.</p>
<p>Returns: Maybe[User]</p> <dl> 
<dt><b>show_list_subscriber</b></dt> 
 
<dt>alias: is_list_subscriber</dt> 
 
<dt>alias: is_subscriber_lists</dt> 

</dl> <dl> 
<dt>Parameters: owner_screen_name, owner_id, list_id, slug, user_id, screen_name, include_entities, skip_status</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the user if they are a subscriber.</p>
<p>Returns: User</p> <dl> 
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
<dt>Parameters: id, trim_user, include_entities, include_my_retweet</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Returns a single status, specified by the id parameter. The status's author will be returned inline.</p>
<p>Returns: Status</p> <dl> 
<dt><b>show_user</b></dt> 

</dl> <dl> 
<dt>Parameters: user_id, screen_name, include_entities</dt> 
 
<dt>Required: <i>none</i></dt> 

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
<dt><b>list_subscriptions</b></dt> 

</dl> <dl> 
<dt>Parameters: user_id, screen_name, count, cursor</dt> 
 
<dt>Required: <i>none</i></dt> 
 
<dt>Aliases: subscriptions</dt> 

</dl> <p>Obtain a collection of the lists the specified user is subscribed to, 20 lists per page by default. Does not include the user's own lists.</p>
<p>Returns: ArrayRef[List]</p> <dl> 
<dt><b>list_ownerships</b></dt> 

</dl> <dl> 
<dt>Parameters: user_id screen_name count cursor</dt> 

</dl> <p>Obtain a collection of the lists owned by the specified Twitter user. Private lists will only be shown if the authenticated user is also the owner of the lists.</p>
<p>Returns: Hashref</p> <dl> 
<dt><b>suggestion_categories</b></dt> 

</dl> <dl> 
<dt>Parameters: <i>none</i></dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the list of suggested user categories. The category slug can be used in the &quot;user_suggestions&quot; API method get the users in that category . Does not require authentication.</p>
<p>Returns: ArrayRef</p> <dl> 
<dt><b>trends_available</b></dt> 

</dl> <dl> 
<dt>Parameters: <i>none</i></dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the locations with trending topic information. The response is an array of &quot;locations&quot; that encode the location's WOEID (a Yahoo! Where On Earth ID &lt;http://developer.yahoo.com/geo/geoplanet/&gt;) and some other human-readable information such as a the location's canonical name and country.</p>
<p>For backwards compatibility, this method accepts optional &quot;lat&quot; and &quot;long&quot; parameters. You should call &quot;trends_closest&quot; directly, instead.</p>
<p>Use the WOEID returned in the location object to query trends for a specific location.</p>
<p>Returns: ArrayRef[Location]</p> <dl> 
<dt><b>trends_closest</b></dt> 

</dl> <dl> 
<dt>Parameters: lat, long</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the locations with trending topic information. The response is an array of &quot;locations&quot; that encode the location's WOEID (a Yahoo! Where On Earth ID &lt;http://developer.yahoo.com/geo/geoplanet/&gt;) and some other human-readable information such as a the location's canonical name and country. The results are sorted by distance from that location, nearest to farthest.</p>
<p>Use the WOEID returned in the location object to query trends for a specific location.</p>
<p>Returns: ArrayRef[Location]</p> <dl> 
<dt><b>trends_place</b></dt> 
 
<dt><b>trends_place(id)</b></dt> 
 
<dt>alias: trends_location</dt> 

</dl> <dl> 
<dt>Parameters: id, exclude</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Returns the top 10 trending topics for a specific WOEID. The response is an array of &quot;trend&quot; objects that encode the name of the trending topic, the query parameter that can be used to search for the topic on Search, and the direct URL that can be issued against Search. This information is cached for five minutes, and therefore users are discouraged from querying these endpoints faster than once every five minutes. Global trends information is also available from this API by using a WOEID of 1.</p>
<p>Returns: ArrayRef[Trend]</p> <dl> 
<dt><b>unsubscribe_list</b></dt> 

</dl> <dl> 
<dt>Parameters: list_id, slug, owner_screen_name, owner_id</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Unsubscribes the authenticated user from the specified list.</p>
<p>Returns: List</p> <dl> 
<dt><b>update</b></dt> 
 
<dt><b>update(status)</b></dt> 

</dl> <dl> 
<dt>Parameters: status, lat, long, place_id, display_coordinates, in_reply_to_status_id, trim_user</dt> 
 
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
<dt><b>update_account_settings</b></dt> 

</dl> <dl> 
<dt>Parameters: trend_location_woid, sleep_time_enabled, start_sleep_time, end_sleep_time, time_zone, lang</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Updates the authenticating user's settings.</p>
<p>Returns: HashRef</p> <dl> 
<dt><b>update_delivery_device</b></dt> 
 
<dt><b>update_delivery_device(device)</b></dt> 

</dl> <dl> 
<dt>Parameters: device, include_entities</dt> 
 
<dt>Required: device</dt> 

</dl> <p>Sets which device Twitter delivers updates to for the authenticating user. Sending none as the device parameter will disable SMS updates.</p>
<p>Returns: BasicUser</p> <dl> 
<dt><b>update_friendship</b></dt> 

</dl> <dl> 
<dt>Parameters: user_id, screen_name, device, retweets</dt> 
 
<dt>Required: <i>none</i></dt> 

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
<dt>Parameters: name, url, location, description, include_entities, skip_status</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Sets values that users are able to set under the &quot;Account&quot; tab of their settings page. Only the parameters specified will be updated; to only update the &quot;name&quot; attribute, for example, only include that parameter in your request.</p>
<p>Returns: ExtendedUser</p> <dl> 
<dt><b>update_profile_background_image</b></dt> 

</dl> <dl> 
<dt>Parameters: image, tile, include_entities, skip_status, use</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Updates the authenticating user's profile background image. The &quot;image&quot; parameter must be an arrayref with the same interpretation as the &quot;image&quot; parameter in the &quot;update_profile_image&quot; method. See that method's documentation for details. The &quot;use&quot; parameter allows you to specify whether to use the uploaded profile background or not.</p>
<p>Returns: ExtendedUser</p> <dl> 
<dt><b>update_profile_banner</b></dt> 
 
<dt><b>update_profile_banner(banner)</b></dt> 

</dl> <dl> 
<dt>Parameters: banner, width, height, offset_left, offset_top</dt> 
 
<dt>Required: banner</dt> 

</dl> <p>Uploads a profile banner on behalf of the authenticating user. The &quot;image&quot; parameter is an arrayref with the following interpretation:</p>

<pre>  [ $file ]
  [ $file, $filename ]
  [ $file, $filename, Content_Type =&gt; $mime_type ]
  [ undef, $filename, Content_Type =&gt; $mime_type, Content =&gt; $raw_image_data ]
</pre>
<p>The first value of the array ($file) is the name of a file to open. The second value ($filename) is the name given to Twitter for the file. If $filename is not provided, the basename portion of $file is used. If $mime_type is not provided, it will be provided automatically using <b>LWP::MediaTypes::guess_media_type()</b>.</p>
<p>$raw_image_data can be provided, rather than opening a file, by passing &quot;undef&quot; as the first array value.</p>
<p>Returns: Nothing</p> <dl> 
<dt><b>update_profile_colors</b></dt> 

</dl> <dl> 
<dt>Parameters: profile_background_color, profile_text_color, profile_link_color, profile_sidebar_fill_color, profile_sidebar_border_color, include_entities, skip_status</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Sets one or more hex values that control the color scheme of the authenticating user's profile page on twitter.com. These values are also returned in the /users/show API method.</p>
<p>Returns: ExtendedUser</p> <dl> 
<dt><b>update_profile_image</b></dt> 
 
<dt><b>update_profile_image(image)</b></dt> 

</dl> <dl> 
<dt>Parameters: image, include_entities, skip_status</dt> 
 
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
<dt><b>upload_media</b></dt> 
 
<dt>alias: upload</dt> 

</dl> <dl> 
<dt>Parameters: media, media_data, additional_owners</dt> 
 
<dt>Required: media or media_data</dt> 

</dl> <p>The &quot;media&quot; parameter is an arrayref with the following interpretation:</p>

<pre>  [ $file ]
  [ $file, $filename ]
  [ $file, $filename, Content_Type =&gt; $mime_type ]
  [ undef, $filename, Content_Type =&gt; $mime_type, Content =&gt; $raw_image_data ]
</pre>
<p>The first value of the array ($file) is the name of a file to open. The second value ($filename) is the name given to Twitter for the file. If $filename is not provided, the basename portion of $file is used. If $mime_type is not provided, it will be provided automatically using <b>LWP::MediaTypes::guess_media_type()</b>.</p>
<p>$raw_image_data can be provided, rather than opening a file, by passing &quot;undef&quot; as the first array value.</p>
<p>Or, pass base64-encoded data with the &quot;media_data&quot; parameter.</p>
<p>Returns: Hashref with media_id.</p> <dl> 
<dt><b>user_suggestions</b></dt> 
 
<dt><b>user_suggestions(category)</b></dt> 
 
<dt>alias: follow_suggestions</dt> 

</dl> <dl> 
<dt>Parameters: category, lang</dt> 
 
<dt>Required: category</dt> 

</dl> <p>Access the users in a given category of the Twitter suggested user list and return their most recent status if they are not a protected user. Currently supported values for optional parameter &quot;lang&quot; are &quot;en&quot;, &quot;fr&quot;, &quot;de&quot;, &quot;es&quot;, &quot;it&quot;. Does not require authentication.</p>
<p>Returns: ArrayRef</p> <dl> 
<dt><b>user_suggestions_for</b></dt> 
 
<dt><b>user_suggestions_for(category)</b></dt> 
 
<dt>alias: follow_suggestions</dt> 

</dl> <dl> 
<dt>Parameters: category, lang</dt> 
 
<dt>Required: category</dt> 

</dl> <p>Access the users in a given category of the Twitter suggested user list.</p>
<p>Returns: ArrayRef</p> <dl> 
<dt><b>user_timeline</b></dt> 

</dl> <dl> 
<dt>Parameters: user_id, screen_name, since_id, max_id, count, trim_user, exclude_replies, include_rts, contributor_details</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns the 20 most recent statuses posted by the authenticating user, or the user specified by &quot;screen_name&quot; or &quot;user_id&quot;.</p>
<p>Returns: ArrayRef[Status]</p> <dl> 
<dt><b>users_search</b></dt> 
 
<dt><b>users_search(q)</b></dt> 
 
<dt>alias: find_people</dt> 
 
<dt>alias: search_users</dt> 

</dl> <dl> 
<dt>Parameters: q, per_page, page, count, include_entities</dt> 
 
<dt>Required: q</dt> 

</dl> <p>Run a search for users similar to Find People button on Twitter.com; the same results returned by people search on Twitter.com will be returned by using this API (about being listed in the People Search). It is only possible to retrieve the first 1000 matches from this API.</p>
<p>Returns: ArrayRef[Users]</p> <dl> 
<dt><b>verify_credentials</b></dt> 

</dl> <dl> 
<dt>Parameters: include_entities, skip_status</dt> 
 
<dt>Required: <i>none</i></dt> 

</dl> <p>Returns an HTTP 200 OK response code and a representation of the requesting user if authentication was successful; returns a 401 status code and an error message if not. Use this method to test if supplied user credentials are valid.</p>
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
<p>Returns: Status</p> <h2>Search API Methods</h2>
<p>These methods are provided when trait &quot;API::Search&quot; is included in the &quot;traits&quot; option to &quot;new&quot;.</p>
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
<p>Returns: HashRef</p> <h2>TwitterVision API Methods</h2>
<p>These methods are provided when trait &quot;API::TwitterVision&quot; is included in the &quot;traits&quot; option to &quot;new&quot;.</p>
<dl> 
<dt><b>current_status</b></dt> 
 
<dt><b>current_status(id)</b></dt> 

</dl> <dl> 
<dt>Parameters: id, callback</dt> 
 
<dt>Required: id</dt> 

</dl> <p>Get the current location and status of a user.</p>
<p>Returns: HashRef</p> <dl> 
<dt><b>update_twittervision</b></dt> 
 
<dt><b>update_twittervision(location)</b></dt> 

</dl> <dl> 
<dt>Parameters: location</dt> 
 
<dt>Required: location</dt> 

</dl> <p>Updates the location for the authenticated user.</p>
<p>Returns: HashRef</p> <h2>ERROR HANDLING</h2>
<p>When a Twitter API error or a network error is encountered, &quot;Net::Twitter::Lite::Error&quot; object is thrown. You can catch and process these exceptions by using &quot;eval&quot; blocks and testing $@:</p>

<pre>    eval {
        my $statuses = $nt-&gt;friends_timeline(); # this might die!
        for my $status ( @$statuses ) {
            #...
        }
    };
    if ( $@ ) {
        # friends_timeline encountered an error
        if ( blessed $@ &amp;&amp; $@-&gt;isa('Net::Twitter::Lite::Error') ) {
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
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>Net::Twitter::Lite::Error</dt> 
<dd>The &quot;Net::Twitter::Lite&quot; exception object.</dd> 
<dt>&lt;http://dev.twitter.com/rest/reference&gt;</dt> 
<dd>This is the official Twitter API documentation. It describes the methods and their parameters in more detail and may be more current than the documentation provided with this module.</dd> 
<dt>LWP::UserAgent::POE</dt> 
<dd>This LWP::UserAgent compatible class can be used in POE based application along with Net::Twitter::Lite to provide concurrent, non-blocking requests.</dd> 
<dt>Catalyst::Authentication::Credential::Twitter</dt> 
<dd>This module, by Jesse Stay, provides Twitter OAuth authentication support for the popular Catalyst web application framework.</dd> 
<dt>AnyEvent::Twitter::Stream</dt> 
<dd>An excellent module for Twitter Streaming API support.</dd>
</dl> <h2>SUPPORT</h2>
<p>Please report bugs at &lt;https://github.com/semifor/net-twitter-lite/issues&gt;.</p>
<p>Join the #net-twitter IRC channel on irc.perl.org.</p>
<p>Follow perl_api: &lt;http://twitter.com/perl_api&gt;.</p>
<p>Track development at &lt;http://github.com/semifor/net-twitter-lite&gt;.</p> <h2>AUTHOR</h2>
<p>Marc Mims &lt;marc@questright.com&gt; (@semifor on Twitter)</p> <h2>CONTRIBUTORS</h2>
<p>Marek Foss (@f055)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2013 Marc Mims</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

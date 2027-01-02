---
title: "Mastodon::Client(3)"
name: "mastodon-client"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mastodon-client/"
description: "Mastodon::Client – Talk to a Mastodon server"
---

<p>Mastodon::Client – Talk to a Mastodon server</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mastodon::Client;
  my $client = Mastodon::Client-&gt;new(
    instance        =&gt; 'mastodon.social',
    name            =&gt; 'PerlBot',
    client_id       =&gt; $client_id,
    client_secret   =&gt; $client_secret,
    access_token    =&gt; $access_token,
    coerce_entities =&gt; 1,
  );
  $client-&gt;post_status('Posted to a Mastodon server!');
  $client-&gt;post_status('And now in secret...',
    { visibility =&gt; 'unlisted' }
  )
  # Streaming interface might change!
  my $listener = $client-&gt;stream( 'public' );
  $listener-&gt;on( update =&gt; sub {
    my ($listener, $status) = @_;
    printf "%s said: %s\n",
      $status-&gt;account-&gt;display_name,
      $status-&gt;content;
  });
  $listener-&gt;start;</code></pre><h2>DESCRIPTION</h2>
<p>Mastodon::Client lets you talk to a Mastodon server to obtain authentication credentials, read posts from timelines in both static or streaming mode, and perform all the other operations exposed by the Mastodon API.</p>
<p>Most of these are available through the convenience methods listed below, which validate input parameters and are likely to provide more meaningful feedback in case of errors.</p>
<p>Alternatively, this distribution can be used via the low-level request methods (<b>post</b>, <b>get</b>, etc), which allow direct access to the API endpoints. All other methods call one of these at some point.</p> <h2>VERSION NOTICE</h2>
<p>This distribution currently <b>only supports version 1 of the Mastodon API</b>.</p>
<p>Help implementing support for any missing features in version 1, and for the new features in version 2, would be greatfully appreciated.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>instance</b></dt> 
<dd>A Mastodon::Entity::Instance object representing the instance to which this client will speak. Defaults to &quot;mastodon.social&quot;.</dd> 
<dt><b>api_version</b></dt> 
<dd>An integer specifying the version of the API endpoints to use. Defaults to 1.</dd> 
<dt><b>redirect_uri</b></dt> 
<dd>The URI to which authorization codes should be forwarded as part of the OAuth2 flow. Defaults to &quot;urn:ietf:wg:oauth:2.0:oob&quot; (meaning no redirection).</dd> 
<dt><b>user_agent</b></dt> 
<dd>The user agent to use for the requests. Defaults to an instance of HTTP::Thin. It is expected to have a &quot;request&quot; method that accepts HTTP::Request objects.</dd> 
<dt><b>coerce_entities</b></dt> 
<dd>A boolean value. Set to true if you want Mastodon::Client to internally coerce all response entities to objects. This adds a level of validation, and can make the objects easier to use. <p>Although this does require some additional processing, the coercion is done by Type::Tiny, so the impact is negligible.</p> <p>For now, it defaults to <b>false</b> (but this will likely change, so I recommend you use it).</p> </dd> 
<dt><b>access_token</b></dt> 
<dd>The access token of your client. This is provided by the Mastodon API and is used for the OAuth2 authentication required for most API calls. <p>You can get this by calling <b>authorize</b> with either an access code or your account's username and password.</p> </dd> 
<dt><b>authorized</b></dt> 
<dd>Boolean. False is the client has no defined access_token. When an access token is set, this is set to true or to a DateTime object representing the time of authorization if possible (as received from the server).</dd> 
<dt><b>client_id</b></dt> 
 
<dt><b>client_secret</b></dt> 
<dd>The client ID and secret are provided by the Mastodon API when you register your client using the <b>register</b> method. They are used to identify where your calls are coming from, and are required before you can use the <b>authorize</b> method to get the access token.</dd> 
<dt><b>name</b></dt> 
<dd>Your client's name. This is required when registering, but is otherwise seldom used. If you are using the <b>authorization_url</b> to get an access code from your users, then they will see this name when they go to that page.</dd> 
<dt><b>account</b></dt> 
<dd>Holds the authenticated account. It is set internally by the <b>get_account</b> method.</dd> 
<dt><b>scopes</b></dt> 
<dd>This array reference holds the scopes set by you for the client. These are required when registering your client with the Mastodon instance. Defaults to &quot;read&quot;. <p>Mastodon::Client will internally make sure that the scopes you were provided when calling <b>authorize</b> match those that you requested. If this is not the case, it will helpfully die.</p> </dd> 
<dt><b>website</b></dt> 
<dd>The URL of a human-readable website for the client. If made available, it appears as a link in the &quot;authorized applications&quot; tab of the user preferences in the default Mastodon web GUI. Defaults to the empty string.</dd>
</dl> <h2>METHODS</h2> <h3>Authorizing an application</h3>
<p>Although not all of the API methods require authentication to be used, most of them do. The authentication process involves a) registering an application with a Mastodon server to obtain a client secret and ID; b) authorizing the application by either providing a user's credentials, or by using an authentication URL.</p>
<p>The methods facilitating this process are detailed below:</p>
<dl> 
<dt><b></b><b>register()</b><b></b></dt> 
 
<dt><b>register(%data)</b></dt> 
<dd>Obtain a client secret and ID from a given mastodon instance. Takes a single hash as an argument, with the following possible keys:</dd>
</dl> <dl> 
<dt><b>redirect_uris</b></dt> 
<dd>The URL to which authorization codes should be forwarded after authorized by the user. Defaults to the value of the <b>redirect_uri</b> attribute.</dd> 
<dt><b>scopes</b></dt> 
<dd>The scopes requested by this client. Defaults to the value of the <b>scopes</b> attribute.</dd> 
<dt><b>website</b></dt> 
<dd>The client's website. Defaults to the value of the &quot;website&quot; attribute.</dd>
</dl> <p>When successful, sets the &quot;client_secret&quot;, &quot;scopes&quot;, and &quot;client_id&quot; attributes of the Mastodon::Client object and returns the modified object.</p>
<p>This should be called <b>once</b> per client and its contents cached locally.</p> <dl> 
<dt><b></b><b>authorization_url()</b><b></b></dt> 
<dd>Generate an authorization URL for the given application. Accessing this URL via a browser by a logged in user will allow that user to grant this application access to the requested scopes. The scopes used are the ones in the <b>scopes</b> attribute at the time this method is called.</dd> 
<dt><b></b><b>authorize()</b><b></b></dt> 
 
<dt><b>authorize( </b><b>%data</b><b> )</b></dt> 
<dd>Grant the application access to the requested scopes for a given user. This method takes a hash with either an access code or a user's login credentials to grant authorization. Valid keys are:</dd>
</dl> <dl> 
<dt><b>access_code</b></dt> 
<dd>The access code obtained by visiting the URL generated by <b>authorization_url</b>.</dd> 
<dt><b>username</b></dt> 
 
<dt><b>password</b></dt> 
<dd>The user's login credentials.</dd>
</dl> <p>When successful, the method automatically sets the client's <b>authorized</b> attribute to a true value and caches the <b>access_token</b> for all future calls.</p> <h3>Error handling</h3>
<p>Methods that make requests to the server will &quot;die&quot; whenever an error is encountered, or the data that was received from the server is not what is expected. The error string will, when possible, come from the response's status line, but this will likely not be enough to fully diagnose what went wrong.</p>
<dl> 
<dt><b>latest_response</b></dt> 
<dd>To make this easier, the client will cache the server's response after each request has been made, and expose it through the &quot;latest_response&quot; accessor. <p>Note that, as its name implies, <i>this will only store the most recent</i> <i>response</i>.</p> <p>If called before any request has been made, it will return an undefined value.</p> </dd>
</dl>
<p>The remaining methods listed here follow the order of those in the official API documentation.</p> <h3>Accounts</h3>
<dl> 
<dt><b></b><b>get_account()</b><b></b></dt> 
 
<dt><b>get_account($id)</b></dt> 
 
<dt><b>get_account($params)</b></dt> 
 
<dt><b>get_account($id, </b><b>$params</b><b>)</b></dt> 
<dd>Fetches an account by ID. If no ID is provided, this defaults to the current authenticated account. Global GET parameters are available for this method. <p>Depending on the value of &quot;coerce_entities&quot;, it returns a Mastodon::Entity::Account object, or a plain hash reference.</p> </dd> 
<dt><b>update_account($params)</b></dt> 
<dd>Make changes to the authenticated account. Takes a hash reference with the following possible keys:</dd>
</dl> <dl> 
<dt><b>display_name</b></dt> 
 
<dt><b>note</b></dt> 
<dd>Strings</dd> 
<dt><b>avatar</b></dt> 
 
<dt><b>header</b></dt> 
<dd>A base64 encoded image, or the name of a file to be encoded.</dd>
</dl> <p>Depending on the value of &quot;coerce_entities&quot;, returns the modified Mastodon::Entity::Account object, or a plain hash reference.</p> <dl> 
<dt><b></b><b>followers()</b><b></b></dt> 
 
<dt><b>followers($id)</b></dt> 
 
<dt><b>followers($params)</b></dt> 
 
<dt><b>followers($id, </b><b>$params</b><b>)</b></dt> 
<dd>Get the list of followers of an account by ID. If no ID is provided, the one for the current authenticated account is used. Global GET parameters are available for this method. <p>Depending on the value of &quot;coerce_entities&quot;, returns an array reference of Mastodon::Entity::Account objects, or a plain array reference.</p> </dd> 
<dt><b></b><b>following()</b><b></b></dt> 
 
<dt><b>following($id)</b></dt> 
 
<dt><b>following($params)</b></dt> 
 
<dt><b>following($id, </b><b>$params</b><b>)</b></dt> 
<dd>Get the list of accounts followed by the account specified by ID. If no ID is provided, the one for the current authenticated account is used. Global GET parameters are available for this method. <p>Depending on the value of &quot;coerce_entities&quot;, returns an array reference of Mastodon::Entity::Account objects, or a plain array reference.</p> </dd> 
<dt><b></b><b>statuses()</b><b></b></dt> 
 
<dt><b>statuses($id)</b></dt> 
 
<dt><b>statuses($params)</b></dt> 
 
<dt><b>statuses($id, </b><b>$params</b><b>)</b></dt> 
<dd>Get a list of statuses from the account specified by ID. If no ID is provided, the one for the current authenticated account is used. <p>In addition to the global GET parameters, this method accepts the following parameters:</p> </dd>
</dl> <dl> 
<dt><b>only_media</b></dt> 
 
<dt><b>exclude_replies</b></dt> 
<dd>Both boolean.</dd>
</dl> <p>Depending on the value of &quot;coerce_entities&quot;, returns an array reference of Mastodon::Entity::Status objects, or a plain array reference.</p> <dl> 
<dt><b>follow($id)</b></dt> 
 
<dt><b>unfollow($id)</b></dt> 
<dd>Follow or unfollow an account specified by ID. The ID argument is mandatory. <p>Depending on the value of &quot;coerce_entities&quot;, returns the new Mastodon::Entity::Relationship object, or a plain hash reference.</p> </dd> 
<dt><b>block($id)</b></dt> 
 
<dt><b>unblock($id)</b></dt> 
<dd>Block or unblock an account specified by ID. The ID argument is mandatory. <p>Depending on the value of &quot;coerce_entities&quot;, returns the new Mastodon::Entity::Relationship object, or a plain hash reference.</p> </dd> 
<dt><b>mute($id)</b></dt> 
 
<dt><b>unmute($id)</b></dt> 
<dd>Mute or unmute an account specified by ID. The ID argument is mandatory. <p>Depending on the value of &quot;coerce_entities&quot;, returns the new Mastodon::Entity::Relationship object, or a plain hash reference.</p> </dd> 
<dt><b>relationships(@ids)</b></dt> 
 
<dt><b>relationships(@ids, </b><b>$params</b><b>)</b></dt> 
<dd>Get the list of relationships of the current authenticated user with the accounts specified by ID. At least one ID is required, but more can be passed at once. Global GET parameters are available for this method, and can be passed as an additional hash reference as a final argument. <p>Depending on the value of &quot;coerce_entities&quot;, returns an array reference of Mastodon::Entity::Relationship objects, or a plain array reference.</p> </dd> 
<dt><b>search_accounts($query)</b></dt> 
 
<dt><b>search_accounts($query, </b><b>$params</b><b>)</b></dt> 
<dd>Search for accounts. Takes a mandatory string argument to use as the search query. If the search query is of the form &quot;username@domain&quot;, the accounts will be searched remotely. <p>In addition to the global GET parameters, this method accepts the following parameters:</p> </dd>
</dl> <dl> 
<dt><b>limit</b></dt> 
<dd>The maximum number of matches. Defaults to 40.</dd>
</dl> <p>Depending on the value of &quot;coerce_entities&quot;, returns an array reference of Mastodon::Entity::Account objects, or a plain array reference.</p>
<p>This method does not require authentication.</p> <h3>Blocks</h3>
<dl> 
<dt><b></b><b>blocks()</b><b></b></dt> 
 
<dt><b>blocks($params)</b></dt> 
<dd>Get the list of accounts blocked by the authenticated user. Global GET parameters are available for this method. <p>Depending on the value of &quot;coerce_entities&quot;, returns an array reference of Mastodon::Entity::Account objects, or a plain array reference.</p> </dd>
</dl> <h3>Favourites</h3>
<dl> 
<dt><b></b><b>favourites()</b><b></b></dt> 
 
<dt><b>favourites($params)</b></dt> 
<dd>Get the list of statuses favourited by the authenticated user. Global GET parameters are available for this method. <p>Depending on the value of &quot;coerce_entities&quot;, returns an array reference of Mastodon::Entity::Status objects, or a plain array reference.</p> </dd>
</dl> <h3>Follow requests</h3>
<dl> 
<dt><b></b><b>follow_requests()</b><b></b></dt> 
 
<dt><b>follow_requests($params)</b></dt> 
<dd>Get the list of accounts requesting to follow the the authenticated user. Global GET parameters are available for this method. <p>Depending on the value of &quot;coerce_entities&quot;, returns an array reference of Mastodon::Entity::Account objects, or a plain array reference.</p> </dd> 
<dt><b>authorize_follow($id)</b></dt> 
 
<dt><b>reject_follow($id)</b></dt> 
<dd>Accept or reject the follow request by the account of the specified ID. The ID argument is mandatory. <p>Returns an empty object.</p> </dd>
</dl> <h3>Follows</h3>
<dl> 
<dt><b>remote_follow($acct)</b></dt> 
<dd>Follow a remote user by account string (ie. &quot;username@domain&quot;). The argument is mandatory. <p>Depending on the value of &quot;coerce_entities&quot;, returns an Mastodon::Entity::Account object, or a plain hash reference with the local representation of the specified account.</p> </dd>
</dl> <h3>Instances</h3>
<dl> 
<dt><b></b><b>fetch_instance()</b><b></b></dt> 
<dd>Fetches the latest information for the current instance the client is talking to. When successful, this method updates the value of the &quot;instance&quot; attribute. <p>Depending on the value of &quot;coerce_entities&quot;, returns an Mastodon::Entity::Instance object, or a plain hash reference.</p> <p>This method does not require authentication.</p> </dd>
</dl> <h3>Media</h3>
<dl> 
<dt><b>upload_media($file)</b></dt> 
 
<dt><b>upload_media($file, </b><b>$params</b><b>)</b></dt> 
<dd>Upload a file as an attachment. Takes a mandatory argument with the name of a local file to encode and upload, and an optional hash reference with the following additional parameters:</dd>
</dl> <dl> 
<dt><b>description</b></dt> 
<dd>A plain-text description of the media, for accessibility, as a string.</dd> 
<dt><b>focus</b></dt> 
<dd>An array reference of two floating point values, to be used as the x and y focus values. These inform clients which point in the image is the most important one to show in a cropped view. <p>The value of a coordinate is a real number between -1 and +1, where 0 is the center. x:-1 indicates the left edge of the image, x:1 the right edge. For the y axis, y:1 is the top edge and y:-1 is the bottom.</p> </dd>
</dl> <p>Depending on the value of &quot;coerce_entities&quot;, returns an Mastodon::Entity::Attachment object, or a plain hash reference.</p>
<p>The returned object's ID can be passed to the <b>post_status</b> to post it to a timeline.</p> <h3>Mutes</h3>
<dl> 
<dt><b></b><b>mutes()</b><b></b></dt> 
 
<dt><b>mutes($params)</b></dt> 
<dd>Get the list of accounts muted by the authenticated user. Global GET parameters are available for this method. <p>Depending on the value of &quot;coerce_entities&quot;, returns an array reference of Mastodon::Entity::Account objects, or a plain array reference.</p> </dd>
</dl> <h3>Notifications</h3>
<dl> 
<dt><b></b><b>notifications()</b><b></b></dt> 
 
<dt><b>notifications($params)</b></dt> 
<dd>Get the list of notifications for the authenticated user. Global GET parameters are available for this method. <p>Depending on the value of &quot;coerce_entities&quot;, returns an array reference of Mastodon::Entity::Notification objects, or a plain array reference.</p> </dd> 
<dt><b>get_notification($id)</b></dt> 
<dd>Get a notification by ID. The argument is mandatory. <p>Depending on the value of &quot;coerce_entities&quot;, returns an Mastodon::Entity::Notification object, or a plain hash reference.</p> </dd> 
<dt><b></b><b>clear_notifications()</b><b></b></dt> 
<dd>Clears all notifications for the authenticated user. <p>This method takes no arguments and returns an empty object.</p> </dd>
</dl> <h3>Reports</h3>
<dl> 
<dt><b></b><b>reports()</b><b></b></dt> 
 
<dt><b>reports($params)</b></dt> 
<dd>Get a list of reports made by the authenticated user. Global GET parameters are available for this method. <p>Depending on the value of &quot;coerce_entities&quot;, returns an array reference of Mastodon::Entity::Report objects, or a plain array reference.</p> </dd> 
<dt><b>report($params)</b></dt> 
<dd>Report a user or status. Takes a mandatory hash with the following keys:</dd>
</dl> <dl> 
<dt><b>account_id</b></dt> 
<dd>The ID of a single account to report.</dd> 
<dt><b>status_ids</b></dt> 
<dd>The ID of a single status to report, or an array reference of statuses to report.</dd> 
<dt><b>comment</b></dt> 
<dd>An optional string.</dd>
</dl> <p>While the comment is always optional, either the <b>account_id</b> or the list of <b>status_ids</b> must be present.</p>
<p>Depending on the value of &quot;coerce_entities&quot;, returns the new Mastodon::Entity::Report object, or a plain hash reference.</p> <h3>Search</h3>
<dl> 
<dt><b>search($query)</b></dt> 
 
<dt><b>search($query, </b><b>$params</b><b>)</b></dt> 
<dd>Search for content. Takes a mandatory string argument to use as the search query. If the search query is a URL, Mastodon will attempt to fetch the provided account or status. Otherwise, it will do a local account and hashtag search. <p>In addition to the global GET parameters, this method accepts the following parameters:</p> </dd>
</dl> <dl> 
<dt><b>resolve</b></dt> 
<dd>Whether to resolve non-local accounts.</dd>
</dl>  <h3>Statuses</h3>
<dl> 
<dt><b>get_status($id)</b></dt> 
 
<dt><b>get_status($id, </b><b>$params</b><b>)</b></dt> 
<dd>Fetches a status by ID. The ID argument is mandatory. Global GET parameters are available for this method as an additional hash reference. <p>Depending on the value of &quot;coerce_entities&quot;, it returns a Mastodon::Entity::Status object, or a plain hash reference.</p> <p>This method does not require authentication.</p> </dd> 
<dt><b>get_status_context($id)</b></dt> 
 
<dt><b>get_status_context($id, </b><b>$params</b><b>)</b></dt> 
<dd>Fetches the context of a status by ID. The ID argument is mandatory. Global GET parameters are available for this method as an additional hash reference. <p>Depending on the value of &quot;coerce_entities&quot;, it returns a Mastodon::Entity::Context object, or a plain hash reference.</p> <p>This method does not require authentication.</p> </dd> 
<dt><b>get_status_card($id)</b></dt> 
 
<dt><b>get_status_card($id, </b><b>$params</b><b>)</b></dt> 
<dd>Fetches a card associated to a status by ID. The ID argument is mandatory. Global GET parameters are available for this method as an additional hash reference. <p>Depending on the value of &quot;coerce_entities&quot;, it returns a Mastodon::Entity::Card object, or a plain hash reference.</p> <p>This method does not require authentication.</p> </dd> 
<dt><b>get_status_reblogs($id)</b></dt> 
 
<dt><b>get_status_reblogs($id, </b><b>$params</b><b>)</b></dt> 
 
<dt><b>get_status_favourites($id)</b></dt> 
 
<dt><b>get_status_favourites($id, </b><b>$params</b><b>)</b></dt> 
<dd>Fetches a list of accounts who have reblogged or favourited a status by ID. The ID argument is mandatory. Global GET parameters are available for this method as an additional hash reference. <p>Depending on the value of &quot;coerce_entities&quot;, it returns an array reference of Mastodon::Entity::Account objects, or a plain array reference.</p> <p>This method does not require authentication.</p> </dd> 
<dt><b>post_status($text)</b></dt> 
 
<dt><b>post_status($text, </b><b>$params</b><b>)</b></dt> 
<dd>Posts a new status. Takes a mandatory string as the content of the status (which can be the empty string), and an optional hash reference with the following additional parameters:</dd>
</dl> <dl> 
<dt><b>status</b></dt> 
<dd>The content of the status, as a string. Since this is already provided as the first argument of the method, this is not necessary. But if provided, this value will overwrite that of the first argument.</dd> 
<dt><b>in_reply_to_id</b></dt> 
<dd>The optional ID of a status to reply to.</dd> 
<dt><b>media_ids</b></dt> 
<dd>An array reference of up to four media IDs. These can be obtained as the result of a call to <b></b><b>upload_media()</b><b></b>.</dd> 
<dt><b>sensitive</b></dt> 
<dd>Boolean, to mark status content as NSFW.</dd> 
<dt><b>spoiler_text</b></dt> 
<dd>A string, to be shown as a warning before the actual content.</dd> 
<dt><b>visibility</b></dt> 
<dd>A string; one of &quot;direct&quot;, &quot;private&quot;, &quot;unlisted&quot;, or &quot;public&quot;.</dd>
</dl> <p>Depending on the value of &quot;coerce_entities&quot;, it returns the new Mastodon::Entity::Status object, or a plain hash reference.</p> <dl> 
<dt><b>delete_status($id)</b></dt> 
<dd>Delete a status by ID. The ID is mandatory. Returns an empty object.</dd> 
<dt><b>reblog($id)</b></dt> 
 
<dt><b>unreblog($id)</b></dt> 
 
<dt><b>favourite($id)</b></dt> 
 
<dt><b>unfavourite($id)</b></dt> 
<dd>Reblog or favourite a status by ID, or revert this action. The ID argument is mandatory. <p>Depending on the value of &quot;coerce_entities&quot;, it returns the specified Mastodon::Entity::Status object, or a plain hash reference.</p> </dd>
</dl> <h3>Timelines</h3>
<dl> 
<dt><b>timeline($query)</b></dt> 
 
<dt><b>timeline($query, </b><b>$params</b><b>)</b></dt> 
<dd>Retrieves a timeline. The first argument defines either the name of a timeline (which can be one of &quot;home&quot; or &quot;public&quot;), or a hashtag (if it begins with the &quot;#&quot; character). This argument is mandatory. <p>In addition to the global GET parameters, this method accepts the following parameters:</p> <p>Accessing the public and tag timelines does not require authentication.</p> </dd>
</dl> <dl> 
<dt><b>local</b></dt> 
<dd>Boolean. If true, limits results only to those originating from the current instance. Only applies to public and tag timelines.</dd>
</dl> <p>Depending on the value of &quot;coerce_entities&quot;, it returns an array of Mastodon::Entity::Status objects, or a plain array reference. The more recent statuses come first.</p> <h2>STREAMING RESULTS</h2>
<p>Alternatively, it is possible to use the streaming API to get a constant stream of updates. To do this, there is the <b></b><b>stream()</b><b></b> method.</p>
<dl> 
<dt><b>stream($query)</b></dt> 
<dd>Creates a Mastodon::Listener object which will fetch a stream for the specified query. Possible values for the query are either &quot;user&quot;, for events that are relevant to the authorized user; &quot;public&quot;, for all public statuses; or a tag (if it begins with the &quot;#&quot; character), for all public statuses for the particular tag. <p>For more details on how to use this object, see the documentation for Mastodon::Listener.</p> <p>Accessing streaming public timeline does not require authentication.</p> </dd>
</dl> <h2>REQUEST METHODS</h2>
<p>Mastodon::Client uses four lower-level request methods to contact the API with GET, POST, PATCH, and DELETE requests. These are left available in case one of the higher-level convenience methods are unsuitable or undesirable, but you use them at your own risk.</p>
<p>They all take a URL as their first parameter, which can be a string with the API endpoint to contact, or a URI object, which will be used as-is.</p>
<p>If passed as a string, the methods expect one that contains only the variable parts of the endpoint (ie. not including the &quot;HOST/api/v1&quot; part). The remaining parts will be filled-in appropriately internally.</p>
<dl> 
<dt><b>delete($url)</b></dt> 
 
<dt><b>get($url)</b></dt> 
 
<dt><b>get($url, </b><b>$params</b><b>)</b></dt> 
<dd>Query parameters can be passed as part of the URI object, but it is not recommended you do so, since Mastodon has expectations for array parameters that do not meet those of eg. URI::QueryParam. It will be easier and safer if any additional parameters are passed as a hash reference, which will be added to the URL before the request is sent.</dd> 
<dt><b>post($url)</b></dt> 
 
<dt><b>post($url, </b><b>$data</b><b>)</b></dt> 
 
<dt><b>patch($url)</b></dt> 
 
<dt><b>patch($url, </b><b>$data</b><b>)</b></dt> 
<dd>the &quot;post&quot; and &quot;patch&quot; methods work similarly to &quot;get&quot; and &quot;delete&quot;, but the optional hash reference is sent in as form data, instead of processed as query parameters. The Mastodon API does not use query parameters on POST or PATCH endpoints.</dd>
</dl> <h2>CONTRIBUTIONS AND BUG REPORTS</h2>
<p>Contributions of any kind are most welcome!</p>
<p>The main repository for this distribution is on GitLab &lt;https://gitlab.com/jjatria/Mastodon-Client&gt;, which is where patches and bug reports are mainly tracked. The repository is also mirrored on Github &lt;https://github.com/jjatria/Mastodon-Client&gt;, in case that platform makes it easier to post contributions.</p>
<p>If none of the above is acceptable, bug reports can also be sent through the CPAN RT system, or by mail directly to the developers at the address below, although these will not be as closely tracked.</p> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>José Joaquín Atria &lt;jjatria@cpan.org&gt;</dd>
</dl> <h2>CONTRIBUTORS</h2>
<dl> 
<dt>•</dt> 
<dd>Lance Wicks &lt;lancew@cpan.org&gt;</dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by José Joaquín Atria.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

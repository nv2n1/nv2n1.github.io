---
title: "WebService::ILS(3)"
name: "webservice-ils"
section: "3"
letter: "w"
url: "/docs/linux/man/3-webservice-ils/"
description: "WebService::ILS – Standardised library discovery/circulation services"
---

<p>WebService::ILS – Standardised library discovery/circulation services</p> <h2>SYNOPSIS</h2>
<pre><code>    use WebService::ILS::&lt;Provider Subclass&gt;;
    my $ils = WebService::ILS::&lt;Provider Subclass&gt;-&gt;new({
        client_id =&gt; $client_id,
        client_secret =&gt; $client_secret
    });
    my %search_params = (
        query =&gt; "Some keyword",
        sort =&gt; "rating",
    );
    my $result = $ils-&gt;search(\%search_params);
    foreach (@{ $result-&gt;{items} }) {
        ...
    }
    foreach (2..$result-&gt;{pages}) {
        $search_params{page} = $_;
        my $next_results = $ils-&gt;search(\%search_params);
        ...
    }
    or
    my $native_result = $ils-&gt;native_search(\%native_search_params);</code></pre><h2>DESCRIPTION</h2>
<p>WebService::ILS is an attempt to create a standardised interface for online library services providers.</p>
<p>In addition, native API interface is provided.</p>
<p>Here we will describe constructor parameters and methods common to all service providers. Diversions and native interfaces are documented in corresponding modules.</p> <h3>Supported service providers</h3>
<dl> 
<dt><b>WebService::ILS::OverDrive::Library</b></dt> 
<dd>OverDrive Library API &lt;https://developer.overdrive.com/discovery-apis&gt;</dd> 
<dt><b>WebService::ILS::OverDrive::Patron</b></dt> 
<dd>OverDrive Circulation API &lt;https://developer.overdrive.com/circulation-apis&gt;</dd>
</dl> <h2>INTERFACE</h2> <h3>Error handling</h3>
<p>Method calls will die on error. $@ will contain a multi-line string. See &quot;error_message()&quot; below.</p> <h3>Item record</h3>
<p>Item record is returned by many methods, so we specify it here.</p>
<dl> 
<dt>&quot;id&quot;</dt> 
 
<dt>&quot;isbn&quot;</dt> 
 
<dt>&quot;title&quot;</dt> 
 
<dt>&quot;subtitle&quot;</dt> 
 
<dt>&quot;description&quot;</dt> 
 
<dt>&quot;author&quot;</dt> 
 
<dt>&quot;publisher&quot;</dt> 
 
<dt>&quot;publication_date&quot;</dt> 
 
<dt>&quot;language&quot;</dt> 
 
<dt>&quot;rating&quot; =&gt; user ratings metrics</dt> 
 
<dt>&quot;popularity&quot; =&gt; checkout metrics</dt> 
 
<dt>&quot;subjects&quot; =&gt; subject categories (tags)</dt> 
 
<dt>&quot;facets&quot; =&gt; a hashref of facet =&gt; [values]</dt> 
 
<dt>&quot;media&quot; =&gt; book, e-book, video, audio etc</dt> 
 
<dt>&quot;formats&quot; =&gt; an arrayref of available formats</dt> 
 
<dt>&quot;images&quot; =&gt; a hashref of size =&gt; url</dt> 
 
<dt>&quot;encryption_key&quot; =&gt; for decryption purposes</dt> 
 
<dt>&quot;drm&quot; =&gt; subject to drm</dt> 

</dl>
<p>Not all fields are available for all service providers. Field values are not standardised.</p> <h2>CONSTRUCTOR</h2> <h3>new (%params_hash or $params_hashref)</h3>
<p><i>Client (vendor) related constructor params, given by service provider:</i></p>
<dl> 
<dt>&quot;client_id&quot; =&gt; client (vendor) identifier</dt> 
 
<dt>&quot;client_secret&quot; =&gt; secret key (password)</dt> 
 
<dt>&quot;library_id&quot; =&gt; sometimes service providers provide access to different &quot;libraries&quot;</dt> 

</dl>
<p><i>General constructor params:</i></p>
<dl> 
<dt>&quot;user_agent&quot; =&gt; LWP::UserAgent or a derivative; usually not needed, one is created for you.</dt> 
 
<dt>&quot;user_agent_params&quot; =&gt; LWP::UserAgent constructor params so you don't need to create user agent yourself</dt> 
 
<dt>&quot;access_token&quot; =&gt; as returned from the provider authentication system</dt> 
 
<dt>&quot;access_token_type&quot; =&gt; as returned from the provider authentication system</dt> 

</dl>
<p>These are also read-only attributes</p>
<p>Not all of client/library params are required for all service providers.</p> <h2>ATTRIBUTES</h2> <h3>user_agent</h3>
<p>As provided to constructor, or auto created. Useful if one wants to change user agent attributes on the fly, eg</p>

<pre>    $ils-&gt;user_agent-&gt;timeout(120);
</pre> <h2>DISCOVERY METHODS</h2> <h3>search ($params_hashref)</h3>
<p><i>Input params:</i></p>
<dl> 
<dt>&quot;query&quot; =&gt; query (search) string</dt> 
 
<dt>&quot;page_size&quot; =&gt; number of items per results page</dt> 
 
<dt>&quot;page&quot; =&gt; wanted page number</dt> 
 
<dt>&quot;sort&quot; =&gt; resultset sort option (see below)</dt> 

</dl>
<p>Sort options are either an array or a comma separated string of options:</p>
<dl> 
<dt>&quot;publication_date&quot; =&gt; date title was published</dt> 
 
<dt>&quot;available_date&quot; =&gt; date title became available for users</dt> 
 
<dt>&quot;rating&quot; =&gt; number of items per results page</dt> 

</dl>
<p>Sort order can be added after option with &quot;:&quot;, eg &quot;publication_date:desc,rating:desc&quot;</p>
<p><i>Returns search results record:</i></p>
<dl> 
<dt>&quot;items&quot; =&gt; an array of item records</dt> 
 
<dt>&quot;page_size&quot; =&gt; number of items per results page</dt> 
 
<dt>&quot;page&quot; =&gt; results page number</dt> 
 
<dt>&quot;pages&quot; =&gt; total number of pages</dt> 
 
<dt>&quot;total&quot; =&gt; total number of items found by the search</dt> 

</dl> <h3>item_metadata ($item_id)</h3>
<p><i>Returns item record</i></p> <h3>item_availability ($item_id)</h3>
<p><i>Returns item availability record:</i></p>
<dl> 
<dt>&quot;id&quot;</dt> 
 
<dt>&quot;available&quot; =&gt; boolean</dt> 
 
<dt>&quot;copies_available&quot; =&gt; number of copies available</dt> 
 
<dt>&quot;copies_owned&quot; =&gt; number of copies owned</dt> 
 
<dt>&quot;type&quot; =&gt; availability type, provider dependant</dt> 

</dl>
<p>Not all fields are available for all service providers. For example, some will provide &quot;copies_available&quot;, making &quot;available&quot; redundant, whereas others will just provide &quot;available&quot;.</p> <h3>is_item_available ($item_id)</h3>
<p><i>Returns boolean</i></p>
<p>Simplified version of <b>item_availability()</b></p> <h2>INDIVIDUAL USER AUTHENTICATION AND METHODS</h2> <h3>user_id / password</h3>
<p>Provider authentication API is used to get an authorized session.</p>
<p><i>auth_by_user_id($user_id, </i><i>$password</i><i>)</i></p>
<p>An example:</p>

<pre>    my $ils = WebService::ILS::Provider({
        client_id =&gt; $client_id,
        client_secret =&gt; $client_secret,
    });
    eval { $ils-&gt;auth_by_user_id( $user_id, $password ) };
    if ($@) { some_error_handling(); return; }
    $session{ils_access_token} = $ils-&gt;access_token;
    $session{ils_access_token_type} = $ils-&gt;access_token_type;
    ...
    Somewhere else in your app:
    my $ils = WebService::ILS::Provider({
        client_id =&gt; $client_id,
        client_secret =&gt; $client_secret,
        access_token =&gt; $session{ils_access_token},
        access_token_type =&gt; $session{ils_access_token_type},
    });
 
    my $checkouts = $ils-&gt;checkouts;
</pre> <h3>Authentication at the provider</h3>
<p>User is redirected to the provider authentication url, and after authenticating at the provider redirected back with some kind of auth token. Requires url to handle return redirect from the provider.</p>
<p>It can be used as an alternative to FB and Google auth.</p>
<p>This is just to give an idea, specifics heavily depend on the provider</p>
<p><i>auth_url ($redirect_back_uri)</i></p>
<p>Returns provider authentication url to redirect to</p>
<p><i>auth_token_param_name ()</i></p>
<p>Returns auth code url param name</p>
<p><i>auth_by_token ($provider_token)</i></p>
<p>An example:</p>

<pre>    my $ils = WebService::ILS::Provider({
        client_id =&gt; $client_id,
        client_secret =&gt; $client_secret,
    });
    my $redirect_url = $ils-&gt;auth_url(&quot;http://myapp.com/ils-auth&quot;);
    $response-&gt;redirect($redirect_url);
    ...
    After successful authentication at the provider, provider redirects
    back to specified app url (http://myapp.com/ils-auth)
    /ils-auth handler:
    my $auth_token = $req-&gt;param( $ils-&gt;auth_token_param_name )
        or some_error_handling(), return;
    local $@;
    eval { $ils-&gt;auth_by_token( $auth_token ) };
    if ($@) { some_error_handling(); return; }
    $session{ils_access_token} = $ils-&gt;access_token;
    $session{ils_access_token_type} = $ils-&gt;access_token_type;
    ...
    Somewhere else in your app:
    passing access token to the constructor as above
</pre> <h2>CIRCULATION METHODS</h2> <h3>patron ()</h3>
<p><i>Returns patron record:</i></p>
<dl> 
<dt>&quot;id&quot;</dt> 
 
<dt>&quot;active&quot; =&gt; boolean</dt> 
 
<dt>&quot;copies_available&quot; =&gt; number of copies available</dt> 
 
<dt>&quot;checkout_limit&quot; =&gt; number of checkouts allowed</dt> 
 
<dt>&quot;hold_limit&quot; =&gt; number of holds allowed</dt> 

</dl> <h3>holds ()</h3>
<p><i>Returns holds record:</i></p>
<dl> 
<dt>&quot;total&quot; =&gt; number of items on hold</dt> 
 
<dt>&quot;items&quot; =&gt; list of individual items</dt> 

</dl>
<p>In addition to Item record fields described above, item records will have:</p>
<dl> 
<dt>&quot;placed_datetime&quot; =&gt; hold timestamp, with or without timezone</dt> 
 
<dt>&quot;queue_position&quot; =&gt; user's position in the waiting queue, if available</dt> 

</dl> <h3>place_hold ($item_id)</h3>
<p><i>Returns holds item record (as described above)</i></p>
<p>In addition, &quot;total&quot; field will be incorported as well.</p> <h3>remove_hold ($item_id)</h3>
<p><i>Returns true to indicate success</i></p>
<p>Returns true in case user does not have a hold on the item. Throws exception in case of any other failure.</p> <h3>checkouts ()</h3>
<p><i>Returns checkout record:</i></p>
<dl> 
<dt>&quot;total&quot; =&gt; number of items on hold</dt> 
 
<dt>&quot;items&quot; =&gt; list of individual items</dt> 

</dl>
<p>In addition to Item record fields described above, item records will have:</p>
<dl> 
<dt>&quot;checkout_datetime&quot; =&gt; checkout timestamp, with or without timezone</dt> 
 
<dt>&quot;expires&quot; =&gt; date (time) checkout expires</dt> 
 
<dt>&quot;url&quot; =&gt; download/stream url</dt> 
 
<dt>&quot;files&quot; =&gt; an arrayref of downloadable file details title, url, size</dt> 

</dl> <h3>checkout ($item_id)</h3>
<p><i>Returns checkout item record (as described above)</i></p>
<p>In addition, &quot;total&quot; field will be incorported as well.</p> <h3>return ($item_id)</h3>
<p><i>Returns true to indicate success</i></p>
<p>Returns true in case user does not have the item checked out. Throws exception in case of any other failure.</p> <h2>NATIVE METHODS</h2>
<p>All Discovery and Circulation methods (with exception of <b>remove_hold()</b> and <b>return()</b>, where it does not make sense) have native_*() counterparts, eg <b>native_search()</b>, <b>native_item_availability()</b>, <b>native_checkout()</b> etc.</p>
<p>In case of single item methods, <b>native_item_availability()</b>, <b>native_checkout()</b> etc, they take item_id as parameter. Otherwise, it's a hashref of HTTP request params (GET or POST).</p>
<p>Return value is a record as returned by API.</p>
<p>Individual provider subclasses provide additional provider specific native methods.</p> <h2>UTILITY METHODS</h2> <h3>Error constants</h3>
<dl> 
<dt>&quot;ERROR_ACCESS_TOKEN&quot;</dt> 
 
<dt>&quot;ERROR_NOT_AUTHENTICATED&quot;</dt> 

</dl> <h3>error_message ($exception_string)</h3>
<p><i>Returns error message probably suitable for displaying to the user</i></p>
<p>Example:</p>

<pre>    my $res = eval { $ils-&gt;checkout($id) }; 
    if ($@) {
        my $msg = $ils-&gt;error_message($@);
        display($msg);
        log_error($@);
    }
</pre> <h3>is_access_token_error ($exception_string)</h3>
<p><i>Returns true if the error is access token related</i></p> <h3>is_not_authenticated_error ($exception_string)</h3>
<p><i>Returns true if the error is &quot;Not authenticated&quot;</i></p> <h2>TODO</h2>
<p>Federated search</p> <h2>LICENSE</h2>
<p>Copyright (C) Catalyst IT NZ Ltd Copyright (C) Bywater Solutions</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Srdjan JankoviX &lt;srdjan@catalyst.net.nz&gt;</p>

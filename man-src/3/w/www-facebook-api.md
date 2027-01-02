---
title: "WWW::Facebook::API(3)"
name: "www-facebook-api"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-facebook-api/"
description: "WWW::Facebook::API – Facebook API implementation"
---

<p>WWW::Facebook::API – Facebook API implementation</p> <h2>VERSION</h2>
<p>This document and others distributed with this module describe WWW::Facebook::API version 0.4.18</p> <h2>SYNOPSIS</h2>
<pre><code>    use WWW::Facebook::API;
    # @ENV{qw/WFA_API_KEY WFA_SECRET WFA_DESKTOP/} are the initial values,
    # so use those if you only have one app and don't want to pass in values
    # to constructor
    my $client = WWW::Facebook::API-&gt;new(
        desktop =&gt; 0,
        api_key =&gt; 'your api key',
        secret =&gt; 'your secret key',
    );
    
    # Change API key and secret
    print "Enter your public API key: ";
    chomp( my $val = &lt;STDIN&gt; );
    $client-&gt;api_key($val);
    print "Enter your API secret: ";
    chomp($val = &lt;STDIN&gt; );
    $client-&gt;secret($val);
    
    # not needed if web app (see $client-&gt;canvas-&gt;get_fb_params)
    $client-&gt;auth-&gt;get_session( $token );
    
    use Data::Dumper;
    my $friends_perl = $client-&gt;friends-&gt;get;
    print Dumper $friends_perl;
    
    my $notifications_perl = $client-&gt;notifications-&gt;get;
    print Dumper $notifications_perl;
    
    # Current user's quotes
    my $quotes_perl = $client-&gt;users-&gt;get_info(
        uids   =&gt; $friends_perl,
        fields =&gt; ['quotes']
    );
    print Dumper $quotes_perl;
    
    $client-&gt;auth-&gt;logout;</code></pre><h2>DESCRIPTION</h2>
<p>A Perl implementation of the Facebook API, working off of the canonical Java and PHP implementations. By default it uses JSON::Any to parse the response returned by Facebook's server. There is an option to return the raw response in either XML or JSON (See the &quot;parse&quot; method below). As the synopsis states, the following environment variables are used to set the defaults for new instances:</p>

<pre>    WFA_API_KEY
    WFA_SECRET
    WFA_SESSION_KEY
    WFA_DESKTOP
</pre>
<p>Additionally, for each instance that is created, the following environment variables are used if no values are set:</p>

<pre>    WFA_API_KEY_APP_PATH
    WFA_SECRET_APP_PATH
    WFA_SESSION_KEY_APP_PATH
    WFA_DESKTOP_APP_PATH
</pre>
<p>Where &quot;APP_PATH&quot; is replaced by whatever $client-&gt;app_path returns, with all non-alphanumeric characters replaced with an underscore and all characters upcased (e.g., foo-bar-baz becomes FOO_BAR_BAZ).</p> <h2>SUBROUTINES/METHODS</h2>
<dl> 
<dt>new( %params )</dt> 
<dd>Returns a new instance of this class. You are able to pass in any of the attribute method names in WWW::Facebook::API to set its value:  <pre>    my $client = WWW::Facebook::API-&gt;new(
        parse           =&gt; 1,
        format          =&gt; 'JSON',
        secret          =&gt; 'application_secret_key',
        api_key         =&gt; 'application_key',
        session_key     =&gt; 'session_key',
        session_expires =&gt; 'session_expires',
        session_uid     =&gt; 'session_uid',
        desktop         =&gt; 1,
        api_version     =&gt; '1.0',
        callback        =&gt; 'callback_url',
        next            =&gt; 'next',
        popup           =&gt; 'popup',
        skipcookie      =&gt; 'skip_cookie',
        throw_errors    =&gt; 1,
    );
    $copy = $client-&gt;new;
    </pre> </dd>
</dl> <h2>NAMESPACE METHODS</h2>
<p>All method names from the Facebook API are lower_cased instead of CamelCase.</p>
<dl> 
<dt>admin</dt> 
<dd>admin namespace of the API (See WWW::Facebook::API::Admin).</dd> 
<dt>application</dt> 
<dd>application namespace of the API (See WWW::Facebook::API::Application).</dd> 
<dt>auth</dt> 
<dd>For desktop apps, these are synonymous:  <pre>    $client-&gt;auth-&gt;get_session( $client-&gt;auth-&gt;create_token );
    $client-&gt;auth-&gt;get_session;
    </pre> <p>And that's all you really have to do (but see WWW::Facebook::API::Auth for details about opening a browser on *nix for Desktop apps). &quot;get_session&quot; automatically sets &quot;session_uid&quot;, &quot;session_key&quot;, and &quot;session_expires&quot; for $client. It returns nothing.</p> <p>If the desktop attribute is set to false the $token must be the auth_token returned from Facebook to your web app for that user:</p>  <pre>    if ( $q-&gt;param('auth_token')  ) {
        $client-&gt;auth-&gt;get_session( $q-&gt;param('auth_token') );
    }
    </pre> <p>&quot;get_session&quot; automatically sets &quot;session_uid&quot;, &quot;session_key&quot;, and &quot;session_expires&quot; for $client. It returns nothing.</p> <p>See WWW::Facebook::API::Auth for details.</p> </dd> 
<dt>canvas</dt> 
<dd>Work with the canvas. See WWW::Facebook::API::Canvas.  <pre>    $response = $client-&gt;canvas-&gt;get_user( $q )
    $response = $client-&gt;canvas-&gt;get_fb_params( $q )
    $response = $client-&gt;canvas-&gt;get_non_fb_params( $q )
    $response = $client-&gt;canvas-&gt;validate_sig( $q )
    $response = $client-&gt;canvas-&gt;in_fb_canvas( $q )
    $response = $client-&gt;canvas-&gt;in_frame( $q )
    </pre> </dd> 
<dt>comments</dt> 
<dd>comments namespace of the API (See WWW::Facebook::API::Comments).</dd> 
<dt>connect</dt> 
<dd>connect namespace of the API (See WWW::Facebook::API::Connect).</dd> 
<dt>data</dt> 
<dd>data namespace of the API (See WWW::Facebook::API::Data). All method names from the Facebook API are lower_cased instead of CamelCase:  <pre>    $response = $client-&gt;data-&gt;set_cookie( uid =&gt; 23, qw/name foo value bar/);
    $cookies = $client-&gt;data-&gt;get_cookies(
        uid =&gt; 4534,
        name =&gt; 'foo',
    );
    </pre> </dd> 
<dt>events</dt> 
<dd>events namespace of the API (See WWW::Facebook::API::Events). All method names from the Facebook API are lower_cased instead of CamelCase:  <pre>    $response = $client-&gt;events-&gt;get(
        uid =&gt; 'uid',
        eids =&gt; [@eids],
        start_time =&gt; 'utc',
        end_time =&gt; 'utc',
        rsvp_status =&gt; 'attending|unsure|declined|not_replied',
    );
    $response = $client-&gt;events-&gt;get_members( eid =&gt; 233 );
    </pre> </dd> 
<dt>fbml</dt> 
<dd>fbml namespace of the API (See WWW::Facebook::API::FBML). All method names from the Facebook API are lower_cased instead of CamelCase:  <pre>    $response = $client-&gt;fbml-&gt;set_ref_handle( handle =&gt; '', fbml =&gt; '');
    $response = $client-&gt;fbml-&gt;refresh_img_src( url =&gt; '');
    $response = $client-&gt;fbml-&gt;refresh_ref_url( url =&gt; '');
    </pre> </dd> 
<dt>feed</dt> 
<dd>feed namespace of the API (See WWW::Facebook::API::Feed). All method names from the Facebook API are lower_cased instead of CamelCase:  <pre>    $response
        = $client-&gt;feed-&gt;publish_story_to_user(
            title   =&gt; 'title',
            body    =&gt; 'markup',
            ...
    );
    $response
        = $client-&gt;feed-&gt;publish_action_of_user(
            title   =&gt; 'title',
            body    =&gt; 'markup',
            ...
    );
    $response
        = $client-&gt;feed-&gt;publish_templatized_action(
            actor_id       =&gt; 'title',
            title_template =&gt; 'markup',
            ...
    );
    </pre> </dd> 
<dt>fql</dt> 
<dd>fql namespace of the API (See WWW::Facebook::API::FQL):  <pre>    $response = $client-&gt;fql-&gt;query( query =&gt; 'FQL query' );
    </pre> </dd> 
<dt>friends</dt> 
<dd>friends namespace of the API (See WWW::Facebook::API::Friends). All method names from the Facebook API are lower_cased instead of CamelCase:  <pre>    $response = $client-&gt;friends-&gt;get;
    $response = $client-&gt;friends-&gt;get_app_users;
    $response
        = $client-&gt;friends-&gt;are_friends( uids1 =&gt; [1,5,8], uids2 =&gt; [2,3,4] );
    $response = $client-&gt;friends-&gt;get_lists;
    </pre> </dd> 
<dt>groups</dt> 
<dd>groups namespace of the API (See WWW::Facebook::API::Groups). All method names from the Facebook API are lower_cased instead of CamelCase:  <pre>    $response = $client-&gt;groups-&gt;get( uid =&gt; 234324, gids =&gt; [2423,334] );
    $response = $client-&gt;groups-&gt;get_members( gid =&gt; 32 );
    </pre> </dd> 
<dt>intl</dt> 
<dd>intl namespace of the API (See WWW::Facebook::API::Intl).</dd> 
<dt>links</dt> 
<dd>links namespace of the API (See WWW::Facebook::API::Links).</dd> 
<dt>livemesssage</dt> 
<dd>liveMesssage namespace of the API (See WWW::Facebook::API::LiveMesssage).</dd> 
<dt>message</dt> 
<dd>message namespace of the API (See WWW::Facebook::API::Message).</dd> 
<dt>notes</dt> 
<dd>notes namespace of the API (See WWW::Facebook::API::Notes).</dd> 
<dt>notifications</dt> 
<dd>notifications namespace of the API (See WWW::Facebook::API::Notifications). All method names from the Facebook API are lower_cased instead of CamelCase:  <pre>    $response = $client-&gt;notifications-&gt;get;
    $response = $client-&gt;notifications-&gt;send(
        to_ids =&gt; [ 1, 3 ],
        notification =&gt; 'FBML notification markup',
    );
    $response = $client-&gt;notifications-&gt;send_email(
        recipients =&gt; [1, 2343, 445],
        subject =&gt; 'subject',
        text =&gt; 'text version of email body',
        fbml  =&gt; 'fbml version of email body',
    );
    </pre> </dd> 
<dt>pages</dt> 
<dd>pages namespace of the API (See WWW::Facebook::API::Pages). All method names from the Facebook API are lower_cased instead of CamelCase:  <pre>    $response = $client-&gt;pages-&gt;get_info(
        page_ids =&gt; [@pages],
        fields   =&gt; [@fields],
        uid      =&gt; 'user',
        type     =&gt; 'page type',
    );
    $page_added_app = $client-&gt;pages-&gt;is_app_added( page_id =&gt; 'page' );
    $is_admin = $client-&gt;pages-&gt;is_admin( page_id =&gt; 'page' );
    $is_fan = $client-&gt;pages-&gt;is_fan( page_id =&gt; 'page', uid =&gt; 'uid' )
    </pre> </dd> 
<dt>permissions</dt> 
<dd>permissions namespace of the API (See WWW::Facebook::API::Permissions).</dd> 
<dt>photos</dt> 
<dd>photos namespace of the API (See WWW::Facebook::API::Photos). All method names from the Facebook API are lower_cased instead of CamelCase:  <pre>    $response = $client-&gt;photos-&gt;add_tag(
            pid =&gt; 2,
            tag_uid =&gt; 3,
            tag_text =&gt; &quot;me&quot;,
            x =&gt; 5,
            y =&gt; 6
        );
    $response = $client-&gt;photos-&gt;create_album(
            name =&gt; 'fun in the sun',
            location =&gt; 'California',
            description =&gt; &quot;Summer '07&quot;,
    );
    $response = $client-&gt;photos-&gt;get( aid =&gt; 2, pids =&gt; [4,7,8] );
    $response = $client-&gt;photos-&gt;get_albums( uid =&gt; 1, pids =&gt; [3,5] );
    $response = $client-&gt;photos-&gt;get_tags( pids =&gt; [4,5] );
    $response = $client-&gt;photos-&gt;upload(
        aid =&gt; 5,
        caption =&gt; 'beach',
        data =&gt; 'raw data',
    );
    </pre> </dd> 
<dt>profile</dt> 
<dd>profile namespace of the API (See WWW::Facebook::API::Profile). All method names from the Facebook API are lower_cased instead of CamelCase:  <pre>    $response = $client-&gt;profile-&gt;get_fbml( uid =&gt; 3 );
    $response = $client-&gt;profile-&gt;set_fbml( uid =&gt; 5,
        profile =&gt; 'markup',
        profile_action =&gt; 'markup',
        mobile_profile =&gt; 'markup',
    );
    </pre> </dd> 
<dt>sms</dt> 
<dd>sms namespace of the API (See WWW::Facebook::API::SMS).</dd> 
<dt>status</dt> 
<dd>status namespace of the API (See WWW::Facebook::API::Status).</dd> 
<dt>stream</dt> 
<dd>stream namespace of the API (See WWW::Facebook::API::Stream).</dd> 
<dt>users</dt> 
<dd>users namespace of the API (See WWW::Facebook::API::Users). All method names from the Facebook API are lower_cased instead of CamelCase:  <pre>    $response = $client-&gt;users-&gt;get_info(
        uids =&gt; 2343,
        fields =&gt; [ qw/about_me quotes/ ]
    );
    $uid = $client-&gt;users-&gt;get_logged_in_user;
    $response = $client-&gt;users-&gt;has_app_permission(
        ext_perm =&gt; 'status_update|photo_upload'
    );
    $app_added = $client-&gt;users-&gt;is_app_user;
    $response = $client-&gt;users-&gt;set_status(
        status =&gt; 'status message',
        clear =&gt; 1|0,
    );
    </pre> </dd> 
<dt>video</dt> 
<dd>video namespace of the API (See WWW::Facebook::API::Video).</dd>
</dl> <h2>ATTRIBUTE METHODS</h2>
<p>These are methods to get/set the object's attributes.</p>
<dl> 
<dt>api_key( $new_api_key )</dt> 
<dd>The developer's API key. If $ENV{'WFA_API_KEY'} is set, all instances will be initialized with its value. See the Facebook API documentation for more information.</dd> 
<dt>api_version( $new_version )</dt> 
<dd>Which version to use (default is &quot;1.0&quot;, which is the latest one supported currently). Corresponds to the argument &quot;v&quot; that is passed in to methods as a parameter.</dd> 
<dt><b>app_id()</b></dt> 
<dd>The application id where your Facebook app is described, e.g.:  <pre>    http://www.facebook.com/apps/application.php?id=THIS_NUMBER
    </pre> <p>Remember, &quot;WWW::Facebook::API&quot; is not that clairvoyant: You must first set this number (when calling &quot;new()&quot;) in order to use it.</p> </dd> 
<dt><b>app_path()</b></dt> 
<dd>If using the Facebook canvas, the path to your application. For example if your application is at http://apps.facebook.com/example/ this should be &quot;example&quot;.</dd> 
<dt><b>apps_uri()</b></dt> 
<dd>The apps uri for Facebook apps. The default is http://apps.facebook.com/.</dd> 
<dt>callback( $new_default_callback )</dt> 
<dd>The callback URL for your application. See the Facebook API documentation. Just a convenient place holder for the value.</dd> 
<dt>call_success( $is_success, $error_message )</dt> 
<dd>Takes in two values, the first setting the object's last_call_success attribute, and the second setting the object's last_error attribute. Returns an array reference containing the last_call_success and last_error values, in that order:  <pre>    my $response = $client-&gt;call_success( 1, undef );
    if ( $response-&gt;[0] == 1 ) {
        print 'Last call successful';
    }
    if ( not defined $response-&gt;[1] ) {
        print 'Error message is undefined';
    }
    $client-&gt;call_success( 0,'2: The service is not available at this time.');
    $response = $client-&gt;call_success;
    if ( not $response-&gt;[0] ) {
        print 'Last call unsuccessful';
    }
    if ( not defined $response-&gt;[1] ) {
        print &quot;Error $response-&gt;[1]&quot;;
    }
    </pre> <p>The &quot;call&quot; method calls this method, and shouldn't need to be called to set anything, just to get the value later if &quot;throw_errors&quot; is false.</p> </dd> 
<dt>config($filename)</dt> 
<dd>Used when instantiating a new object to set the environment variables. The file has a simple, BASH-style format:  <pre>    WFA_API_KEY_MYAPP=383378efa485934bc
    WFA_SECRET_MYAPP=234234ac902f340923
    WFA_SESSION_KEY_MYAPP=34589349abce989d
    WFA_DESKTOP_MYAPP=1
    </pre> <p>If the file is found, and the environment variables are already set, then the variables will not be changed.</p> </dd> 
<dt>debug(0|1)</dt> 
<dd>A boolean set to either true or false, determining if debugging messages should be carped for REST calls. Defaults to 0.</dd> 
<dt>desktop(0|1)</dt> 
<dd>A boolean signifying if the client is being used for a desktop application. If $ENV{'WFA_DESKTOP'} is set, all instances will be initialized with its value. Defaults to 0 otherwise. See the Facebook API documentation for more information.</dd> 
<dt>format('JSON'|'XML')</dt> 
<dd>The default format to use if none is supplied with an API method call. Currently available options are XML and JSON. Defaults to JSON.</dd> 
<dt>last_call_success(1|0)</dt> 
<dd>A boolean set to true or false, to show whether the last call was successful or not. Called by &quot;call_success&quot;. Defaults to 1.</dd> 
<dt>last_error( $error_message )</dt> 
<dd>A string holding the error message of the last failed call to the REST server. Called by &quot;call_success&quot;. Defaults to undef.</dd> 
<dt>next( $new_default_next_url )</dt> 
<dd>See the Facebook API documentation's Authentication Guide. Just a convenient place holder for the value.</dd> 
<dt>parse(1|0)</dt> 
<dd>Defaults to 1. If set to true, the response returned by each method call will be a Perl structure (see each method for the structure it will return). If it is set to 0, the response string from the server will be returned. (The response string is unescaped if the 'desktop' attribute is false).</dd> 
<dt>popup( $popup )</dt> 
<dd>See the Facebook API documentation's Authentication Guide. Just a convenient place holder for the value.</dd> 
<dt>query( $query )</dt> 
<dd>Stores the current query object to use (either CGI or Apache::Request) but really anything that implements the &quot;param()&quot; method can be used. <b>N.B.</b> <b>When using </b><b>&quot;require_*&quot;</b><b> methods below, Apache::Request will croak because it</b> <b>does not implement a redirect method.</b></dd> 
<dt>secret( $new_secret_key )</dt> 
<dd>For a desktop application, this is the secret that is used for calling &quot;auth-&gt;create_token&quot; and &quot;auth-&gt;get_session&quot;. For a web application, secret is used for all calls to the API. If $ENV{'WFA_SECRET'} is set, all instances will be initialized with its value. See the Facebook API documentation under Authentication for more information.</dd> 
<dt>server_uri( $new_server_uri )</dt> 
<dd>The server uri to access the Facebook REST server. Default is 'http://api.facebook.com/restserver.php'. Used to make calls to the Facebook server, and useful for testing. See the Facebook API documentation.</dd> 
<dt>session_expires( $new_expires )</dt> 
<dd>The session expire timestamp for the client's user. Automatically set when &quot;$client-&gt;auth-&gt;get_session&quot; is called. See the Facebook API documentation.</dd> 
<dt>session_key( $new_key )</dt> 
<dd>The session key for the client's user. Automatically set when &quot;$client-&gt;auth-&gt;get_session&quot; is called. See the Facebook API documentation.</dd> 
<dt>session_uid( $new_uid )</dt> 
<dd>The session's uid for the client's user. Automatically set when &quot;$client-&gt;auth-&gt;get_session&quot; is called. See the Facebook API documentation.</dd> 
<dt>skipcookie(0|1)</dt> 
<dd>See the Facebook API documentation's Authentication Guide. Just a convenient place holder for the value.</dd> 
<dt>throw_errors(0|1)</dt> 
<dd>A boolean set to either true of false, signifying whether or not to &quot;confess&quot; when an error is returned from the REST server.</dd> 
<dt>ua</dt> 
<dd>The LWP::UserAgent agent used to communicate with the REST server. The agent_alias is initially set to &quot;Perl-WWW-Facebook-API/0.4.18&quot;.</dd>
</dl> <h2>PUBLIC METHODS</h2>
<dl> 
<dt>call( $method, %args )</dt> 
<dd>The method which other submodules within WWW::Facebook::API use to call the Facebook REST interface. It takes in a string signifying the method to be called (e.g., 'auth.getSession'), and key/value pairs for the parameters to use: <br/> $client-&gt;call( 'auth.getSession', auth_token =&gt; 'b3324235e' ); <p>For all calls, if &quot; parse &quot; is set to true and an empty hash/array reference is returned from facebook, nothing will be returned instead of the empty hash/array reference.</p> </dd> 
<dt>generate_sig( params =&gt; $params_hashref, secret =&gt; $secret )</dt> 
<dd>Generates a sig when given a parameters hash reference and a secret key.</dd> 
<dt>get_add_url( %params )</dt> 
<dd>Returns the URL to add your application with the parameters (that are given) included. Note that the API key and the API version parameters are also included automatically. If the &quot;next&quot; parameter is passed in, it's string-escaped. Used for platform applications:  <pre>    $response = $client-&gt;get_add_url( next =&gt; 'http://my.website.com' );
    # prints http://www.facebook.com/app.php?api_key=key&amp;v=1.0
    #        &amp;next=http%3A%2F%2Fmy.website.com
    print $response;
    </pre> </dd> 
<dt>get_app_url</dt> 
<dd>Returns the URL to your application, if using the Facebook canvas. Uses &lt;$client-&gt;app_path&gt;, which you have to set yourself (See &lt;app_path&gt; below).</dd> 
<dt>get_facebook_url( $subdomain )</dt> 
<dd>Returns the URL to Facebook. You can specifiy a specific network as a parameter:  <pre>    $response = $client-&gt;get_facebook_url( 'apps' );
    print $response;    # prints http://apps.facebook.com
    </pre> </dd> 
<dt><b>get_infinite_session_url()</b></dt> 
<dd>Returns the URL for the user to generate an infinite session for your application:  <pre>    $response = $client-&gt;get_infinite_session_url;
    # prints http://www.facebook.com/codegen.php?api_key=key&amp;v=1.0
    print $response;
    </pre> <p>From what I've seen, the session keys that Facebook returns don't expire automatically, so as long as you don't call $client-&gt;auth-&gt;logout, you shouldn't even need to worry about this.</p> </dd> 
<dt>get_login_url( %params )</dt> 
<dd>Returns the URL to login to your application with the parameters (that are defined) included. If the &quot;next&quot; parameter is passed in, it's string-escaped:  <pre>    $response = $client-&gt;get_login_url( next =&gt; 'http://my.website.com' );
    # prints http://www.facebook.com/login.php?api_key=key&amp;v=1.0
    #        &amp;next=http%3A%2F%2Fmy.website.com
    print $response;
    </pre> </dd> 
<dt>get_url( $type, @args )</dt> 
<dd>Called by all the above &quot;get_*_url&quot; methods above. $type can be 'login', 'app', 'add', 'facebook', 'infinite_session', or 'custom'. @args contains the query parameters for the the cases when $type is not 'app' or 'facebook'. In the case of 'custom', the first item in @args is the url path relative to the facebook website. All of the &quot;get_*_url&quot; methods correspond to the ones in the official PHP client.</dd> 
<dt>log_string($params_hashref, $response)</dt> 
<dd>Pass in the params and the response from a call, and it will make a formatted string out of it showing the parameters used, and the response received.</dd> 
<dt>redirect( $url, $query_object )</dt> 
<dd>Called by &quot;require()&quot; to redirect the user either within the canvas or without. If no &lt;$query_object&gt; is defined, then whatever is in &quot;$client-&gt;query&quot; will be used. (See WWW::Facebook::API::Canvas) If no redirect is required, nothing is returned. That is the only case when there is no return value. If a redirect <b>is</b> required, there are two cases that are covered:</dd>
</dl> <dl> 
<dt>user not logged in</dt> 
<dd>If there isn't a user logged in to Facebook's system, then a redirect to the Facebook login page is printed to STDOUT with a next parameter to the appropriate page. The redirect is called with the the CGI module that comes standard with perl. The return value in this case is 1.</dd> 
<dt>user logged in</dt> 
<dd>If the user is logged in to Facebook, and a redirect is required, the necessary FBML is returned: &quot;&lt;fb:redirect url=&quot;WHATEVER&quot;&gt;&quot;. So the return value is the FBML, which you can then print to STDOUT.</dd>
</dl> 
<dl> 
<dt>require_add( $query )</dt> 
<dd>Redirects the user to what &quot;get_add_url()&quot; returns. See &quot;require()&quot; below for the $query parameter.</dd> 
<dt>require_frame( $query )</dt> 
<dd>Redirects the user to what &quot;get_login_url( canvas =&quot; '1' )&gt; returns. See &quot;require()&quot; below for the $query parameter.</dd> 
<dt>require_login( $query )</dt> 
<dd>Redirects the user to what &quot;get_login_url()&quot; returns. See &quot;require()&quot; below for the $query parameter.</dd> 
<dt>require( $what, $query )</dt> 
<dd>The official PHP client has &quot;require_*&quot; methods that take no arguments. Logically, you better know what you want to require when you call each of them, so this API consolidates them into one method. The valid values for $what are 'add', 'frame', and 'login'. $query is the query object to use (most likely CGI). If $query is undefined, the value of &quot; $client-&quot;query &gt;&gt; is used.</dd> 
<dt>session( uid =&gt; $uid, key =&gt; $session_key, expires =&gt; $session_expires )</dt> 
<dd>Sets the &quot;user&quot;, &quot;session_key&quot;, and &quot;session_expires&quot; all at once.</dd> 
<dt>unescape_string($escaped_string)</dt> 
<dd>Returns its parameter with all the escape sequences unescaped. If you're using a web app, this is done automatically to the response.</dd> 
<dt>verify_sig( sig =&gt; $expected_sig, params =&gt; $params_hashref )</dt> 
<dd>Checks the signature for a given set of parameters against an expected value.</dd>
</dl> <h2>PRIVATE METHODS</h2>
<dl> 
<dt>_add_url_params( %params )</dt> 
<dd>Called by both &quot;get_login_url&quot; and &quot;get_add_url&quot; to process any of their parameters. Prepends the api_key and the version number as parameters and returns the parameter string.</dd> 
<dt>_check_values_of($params_hashref)</dt> 
<dd>Makes sure all the values of the $params_hashref that need to be set are set. Uses the defaults for those values that are needed and not supplied.</dd> 
<dt>_format_and_check_params( $method, %args )</dt> 
<dd>Format method parameters (given in %args) according to Facebook API specification. Returns a list of items: A hash reference of the newly formatted params (based on %params) and the raw data (and filename, if passed in) if the call is a photo or video upload:  <pre>    ($params, $raw_data, $filename) = $self-&gt;_format_and_check_params( $method, %args );
    </pre> </dd> 
<dt>_has_error_response( $response )</dt> 
<dd>Determines if the response is an error, and logs it appropriately. Returns true if response is an error, false otherwise.</dd> 
<dt>is_empty_response( $response )</dt> 
<dd>Determines if the response is an empty hash or array reference. Returns true if the response is empty, false otherwise.</dd> 
<dt>_post_request( $params_hashref, $sig, $raw_data, $filename )</dt> 
<dd>Used by &quot;call&quot; to post the request to the REST server and return the response. $raw_data and $filename are used when uploading a photo or video to Facebook.</dd> 
<dt>_parse($string)</dt> 
<dd>Parses the response from a call to the Facebook server to make it a Perl data structure, and returns the result.</dd> 
<dt><b>_parser()</b></dt> 
<dd>Returns a new instance of JSON::Any.</dd> 
<dt>_reformat_response( $params, $response )</dt> 
<dd>Reformats the response according to whether the app is a desktop app, if the response should be parsed (i.e., changed to a Perlish structure), if the response is empty, etc. Returns the reformatted response.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Unable to load JSON module for parsing: %s</dt> 
<dd>JSON::Any was not able to load one of the JSON modules it uses to parse JSON. Please make sure you have one (of the several) JSON modules it can use installed.</dd> 
<dt>Error during REST call: %s</dt> 
<dd>This means that there's most likely an error in the server you are using to communicate to the Facebook REST server. Look at the traceback to determine why an error was thrown. Double-check that &quot;server_uri&quot; is set to the right location.</dd> 
<dt>Cannot create namespace %s: %s</dt> 
<dd>Cannot create the needed subclass method. Contact the developer to report.</dd> 
<dt>Cannot create attribute %s: %s</dt> 
<dd>Cannot create the needed attribute method. Contact the developer to report.</dd> 
<dt>_format_and_check_params must be called in list context!</dt> 
<dd>You're using a private method call and you're not calling it in list context. It returns a list of items, all of which should be interesting to you.</dd> 
<dt>Cannot open %s</dt> 
<dd>Cannot open the configuration file. Make sure the filename is correct and that the program has the appropriate permissions.</dd> 
<dt>Cannot close %s</dt> 
<dd>Cannot close the configuration file. Make sure the filename is correct and that the program has the appropriate permissions.</dd>
</dl> <h2>FAQ</h2>
<dl> 
<dt>Id numbers returned by Facebook are being rounded. What is the problem?</dt> 
<dd>The JSON module that is installed on your system is converting the numbers to Perl and is losing precision in the process. Make sure you have the latest JSON::XS module installed or JSON::DWIW (any recent version of either should work).</dd> 
<dt>How do I run the examples in the examples directory?</dt> 
<dd>There are two types of examples in the examples directory, desktop-based and web-based. With desktop-based, the api key and secret key are prompted for on STDIN, and then the user's browser is opened and directed to the Facebook log in page. Currently, the desktop-based examples pause for 20 seconds to allow for the user to enter in their credentials. <p>With web-based, you have to pass in the api key, secret key, and app path to the constructor, and then place the script at the callback url you specified in the Facebook setup for your application. For instance, when using the web-based example, you might have the following callback url (note the trailing slash):</p>  <pre>    http://www.example.com/facebook-canvas-json/
    </pre> <p>You have to make sure the required Perl modules are in the @INC path for the web server process, otherwise there will be a 500 Internal Server error. The easiest way to do that is to put the following at the top of the example script (as long as &quot;path-to-perl5-libs&quot; is readable by the web server process):</p>  <pre>    use lib &quot;path-to-perl5-libs&quot;;
    </pre> </dd> 
<dt>I'm getting the &quot;Multiple values for %s&quot; error from WFA::Canvas. Help?</dt> 
<dd>This usually means that your forms are using GET rather than POST to Facebook URLs. Change your forms to use POST and the problem should be resolved. (See RT#31620 and RT#31944 for more information).</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>WWW::Facebook::API requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>version Crypt::SSLeay Digest::MD5 JSON::Any Time::HiRes LWP::UserAgent</p> <h2>INCOMPATIBILITIES</h2>
<p>None.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-www-facebook-api@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>SOURCE REPOSITORY</h2>
<p>http://github.com/unobe/perl-wfa/tree/master</p> <h2>TESTING</h2>
<p>There are some live tests included, but they are only run if the following environment variables are set: <br/> WFA_API_KEY_TEST <br/> WFA_SECRET_TEST <br/> WFA_SESSION_KEY_TEST</p>
<p>Additionally, if your app is a desktop one, you must set &quot;WFA_DESKTOP_TEST&quot;. Also, the session key must be valid for the API key being used.</p>
<p>To enable POD coverage and POD formattings tests, set &quot;PERL_TEST_POD&quot; to true. To enable Perl::Critic tests, set &quot;_PERL_TEST_CRITIC&quot; to true.</p> <h2>AUTHOR</h2>
<p>David Romano &quot;&lt;unobe@cpan.org&gt;&quot;</p> <h2>CONTRIBUTORS</h2>
<p>Anthony Bouvier &quot;none&quot;</p>
<p>Clayton Scott &quot;http://www.matrix.ca&quot;</p>
<p>David Leadbeater &quot;http://dgl.cx&quot;</p>
<p>Derek Del Conte &quot;derek@delconte.org&quot;</p>
<p>Gisle Aas &quot;none&quot;</p>
<p>J. Shirley &quot;&lt;jshirley@gmail.com&gt;&quot;</p>
<p>Jim Spath &quot;&lt;jspath@gmail.com&gt;&quot;</p>
<p>Kevin Riggle &quot;none&quot;</p>
<p>Larry Mak &quot;none&quot;</p>
<p>Louis-Philippe &quot;none&quot;</p>
<p>Matt Sickler &quot;&lt;imMute@mail.msk3.ath.cx&gt;&quot;</p>
<p>Nick Gerakines &quot;&lt;nick@socklabs.com&gt;&quot;</p>
<p>Olaf Alders &quot;&lt;olaf@wundersolutions.com&gt;&quot;</p>
<p>Patrick Michael Kane &quot;&lt;pmk@wawd.com&gt;&quot;</p>
<p>Ryan D Johnson &quot;ryan@innerfence.com&quot;</p>
<p>Sean O'Rourke &quot;&lt;seano@cpan.org&gt;&quot;</p>
<p>Shawn Van Ittersum &quot;none&quot;</p>
<p>Simon Cavalletto &quot;&lt;simonm@cavalletto.org&gt;&quot;</p>
<p>Skyler Clark &quot;none&quot;</p>
<p>Thomas Sibley &quot;&lt;tsibley@cpan.org&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2007-2010, David Romano &quot;&lt;unobe@cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>

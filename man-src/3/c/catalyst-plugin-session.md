---
title: "Catalyst::Plugin::Session(3)"
name: "catalyst-plugin-session"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-plugin-session/"
description: "Catalyst::Plugin::Session – Generic Session plugin - ties together server side storage and client side state required to maintain session data."
---

<p>Catalyst::Plugin::Session – Generic Session plugin - ties together server side storage and client side state required to maintain session data.</p> <h2>SYNOPSIS</h2>
<pre><code>    # To get sessions to "just work", all you need to do is use these plugins:
    use Catalyst qw/
      Session
      Session::Store::FastMmap
      Session::State::Cookie
      /;
    # you can replace Store::FastMmap with Store::File - both have sensible
    # default configurations (see their docs for details)
    # more complicated backends are available for other scenarios (DBI storage,
    # etc)
    # after you've loaded the plugins you can save session data
    # For example, if you are writing a shopping cart, it could be implemented
    # like this:
    sub add_item : Local {
        my ( $self, $c ) = @_;
        my $item_id = $c-&gt;req-&gt;param("item");
        # $c-&gt;session is a hash ref, a bit like $c-&gt;stash
        # the difference is that it' preserved across requests
        push @{ $c-&gt;session-&gt;{items} }, $item_id;
        $c-&gt;forward("MyView");
    }
    sub display_items : Local {
        my ( $self, $c ) = @_;
        # values in $c-&gt;session are restored
        $c-&gt;stash-&gt;{items_to_display} =
          [ map { MyModel-&gt;retrieve($_) } @{ $c-&gt;session-&gt;{items} } ];
        $c-&gt;forward("MyView");
    }</code></pre><h2>DESCRIPTION</h2>
<p>The Session plugin is the base of two related parts of functionality required for session management in web applications.</p>
<p>The first part, the State, is getting the browser to repeat back a session key, so that the web application can identify the client and logically string several requests together into a session.</p>
<p>The second part, the Store, deals with the actual storage of information about the client. This data is stored so that the it may be revived for every request made by the same client.</p>
<p>This plugin links the two pieces together.</p> <h2>RECOMENDED BACKENDS</h2>
<dl> 
<dt>Session::State::Cookie</dt> 
<dd>The only really sane way to do state is using cookies.</dd> 
<dt>Session::Store::File</dt> 
<dd>A portable backend, based on Cache::File.</dd> 
<dt>Session::Store::FastMmap</dt> 
<dd>A fast and flexible backend, based on Cache::FastMmap.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>sessionid</dt> 
<dd>An accessor for the session ID value.</dd> 
<dt>session</dt> 
<dd>Returns a hash reference that might contain unserialized values from previous requests in the same session, and whose modified value will be saved for future requests. <p>This method will automatically create a new session and session ID if none exists.</p> <p>You can also set session keys by passing a list of key/value pairs or a hashref.</p>  <pre>    $c-&gt;session-&gt;{foo} = &quot;bar&quot;;      # This works.
    $c-&gt;session(one =&gt; 1, two =&gt; 2); # And this.
    $c-&gt;session({ answer =&gt; 42 });   # And this.
    </pre> </dd> 
<dt>session_expires</dt> 
<dd>This method returns the time when the current session will expire, or 0 if there is no current session. If there is a session and it already expired, it will delete the session and return 0 as well.</dd> 
<dt>flash</dt> 
<dd>This is like Ruby on Rails' flash data structure. Think of it as a stash that lasts for longer than one request, letting you redirect instead of forward. <p>The flash data will be cleaned up only on requests on which actually use $c-&gt;flash (thus allowing multiple redirections), and the policy is to delete all the keys which haven't changed since the flash data was loaded at the end of every request.</p> <p>Note that use of the flash is an easy way to get data across requests, but it's also strongly disrecommended, due it it being inherently plagued with race conditions. This means that it's unlikely to work well if your users have multiple tabs open at once, or if your site does a lot of AJAX requests.</p> <p>Catalyst::Plugin::StatusMessage is the recommended alternative solution, as this doesn't suffer from these issues.</p>  <pre>    sub moose : Local {
        my ( $self, $c ) = @_;
        $c-&gt;flash-&gt;{beans} = 10;
        $c-&gt;response-&gt;redirect( $c-&gt;uri_for(&quot;foo&quot;) );
    }
    sub foo : Local {
        my ( $self, $c ) = @_;
        my $value = $c-&gt;flash-&gt;{beans};
        # ...
        $c-&gt;response-&gt;redirect( $c-&gt;uri_for(&quot;bar&quot;) );
    }
    sub bar : Local {
        my ( $self, $c ) = @_;
        if ( exists $c-&gt;flash-&gt;{beans} ) { # false
        }
    }
    </pre> </dd> 
<dt>clear_flash</dt> 
<dd>Zap all the keys in the flash regardless of their current state.</dd> 
<dt>keep_flash @keys</dt> 
<dd>If you want to keep a flash key for the next request too, even if it hasn't changed, call &quot;keep_flash&quot; and pass in the keys as arguments.</dd> 
<dt>delete_session REASON</dt> 
<dd>This method is used to invalidate a session. It takes an optional parameter which will be saved in &quot;session_delete_reason&quot; if provided. <p>NOTE: This method will <b>also</b> delete your flash data.</p> </dd> 
<dt>session_delete_reason</dt> 
<dd>This accessor contains a string with the reason a session was deleted. Possible values include:</dd>
</dl> <ul> <li>&quot;address mismatch&quot;</li> <li>&quot;session expired&quot;</li>
</ul> 
<dl> 
<dt>session_expire_key $key, $ttl</dt> 
<dd>Mark a key to expire at a certain time (only useful when shorter than the expiry time for the whole session). <p>For example:</p>  <pre>    __PACKAGE__-&gt;config('Plugin::Session' =&gt; { expires =&gt; 10000000000 }); # &quot;forever&quot;
    (NB If this number is too large, Y2K38 breakage could result.)
    # later
    $c-&gt;session_expire_key( __user =&gt; 3600 );
    </pre> <p>Will make the session data survive, but the user will still be logged out after an hour.</p> <p>Note that these values are not auto extended.</p> </dd> 
<dt>change_session_id</dt> 
<dd>By calling this method you can force a session id change while keeping all session data. This method might come handy when you are paranoid about some advanced variations of session fixation attack. <p>If you want to prevent this session fixation scenario:</p>  <pre>    0) let us have WebApp with anonymous and authenticated parts
    1) a hacker goes to vulnerable WebApp and gets a real sessionid,
       just by browsing anonymous part of WebApp
    2) the hacker inserts (somehow) this values into a cookie in victim's browser
    3) after the victim logs into WebApp the hacker can enter his/her session
    </pre> <p>you should call change_session_id in your login controller like this:</p>  <pre>      if ($c-&gt;authenticate( { username =&gt; $user, password =&gt; $pass } )) {
        # login OK
        $c-&gt;change_session_id;
        ...
      } else {
        # login FAILED
        ...
      }
    </pre> </dd> 
<dt>change_session_expires $expires</dt> 
<dd>You can change the session expiration time for this session;  <pre>    $c-&gt;change_session_expires( 4000 );
    </pre> <p>Note that this only works to set the session longer than the config setting.</p> </dd>
</dl> <h2>INTERNAL METHODS</h2>
<dl> 
<dt>setup</dt> 
<dd>This method is extended to also make calls to &quot;check_session_plugin_requirements&quot; and &quot;setup_session&quot;.</dd> 
<dt>check_session_plugin_requirements</dt> 
<dd>This method ensures that a State and a Store plugin are also in use by the application.</dd> 
<dt>setup_session</dt> 
<dd>This method populates &quot;$c-&gt;config('Plugin::Session')&quot; with the default values listed in &quot;CONFIGURATION&quot;.</dd> 
<dt>prepare_action</dt> 
<dd>This method is extended. <p>Its only effect is if the (off by default) &quot;flash_to_stash&quot; configuration parameter is on - then it will copy the contents of the flash to the stash at prepare time.</p> </dd> 
<dt>finalize_headers</dt> 
<dd>This method is extended and will extend the expiry time before sending the response.</dd> 
<dt>finalize_body</dt> 
<dd>This method is extended and will call finalize_session before the other finalize_body methods run. Here we persist the session data if a session exists.</dd> 
<dt>initialize_session_data</dt> 
<dd>This method will initialize the internal structure of the session, and is called by the &quot;session&quot; method if appropriate.</dd> 
<dt>create_session_id</dt> 
<dd>Creates a new session ID using &quot;generate_session_id&quot; if there is no session ID yet.</dd> 
<dt>validate_session_id SID</dt> 
<dd>Make sure a session ID is of the right format. <p>This currently ensures that the session ID string is any amount of case insensitive hexadecimal characters.</p> </dd> 
<dt>generate_session_id</dt> 
<dd>This method will return a string that can be used as a session ID. It is simply a hexidecimal string of raw bytes from the system entropy source, e.g. <i>/dev/urandom</i>.</dd> 
<dt>session_hash_seed</dt> 
<dd>This method returns raw bytes from the system random source. It is no longer used but exists for legacy code that might override &quot;generate_session_id&quot; but still uses this method.</dd> 
<dt>finalize_session</dt> 
<dd>Clean up the session during &quot;finalize&quot;. <p>This clears the various accessors after saving to the store.</p> </dd> 
<dt>dump_these</dt> 
<dd>See &quot;dump_these&quot; in Catalyst - ammends the session data structure to the list of dumped objects if session ID is defined.</dd> 
<dt>calculate_extended_session_expires</dt> 
 
<dt>calculate_initial_session_expires</dt> 
 
<dt>create_session_id_if_needed</dt> 
 
<dt>delete_session_id</dt> 
 
<dt>extend_session_expires</dt> 
<dd>Note: this is *not* used to give an individual user a longer session. See 'change_session_expires'.</dd> 
<dt>extend_session_id</dt> 
 
<dt>get_session_id</dt> 
 
<dt>reset_session_expires</dt> 
 
<dt>session_is_valid</dt> 
 
<dt>set_session_id</dt> 
 
<dt>initial_session_expires</dt> 

</dl> <h2>USING SESSIONS DURING PREPARE</h2>
<p>The earliest point in time at which you may use the session data is after Catalyst::Plugin::Session's &quot;prepare_action&quot; has finished.</p>
<p>State plugins must set $c-&gt;session ID before &quot;prepare_action&quot;, and during &quot;prepare_action&quot; Catalyst::Plugin::Session will actually load the data from the store.</p>

<pre>    sub prepare_action {
        my $c = shift;
        # don't touch $c-&gt;session yet!
        $c-&gt;NEXT::prepare_action( @_ );
        $c-&gt;session;  # this is OK
        $c-&gt;sessionid; # this is also OK
    }
</pre> <h2>CONFIGURATION</h2>
<pre>    $c-&gt;config('Plugin::Session' =&gt; {
        expires =&gt; 1234,
    });
</pre>
<p>All configuation parameters are provided in a hash reference under the &quot;Plugin::Session&quot; key in the configuration hash.</p>
<dl> 
<dt>expires</dt> 
<dd>The time-to-live of each session, expressed in seconds. Defaults to 7200 (two hours).</dd> 
<dt>expiry_threshold</dt> 
<dd>Only update the session expiry time if it would otherwise expire within this many seconds from now. <p>The purpose of this is to keep the session store from being updated when nothing else in the session is updated.</p> <p>Defaults to 0 (in which case, the expiration will always be updated).</p> </dd> 
<dt>verify_address</dt> 
<dd>When true, &quot;$c-&gt;request-&gt;address&quot; will be checked at prepare time. If it is not the same as the address that initiated the session, the session is deleted. <p>Defaults to false.</p> </dd> 
<dt>verify_user_agent</dt> 
<dd>When true, &quot;$c-&gt;request-&gt;user_agent&quot; will be checked at prepare time. If it is not the same as the user agent that initiated the session, the session is deleted. <p>Defaults to false.</p> </dd> 
<dt>flash_to_stash</dt> 
<dd>This option makes it easier to have actions behave the same whether they were forwarded to or redirected to. On prepare time it copies the contents of &quot;flash&quot; (if any) to the stash.</dd>
</dl> <h2>SPECIAL KEYS</h2>
<p>The hash reference returned by &quot;$c-&gt;session&quot; contains several keys which are automatically set:</p>
<dl> 
<dt>__expires</dt> 
<dd>This key no longer exists. Use &quot;session_expires&quot; instead.</dd> 
<dt>__updated</dt> 
<dd>The last time a session was saved to the store.</dd> 
<dt>__created</dt> 
<dd>The time when the session was first created.</dd> 
<dt>__address</dt> 
<dd>The value of &quot;$c-&gt;request-&gt;address&quot; at the time the session was created. This value is only populated if &quot;verify_address&quot; is true in the configuration.</dd> 
<dt>__user_agent</dt> 
<dd>The value of &quot;$c-&gt;request-&gt;user_agent&quot; at the time the session was created. This value is only populated if &quot;verify_user_agent&quot; is true in the configuration.</dd>
</dl> <h2>CAVEATS</h2> <h3>Round the Robin Proxies</h3>
<p>&quot;verify_address&quot; could make your site inaccessible to users who are behind load balanced proxies. Some ISPs may give a different IP to each request by the same client due to this type of proxying. If addresses are verified these users' sessions cannot persist.</p>
<p>To let these users access your site you can either disable address verification as a whole, or provide a checkbox in the login dialog that tells the server that it's OK for the address of the client to change. When the server sees that this box is checked it should delete the &quot;__address&quot; special key from the session hash when the hash is first created.</p> <h3>Race Conditions</h3>
<p>In this day and age where cleaning detergents and Dutch football (not the American kind) teams roam the plains in great numbers, requests may happen simultaneously. This means that there is some risk of session data being overwritten, like this:</p>
<dl> 
<dt>1.</dt> 
<dd>request a starts, request b starts, with the same session ID</dd> 
<dt>2.</dt> 
<dd>session data is loaded in request a</dd> 
<dt>3.</dt> 
<dd>session data is loaded in request b</dd> 
<dt>4.</dt> 
<dd>session data is changed in request a</dd> 
<dt>5.</dt> 
<dd>request a finishes, session data is updated and written to store</dd> 
<dt>6.</dt> 
<dd>request b finishes, session data is updated and written to store, overwriting changes by request a</dd>
</dl>
<p>For applications where any given user's session is only making one request at a time this plugin should be safe enough.</p> <h2>AUTHORS</h2>
<p>Andy Grundman</p>
<p>Christian Hansen</p>
<p>Yuval Kogman, &quot;nothingmuch@woobling.org&quot;</p>
<p>Sebastian Riedel</p>
<p>Tomas Doran (t0m) &quot;bobtfish@bobtfish.net&quot; (current maintainer)</p>
<p>Sergio Salvi</p>
<p>kmx &quot;kmx@volny.cz&quot;</p>
<p>Florian Ragwitz (rafl) &quot;rafl@debian.org&quot;</p>
<p>Kent Fredric (kentnl)</p>
<p>And countless other contributers from #catalyst. Thanks guys!</p> <h2>Contributors</h2>
<p>Devin Austin (dhoss) &lt;dhoss@cpan.org&gt;</p>
<p>Robert Rothenberg &lt;rrwo@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<pre>    Copyright (c) 2005 the aforementioned authors. All rights
    reserved. This program is free software; you can redistribute
    it and/or modify it under the same terms as Perl itself.
</pre>

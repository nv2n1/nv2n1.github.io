---
title: "WebService::ILS::OverDrive::Patron(3)"
name: "webservice-ils-overdrive-patron"
section: "3"
letter: "w"
url: "/docs/linux/man/3-webservice-ils-overdrive-patron/"
description: "WebService::ILS::OverDrive::Patron – WebService::ILS module for OverDrive circulation services"
---

<p>WebService::ILS::OverDrive::Patron – WebService::ILS module for OverDrive circulation services</p> <h2>SYNOPSIS</h2>
<pre><code>    use WebService::ILS::OverDrive::Patron;</code></pre><h2>DESCRIPTION</h2>
<p>These services require individual user credentials. See &quot;WebService::ILS INDIVIDUAL USER AUTHENTICATION AND METHODS&quot;</p>
<p>See WebService::ILS::OverDrive</p> <h2>CONSTRUCTOR</h2> <h3>new (%params_hash or $params_hashref)</h3>
<p><i>Additional constructor params:</i></p>
<dl> 
<dt>&quot;auth_token&quot; =&gt; auth token as previously obtained</dt> 

</dl> <h2>INDIVIDUAL USER AUTHENTICATION METHODS</h2> <h3>auth_by_user_id ($user_id, $password, $website_id, $authorization_name)</h3>
<p>&quot;website_id&quot; and &quot;authorization_name&quot; (domain) are provided by OverDrive</p>
<p><i>Returns (access_token, access_token_type) or access_token</i></p> <h3>Authentication at OverDrive - Granted or &quot;3-Legged&quot; Authorization</h3>
<p>With OverDrive there's an extra step - an auth code is returned to the redirect back handler that needs to make an API call to convert it into a auth token.</p>
<p>An example:</p>

<pre>    my $overdrive = WebService::ILS::OverDrive::Patron({
        client_id =&gt; $client_id,
        client_secret =&gt; $client_secret,
        library_id =&gt; $library_id,
    });
    my $redirect_url = $overdrive-&gt;auth_url(&quot;http://myapp.com/overdrive-auth&quot;);
    $response-&gt;redirect($redirect_url);
    ...
    /overdrive-auth handler:
    my $auth_code = $req-&gt;param( $overdrive-&gt;auth_code_param_name )
        or some_error_handling(), return;
    # my $state = $req-&gt;param( $overdrive-&gt;state_token_param_name )...
    local $@;
    eval { $overdrive-&gt;auth_by_code( $auth_code ) };
    if ($@) { some_error_handling(); return; }
    $session{overdrive_access_token} = $access_token;
    $session{overdrive_access_token_type} = $access_token_type;
    $session{overdrive_auth_token} = $auth_token;
    ...
    Somewhere else in your app:
    my $ils = WebService::ILS::Provider({
        client_id =&gt; $client_id,
        client_secret =&gt; $client_secret,
        access_token =&gt; $session{overdrive_access_token},
        access_token_type =&gt; $session{overdrive_access_token_type},
        auth_token = $session{overdrive_auth_token}
    });
    my $checkouts = $overdrive-&gt;checkouts;
</pre> <h3>auth_url ($redirect_uri, $state_token)</h3>
<p><i>Input params:</i></p>
<dl> 
<dt>&quot;redirect_uri&quot; =&gt; return url which will handle redirect back after auth</dt> 
 
<dt>&quot;state_token&quot; =&gt; a token that is returned back unchanged;</dt> 
<dd>for additional security; not required</dd>
</dl> <h3>auth_code_param_name ()</h3> <h3>state_token_param_name ()</h3> <h3>auth_by_code ($provider_code, $redirect_uri)</h3>
<p><i>Returns (access_token, access_token_type, auth_token) or access_token</i></p> <h3>auth_by_token ($provider_token)</h3>
<p><i>Returns (access_token, access_token_type, auth_token) or access_token</i></p> <h2>CIRCULATION METHOD SPECIFICS</h2>
<p>Differences to general WebService::ILS interface</p> <h3>place_hold ($item_id, $notification_email_address, $auto_checkout)</h3>
<p>$notification_email_address and $auto_checkout are optional. $auto_checkout defaults to false.</p>
<p><i>Returns holds item record</i></p>
<p>It is preferred that the $notification_email_address is specified.</p>
<p>If $auto_checkout is set to true, the item will be checked out as soon as it becomes available.</p> <h3>checkouts ()</h3>
<p>For formats see &quot;checkout_formats()&quot; below</p> <h3>checkout ($item_id, $format, $allow_multiple_format_checkouts)</h3>
<p>$format and $allow_multiple_format_checkouts are optional. $allow_multiple_format_checkouts defaults to false.</p>
<p><i>Returns checkout item record</i></p>
<p>An item can be available in multiple formats. Checkout is complete only when the format is specified.</p>
<p>Checkout can be actioned without format being specified. In that case an early return can be actioned. To complete checkout format must be locked later (see <b>lock_format()</b> below). That would be the case with <b>place_hold()</b> with $auto_checkout set to true. Once format is locked, an early return is not possible.</p>
<p>If $allow_multiple_format_checkouts flag is set to true, multiple formats of the same item can be acioned. If it is false (default) and the item was already checked out, the checked out item record will be returned regardless of the format.</p>
<p>Checkout record will have an extra field &quot;format&quot; if format is locked in.</p> <h3>checkout_formats ($item_id)</h3>
<p><i>Returns a hashref of available title formats and immediate availability</i></p>

<pre>  { format =&gt; available, ... }
</pre>
<p>If format is not immediately available it must be locked first</p> <h3>lock_format ($item_id, $format)</h3>
<p><i>Returns locked format (should be the same as the input value)</i></p> <h3>checkout_download_url ($item_id, $format, $error_url, $success_url)</h3>
<p><i>Returns OverDrive download url</i></p>
<p>Checked out items must be downloaded by users on the OverDrive site. This method returns the url where the user should be sent to (redirected). Once the download is complete, user will be redirected back to $error_url in case of an error, otherwise to optional $success_url if specified.</p>
<p>See &lt;https://developer.overdrive.com/apis/download&gt;</p> <h2>NATIVE METHODS</h2> <h3>native_patron ()</h3>
<p>See &lt;https://developer.overdrive.com/apis/patron-information&gt;</p> <h3>native_holds ()</h3> <h3>native_place_hold ($item_id, $notification_email_address, $auto_checkout)</h3>
<p>See &lt;https://developer.overdrive.com/apis/holds&gt;</p> <h3>native_checkouts ()</h3> <h3>native_checkout_info ($item_id)</h3> <h3>native_checkout ($item_id, $format, $allow_multiple_format_checkouts)</h3> <h3>native_checkout_formats ($item_id)</h3> <h3>native_lock_format ($item_id, $format)</h3>
<p>See &lt;https://developer.overdrive.com/apis/checkouts&gt;</p> <h2>LICENSE</h2>
<p>Copyright (C) Catalyst IT NZ Ltd Copyright (C) Bywater Solutions</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Srdjan JankoviX &lt;srdjan@catalyst.net.nz&gt;</p>

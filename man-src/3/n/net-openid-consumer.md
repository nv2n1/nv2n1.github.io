---
title: "Net::OpenID::Consumer(3)"
name: "net-openid-consumer"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-openid-consumer/"
description: "Net::OpenID::Consumer – Library for consumers of OpenID identities"
---

<p>Net::OpenID::Consumer – Library for consumers of OpenID identities</p> <h2>VERSION</h2>
<p>version 1.18</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::OpenID::Consumer;
  my $csr = Net::OpenID::Consumer-&gt;new(
    ua    =&gt; LWPx::ParanoidAgent-&gt;new,
    cache =&gt; Cache::File-&gt;new( cache_root =&gt; '/tmp/mycache' ),
    args  =&gt; $cgi,
    consumer_secret =&gt; ...,
    required_root =&gt; "http://site.example.com/",
    assoc_options =&gt; [
      max_encrypt =&gt; 1,
      session_no_encrypt_https =&gt; 1,
    ],
  );
  # Say a user enters "bradfitz.com" as his/her identity.  The first
  # step is to perform discovery, i.e., fetch that page, parse it,
  # find out the actual identity provider and other useful information,
  # which gets encapsulated in a Net::OpenID::ClaimedIdentity object:
  my $claimed_identity = $csr-&gt;claimed_identity("bradfitz.com");
  unless ($claimed_identity) {
    die "not actually an openid?  " . $csr-&gt;err;
  }
  # We can then launch the actual authentication of this identity.
  # The first step is to redirect the user to the appropriate URL at
  # the identity provider.  This URL is constructed as follows:
  #
  my $check_url = $claimed_identity-&gt;check_url(
    return_to  =&gt; "http://example.com/openid-check.app?yourarg=val",
    trust_root =&gt; "http://example.com/",
    # to do a "checkid_setup mode" request, in which the user can
    # interact with the provider, e.g., so that the user can sign in
    # there if s/he has not done so already, you will need this,
    delayed_return =&gt; 1
    # otherwise, this will be a "check_immediate mode" request, the
    # provider will have to immediately return some kind of answer
    # without interaction
  );
  # Once you redirect the user to $check_url, the provider should
  # eventually redirect back, at which point you need some kind of
  # handler at openid-check.app to deal with that response.
  # You can either use the callback-based API (recommended)...
  #
  $csr-&gt;handle_server_response(
      not_openid =&gt; sub {
          die "Not an OpenID message";
      },
      setup_needed =&gt; sub {
          if ($csr-&gt;message-&gt;protocol_version &gt;= 2) {
              # (OpenID 2) retry request in checkid_setup mode (above)
          }
          else {
              # (OpenID 1) redirect user to $csr-&gt;user_setup_url
          }
      },
      cancelled =&gt; sub {
          # User hit cancel; restore application state prior to check_url
      },
      verified =&gt; sub {
          my ($vident) = @_;
          my $verified_url = $vident-&gt;url;
          print "You are $verified_url !";
      },
      error =&gt; sub {
          my ($errcode,$errtext) = @_;
          die("Error validating identity: $errcode: $errcode");
      },
  );
  # ... or handle the various cases yourself
  #
  unless ($csr-&gt;is_server_response) {
      die "Not an OpenID message";
  } elsif ($csr-&gt;setup_needed) {
       # (OpenID 2) retry request in checkid_setup mode
       # (OpenID 1) redirect/link/popup user to $csr-&gt;user_setup_url
  } elsif ($csr-&gt;user_cancel) {
       # User hit cancel; restore application state prior to check_url
  } elsif (my $vident = $csr-&gt;verified_identity) {
       my $verified_url = $vident-&gt;url;
       print "You are $verified_url !";
  } else {
       die "Error validating identity: " . $csr-&gt;err;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is the Perl API for (the consumer half of) OpenID, a distributed identity system based on proving you own a URL, which is then your identity. More information is available at:</p>

<pre>  http://openid.net/
</pre> <h2>CONSTRUCTOR</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre> my $csr = Net::OpenID::Consumer-&gt;new( %options );
    </pre> <p>The following option names are recognized: &quot;ua&quot;, &quot;cache&quot;, &quot;args&quot;, &quot;consumer_secret&quot;, &quot;minimum_version&quot;, &quot;required_root&quot;, &quot;assoc_options&quot;, and &quot;nonce_options&quot; in the constructor. In each case the option value is treated exactly as the argument to the corresponding method described below under Configuration.</p> </dd>
</dl> <h2>METHODS</h2> <h3>State</h3>
<dl> 
<dt>$csr-&gt;<b>message</b>($key)</dt> 
<dd>Returns the value for the given key/field from the OpenID protocol message contained in the request URL parameters (i.e., the value for the URL parameter &quot;openid.$key&quot;). This can only be used to obtain core OpenID fields not extension fields. <p>Calling this method without a $key argument returns a Net::OpenID::IndirectMessage object representing the protocol message, at which point the various object methods are available, including</p>  <pre> $csr-&gt;message-&gt;protocol_version
 $csr-&gt;message-&gt;has_ext
 $csr-&gt;message-&gt;get_ext
    </pre> <p>Returns undef in either case if no URL parameters have been supplied (i.e., because <b>args</b>() has not been initialized) or if the request is not an actual OpenID message.</p> </dd> 
<dt>$csr-&gt;<b>err</b></dt> 
<dd>Returns the last error, in form &quot;errcode: errtext&quot;, as set by the various handlers below.</dd> 
<dt>$csr-&gt;<b>errcode</b></dt> 
<dd>Returns the last error code. See Error Codes below.</dd> 
<dt>$csr-&gt;<b>errtext</b></dt> 
<dd>Returns the last error text.</dd> 
<dt>$csr-&gt;<b>json_err</b></dt> 
<dd>Returns the last error code/text in JSON format.</dd>
</dl> <h3>Configuration</h3>
<dl> 
<dt>$csr-&gt;<b>ua</b>($user_agent)</dt> 
 
<dt>$csr-&gt;<b>ua</b></dt> 
<dd>Getter/setter for the LWP::UserAgent (or subclass) instance which will be used when direct HTTP requests to a provider are needed. It's highly recommended that you use LWPx::ParanoidAgent, or at least read its documentation so you're aware of why you should care.</dd> 
<dt>$csr-&gt;<b>cache</b>($cache)</dt> 
 
<dt>$csr-&gt;<b>cache</b></dt> 
<dd>Getter/setter for the cache instance which is used for storing fetched HTML or XRDS pages, keys for associations with identity providers, and received response_nonce values from positive provider assertions. <p>The $cache object can be anything that has a -&gt;get($key) and -&gt;set($key,$value[,$expire]) methods. See URI::Fetch for more information. This cache object is passed to URI::Fetch directly.</p> <p>Setting a cache instance is not absolutely required, But without it, provider associations will not be possible and the same pages may be fetched multiple times during discovery. <b>It will also not be possible to check for repetition of the</b> <b>response_nonce, which may then leave you open to replay attacks.</b></p> </dd> 
<dt>$csr-&gt;<b>consumer_secret</b>($scalar)</dt> 
 
<dt>$csr-&gt;<b>consumer_secret</b>($code)</dt> 
<dd> <pre> $code = $csr-&gt;B&lt;consumer_secret&gt;; ($secret) = $code-&gt;($time);
    </pre> <p>The consumer secret is used to generate self-signed nonces for the return_to URL, to prevent spoofing.</p> <p>In the simplest (and least secure) form, you configure a static secret value with a scalar. If you use this method and change the scalar value, any outstanding requests from the last 30 seconds or so will fail.</p> <p>You may also supply a subref that takes one argument, <i></i><i>$time</i><i></i>, a unix timestamp and returns a secret.</p> <p>Your secret may not exceed 255 characters.</p> <p>For the best protection against replays and login cross-site request forgery, consumer_secret should additionally depend on something known to be specific to the client browser instance and not visible to an attacker. If &quot;SSH_SESSION_ID&quot; is available, you should use that. Otherwise you'll need to set a (Secure) cookie on the (HTTPS) page where the signin form appears in order to establish a pre-login session, then make sure to change this cookie upon successful login.</p> </dd> 
<dt>$csr-&gt;<b>minimum_version</b>(2)</dt> 
 
<dt>$csr-&gt;<b>minimum_version</b></dt> 
<dd>Get or set the minimum OpenID protocol version supported. Currently the only useful value you can set here is 2, which will cause 1.1 identifiers to fail discovery with the error &quot;protocol_version_incorrect&quot; and responses from version 1 providers to not be recognized. <p>In most cases you'll want to allow both 1.1 and 2.0 identifiers, which is the default. If you want, you can set this property to 1 to make this behavior explicit.</p> </dd> 
<dt>$csr-&gt;<b>args</b>($ref)</dt> 
 
<dt>$csr-&gt;<b>args</b>($param)</dt> 
 
<dt>$csr-&gt;<b>args</b></dt> 
<dd>Can be used in 1 of 3 ways:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>Set the object from which URL parameter names and values are to be retrieved:  <pre> $csr-&gt;args( $reference )
    </pre> <p>where $reference is either an unblessed &quot;HASH&quot; ref, a &quot;CODE&quot; ref, or some kind of &quot;request object&quot; — the latter being either a CGI, Apache, Apache::Request, Apache2::Request, or Plack::Request object.</p> <p>If you pass in a &quot;CODE&quot; ref, it must,</p> </dd>
</dl> <ul> <li>given a single parameter name argument, return the corresponding parameter value, <i>and</i>,</li> <li>given no arguments at all, return the full list of parameter names from the request.</li>
</ul> <p>If you pass in an Apache (mod_perl 1.x interface) object and this is a POST request, you must <i>not</i> have already called &quot;$r-&gt;content&quot; as this routine will be making said call itself in order to extract the request parameters.</p> <dl> 
<dt>2.</dt> 
<dd>Get a parameter value:  <pre> my $foo = $csr-&gt;args(&quot;foo&quot;);
    </pre> <p>When given an unblessed scalar, it retrieves the value. It croaks if you haven't defined a way to get at the parameters.</p> <p>Most callers should instead use the &quot;message&quot; method above, which abstracts away the need to understand OpenID's message serialization.</p> </dd> 
<dt>3.</dt> 
<dd>Get the parameter getter:  <pre> my $code = $csr-&gt;args;
    </pre> <p>this being a subref that takes a parameter name and returns the corresponding value.</p> <p>Most callers should instead use the &quot;message&quot; method above with no arguments, which returns an object from which extension attributes can be obtained by their documented namespace URI.</p> </dd>
</dl> 
<dl> 
<dt>$csr-&gt;<b>required_root</b>($url_prefix)</dt> 
 
<dt>$csr-&gt;<b>required_root</b></dt> 
<dd>Gets or sets the string prefix that, if nonempty, all return_to URLs must start with. Messages with return_to URLS that don't match will be considered invalid (spoofed from another site).</dd> 
<dt>$csr-&gt;<b>assoc_options</b>(...)</dt> 
 
<dt>$csr-&gt;<b>assoc_options</b></dt> 
<dd>Get or sets the hash of parameters that determine how associations with identity providers will be made. Available options include:</dd>
</dl> <dl> 
<dt>&quot;assoc_type&quot;</dt> 
<dd>Association type, (default 'HMAC-SHA1')</dd> 
<dt>&quot;session_type&quot;</dt> 
<dd>Association session type, (default 'DH-SHA1')</dd> 
<dt>&quot;max_encrypt&quot;</dt> 
<dd>(boolean) Use best encryption available for protocol version for both session type and association type. This overrides &quot;session_type&quot; and &quot;assoc_type&quot;</dd> 
<dt>&quot;session_no_encrypt_https&quot;</dt> 
<dd>(boolean) Use an unencrypted session type if the ID provider URL scheme is &quot;https:&quot;. This overrides &quot;max_encrypt&quot; if both are set.</dd> 
<dt>&quot;allow_eavesdropping&quot;</dt> 
<dd>(boolean) Because it is generally a bad idea, we abort associations where an unencrypted session over a non-SSL connection is called for. However the OpenID 1.1 specification technically allows this, so if that is what you really want, set this flag true. Ignored under protocol version 2.</dd>
</dl> 
<dl> 
<dt>$csr-&gt;<b>nonce_options</b>(...)</dt> 
 
<dt>$csr-&gt;<b>nonce_options</b></dt> 
<dd>Gets or sets the hash of options for how response_nonce should be checked. <p>In OpenID 2.0, response_nonce is sent by the identity provider as part of a positive identity assertion in order to help prevent replay attacks. In the check_authentication phase, the provider is also required to not authenticate the same response_nonce twice.</p> <p>The relying party is strongly encouraged but not required to reject multiple occurrences of a nonce (which can matter if associations are in use and there is no check_authentication phase). Relying party may also choose to reject a nonce on the basis of the timestamp being out of an acceptable range.</p> <p>Available options include:</p> </dd>
</dl> <dl> 
<dt>&quot;nocheck&quot;</dt> 
<dd>(boolean) Skip response_nonce checking entirely. This overrides all other nonce_options. <p>&quot;nocheck&quot; is implied and is the only possibility if $csr-&gt;<b>cache</b> is unset.</p> </dd> 
<dt>&quot;lifetime&quot;</dt> 
<dd>(integer) Cache entries for nonces will expire after this many seconds. <p>Defaults to the value of &quot;window&quot;, below.</p> <p>If &quot;lifetime&quot; is zero or negative, expiration times will not be set at all; entries will expire as per the default behavior for your cache (or you will need to purge them via some separate process).</p> <p>If your cache implementation ignores the third argument on $entry-&gt;<b>set</b>() calls (see Cache::Entry), then this option has no effect beyond serving as a default for &quot;window&quot;.</p> </dd> 
<dt>&quot;ignoretime&quot;</dt> 
<dd>(boolean) Do not do any checking of timestamps, i.e., only test whether nonce is in the cache. This overrides all other nonce options except for &quot;lifetime&quot; and &quot;nocheck&quot;</dd> 
<dt>&quot;skew&quot;</dt> 
<dd>(integer) Number of seconds that a provider clock can be ahead of ours before we deem it to be misconfigured. <p>Default skew is 300 (5 minutes) or &quot;window/2&quot;, if &quot;window&quot; is specified and &quot;window/2&quot; is smaller.</p> <p>(&quot;skew&quot; is treated as 0 if set negative, but don't do that).</p> <p>Misconfiguration of the provider clock means its timestamps are not reliable, which then means there is no way to know whether or not the nonce could have been sent before the start of the cache window, which nullifies any obligation to detect all multiply sent nonces. Conversely, if proper configuration can be assumed, then the timestamp value minus &quot;skew&quot; will be the earliest possible time that we could have received a previous instance of this response_nonce, and if the cache is reliable about holding entries from that time forward, then (and only then) can one be certain that an uncached nonce instance is indeed the first.</p> </dd> 
<dt>&quot;start&quot;</dt> 
<dd>(integer) Reject nonces where <i>timestamp</i> minus &quot;skew&quot; is earlier than &quot;start&quot; (absolute seconds; default is zero a.k.a. midnight 1/1/1970 UTC) <p>If you know the start time of your HTTP server (or your cache server, if that is separate — or the maximum of the start times if you have multiple cache servers), you should use this option to declare that.</p> </dd> 
<dt>&quot;window&quot;</dt> 
<dd>(integer) Reject nonces where <i>timestamp</i> minus &quot;skew&quot; is more than &quot;window&quot; seconds ago. Zero or negative values of &quot;window&quot; are treated as infinite (i.e., allow everything). <p>If &quot;lifetime&quot; is specified, &quot;window&quot; defaults to that. If &quot;lifetime&quot; is not specified, &quot;window&quot; defaults to 1800 (30 minutes), adjusted upwards if &quot;skew&quot; is specified and larger than the default skew.</p> <p>On general principles, &quot;window&quot; should be a maximal expected propagation delay plus twice the &quot;skew&quot;.</p> <p>Values between 0 and &quot;skew&quot; (causing all nonces to be rejected) and values greater than &quot;lifetime&quot; (cache may fail to keep all nonces that are still within the window) are <i>not</i> recommended.</p> </dd> 
<dt>&quot;timecop&quot;</dt> 
<dd>(boolean) Reject nonces from The Future (i.e., timestamped more than &quot;skew&quot; seconds from now). <p>Note that rejecting future nonces is not required. Nor does it protect from anything since an attacker can retry the message once it has expired from the cache but is still within the time interval where we would not yet <i>expect</i> that it could expire — this being the essential problem with future nonces. It may, however, be useful to have warnings about misconfigured provider clocks — and hence about this insecurity — at the cost of impairing interoperability (since this rejects messages that are otherwise allowed by the protocol), hence this option.</p> </dd>
</dl> <p>In most cases it will be enough to either set &quot;nocheck&quot; to dispense with response_nonce checking entirely because some other (better) method of preventing replay attacks (see <b>consumer_secret</b>) has been implemented, or use &quot;lifetime&quot; to declare/set the lifetime of cache entries for nonces whether because the default lifetime is unsatisfactory or because the cache implementation is incapable of setting individual expiration times. All other options should default reasonably in these cases.</p>
<p>In order for the nonce check to be as reliable/secure as possible (i.e., that it block all instances of duplicate nonces from properly configured providers as defined by &quot;skew&quot;, which is the best we can do), &quot;start&quot; must be no earlier than the cache start time and the cache must be guaranteed to hold nonce entries for at least &quot;window&quot; seconds (though, to be sure, if you can tolerate being vulnerable for the first &quot;window&quot; seconds of a server run, then you do not need to set &quot;start&quot;).</p> <h3>Performing Discovery</h3>
<dl> 
<dt>$csr-&gt;<b>claimed_identity</b>($url)</dt> 
<dd>Given a user-entered $url (which could be missing http://, or have extra whitespace, etc), converts it to canonical form, performs partial discovery to confirm that at least one provider endpoint exists, and returns a Net::OpenID::ClaimedIdentity object, or, on failure of any of the above, returns undef and sets last error ($csr-&gt;<b>err</b>). <p>Note that the identity returned is <i>not</i> verified yet. It's only who the user claims they are, but they could be lying.</p> <p>If this method returns undef, an error code will be set. See Error Codes below.</p> </dd>
</dl> <h3>Handling Provider Responses</h3>
<p>The following routines are for handling a redirected provider response and assume that, among other things, $csr-&gt;<b>args</b> has been properly populated with the URL parameters.</p>
<dl> 
<dt>$csr-&gt;<b>handle_server_response</b>( %callbacks );</dt> 
<dd>When a request comes in that contains a response from an OpenID provider, figure out what it means and dispatch to an appropriate callback to handle the request. This is the callback-based alternative to explicitly calling the methods below in the correct sequence, and is recommended unless you need to do something strange. <p>Anything you return from the selected callback function will be returned by this method verbatim. This is useful if the caller needs to return something different in each case.</p> <p>The available callbacks are:</p> </dd>
</dl> <dl> 
<dt>&quot;not_openid&quot;</dt> 
<dd>the request isn't an OpenID response after all.</dd> 
<dt>&quot;setup_needed&quot;</dt> 
<dd>a checkid_immediate mode request was rejected, indicating that the provider requires user interaction.</dd> 
<dt>&quot;cancelled&quot;</dt> 
<dd>the user cancelled the authentication request from the provider's UI.</dd> 
<dt>&quot;verified ($verified_identity)&quot;</dt> 
<dd>the user's identity has been successfully verified. A Net::OpenID::VerifiedIdentity object is passed in.</dd> 
<dt>&quot;error ($errcode, $errmsg)&quot;</dt> 
<dd>an error has occurred. An error code and message are provided. See Error Codes below for the meanings of the codes.</dd>
</dl> <p>For the sake of legacy code we also allow</p>
<dl> 
<dt>&quot;setup_required ($setup_url)&quot;</dt> 
<dd><b>[DEPRECATED]</b> a checkid_immediate mode request was rejected <i>and</i> $setup_url was provided. <p>Clients using this callback should be updated to use <b>setup_needed</b> at the earliest opportunity. Here $setup_url is the same as returned by $csr-&gt;<b>user_setup_url</b>.</p> </dd>
</dl> 
<dl> 
<dt>$csr-&gt;<b>is_server_response</b></dt> 
<dd>Returns true if a set of URL parameters has been supplied (via $csr-&gt;<b>args</b>) and constitutes an actual OpenID protocol message.</dd> 
<dt>$csr-&gt;<b>setup_needed</b></dt> 
<dd>Returns true if a checkid_immediate request failed because the provider requires user interaction. The correct action to take at this point depends on the OpenID protocol version <p>(Version 1) Redirect to or otherwise make available a link to $csr-&gt;&quot;user_setup_url&quot;.</p> <p>(Version 2) Retry the request in checkid_setup mode; the provider will then issue redirects as needed.</p> </dd>
</dl> 
<p><b>N.B.</b>: While some providers have been known to supply the &quot;user_setup_url&quot; parameter in Version 2 &quot;setup_needed&quot; responses, you <i>cannot</i> rely on this, and, moreover, since the OpenID 2.0 specification has nothing to say about the meaning of such a parameter, you cannot rely on it meaning anything in particular even if it is supplied.</p> 
<dl> 
<dt>$csr-&gt;<b>user_setup_url</b>( [ %opts ] )</dt> 
<dd>(Version 1 only) Returns the URL the user must return to in order to login, setup trust, or do whatever the identity provider needs them to do in order to make the identity assertion which they previously initiated by entering their claimed identity URL.</dd>
</dl> 
<p><b>N.B.</b>: Checking whether &quot;user_setup_url&quot; is set in order to determine whether a checkid_immediate request failed is DEPRECATED and will fail under OpenID 2.0. Use &quot;setup_needed()&quot; instead.</p> <p>The base URL that this function returns can be modified by using the following options in %opts:</p>
<dl> 
<dt>&quot;post_grant&quot;</dt> 
<dd>What you're asking the identity provider to do with the user after they setup trust. Can be either &quot;return&quot; or &quot;close&quot; to return the user back to the return_to URL, or close the browser window with JavaScript. If you don't specify, the behavior is undefined (probably the user gets a dead-end page with a link back to the return_to URL). In any case, the identity provider can do whatever it wants, so don't depend on this.</dd>
</dl> 
<dl> 
<dt>$csr-&gt;<b>user_cancel</b></dt> 
<dd>Returns true if the user declined to share their identity, false otherwise. (This function is literally one line: returns true if &quot;openid.mode&quot; eq &quot;cancel&quot;) <p>It's then your job to restore your app to where it was prior to redirecting them off to the user_setup_url, using the other query parameters that you'd sent along in your return_to URL.</p> </dd> 
<dt>$csr-&gt;<b>verified_identity</b>( [ %opts ] )</dt> 
<dd>Returns a Net::OpenID::VerifiedIdentity object, or returns undef and sets last error ($csr-&gt;<b>err</b>). Verification includes double-checking the reported identity URL declares the identity provider, verifying the signature, etc. <p>The options in %opts may contain:</p> </dd>
</dl> <dl> 
<dt>&quot;required_root&quot;</dt> 
<dd>Sets the required_root just for this request. Values returns to its previous value afterwards.</dd>
</dl> <p>If this method returns undef, an error code will be set. See Error Codes below.</p> <h2>ERROR CODES</h2>
<p>This is the complete list of error codes that can be set. Errors marked with (C) are set by <b>claimed_identity</b>. Other errors occur during handling of provider responses and can be set by <b>args</b> (A), <b>verified_identity</b> (V), and <b>user_setup_url</b> (S), all of which can show up in the &quot;error&quot; callback for <b>handle_server_response</b>.</p> <dl> 
<dt>&quot;provider_error&quot;</dt> 
<dd>(A) The protocol message is a (2.0) error mode (i.e., &quot;openid.mode = 'error'&quot;) message, typically used for provider-specific error responses. Use $csr-&gt;<b>message</b> to get at the &quot;contact&quot; and &quot;reference&quot; fields.</dd> 
<dt>&quot;empty_url&quot;</dt> 
<dd>(C) Tried to do discovery on an empty or all-whitespace string.</dd> 
<dt>&quot;bogus_url&quot;</dt> 
<dd>(C) Tried to do discovery on a non-http:/https: URL.</dd> 
<dt>&quot;protocol_version_incorrect&quot;</dt> 
<dd>(C) None of the ID providers found support even the minimum protocol version ($csr-&gt;<b>minimum_version</b>)</dd> 
<dt>&quot;no_identity_server&quot;</dt> 
<dd>(CV) Tried to do discovery on a URL that does not seem to have any providers at all.</dd> 
<dt>&quot;bad_mode&quot;</dt> 
<dd>(SV) The &quot;openid.mode&quot; was expected to be &quot;id_res&quot; (positive assertion or, in version 1, checkid_immediate failed).</dd> 
<dt>&quot;no_identity&quot;</dt> 
<dd>(V) The &quot;openid.identity&quot; parameter is missing.</dd> 
<dt>&quot;no_sig&quot;</dt> 
<dd>(V) The &quot;openid.sig&quot; parameter is missing.</dd> 
<dt>&quot;no_return_to&quot;</dt> 
<dd>(V) The &quot;openid.return_to&quot; parameter is missing</dd> 
<dt>&quot;bogus_return_to&quot;</dt> 
<dd>(V) The &quot;return_to&quot; URL does not match $csr-&gt;<b>required_root</b></dd> 
<dt>&quot;nonce_missing&quot;</dt> 
<dd>(V) The &quot;openid.response_nonce&quot; parameter is missing.</dd> 
<dt>&quot;nonce_reused&quot;</dt> 
<dd>(V) A previous assertion from this provider used this response_nonce already. Someone may be attempting a replay attack.</dd> 
<dt>&quot;nonce_format&quot;</dt> 
<dd>(V) Either the response_nonce timestamp was not in the correct format (e.g., tried to have fractional seconds or not UTC) or one of the components was out of range (e.g., month = 13).</dd> 
<dt>&quot;nonce_future&quot;</dt> 
<dd>(V) &quot;timecop&quot; was set and we got a response_nonce that was more than &quot;skew&quot; seconds into the future.</dd> 
<dt>&quot;nonce_stale&quot;</dt> 
<dd>(V) We got a response_nonce that was either prior to the start time or more than window seconds ago.</dd> 
<dt>&quot;time_expired&quot;</dt> 
<dd>(V) The return_to signature time (&quot;oic.time&quot;) is from too long ago.</dd> 
<dt>&quot;time_in_future&quot;</dt> 
<dd>(V) The return_to signature time (&quot;oic.time&quot;) is too far into the future.</dd> 
<dt>&quot;time_bad_sig&quot;</dt> 
<dd>(V) The HMAC of the return_to signature (&quot;oic.time&quot;) is not what it should be.</dd> 
<dt>&quot;server_not_allowed&quot;</dt> 
<dd>(V) None of the provider endpoints found for the given ID match the server specified by the &quot;openid.op_endpoint&quot; parameter (OpenID 2 only).</dd> 
<dt>&quot;unexpected_url_redirect&quot;</dt> 
<dd>(V) Discovery for the given ID ended up at the wrong place</dd> 
<dt>&quot;bogus_delegation&quot;</dt> 
<dd>(V) Asserted identity (&quot;openid.identity&quot;) does not match claimed_id or local_id/delegate.</dd> 
<dt>&quot;unsigned_field&quot;</dt> 
<dd>(V) In OpenID 2.0, &quot;openid.op_endpoint&quot;, &quot;openid.return_to&quot;, &quot;openid.response_nonce&quot;, and &quot;openid.assoc_handle&quot; must always be signed, while &quot;openid.claimed_id&quot; and &quot;openid.identity&quot; must be signed if present.</dd> 
<dt>&quot;expired_association&quot;</dt> 
<dd>(V) &quot;openid.assoc_handle&quot; is for an association that has expired.</dd> 
<dt>&quot;signature_mismatch&quot;</dt> 
<dd>(V) An attempt to confirm the positive assertion using the association given by &quot;openid.assoc_handle&quot; failed; the signature is not what it should be.</dd> 
<dt>&quot;naive_verify_failed_network&quot;</dt> 
<dd>(V) An attempt to confirm the positive assertion via direct contact (check_authentication) with the provider failed with no response or a bad status code (!= 200).</dd> 
<dt>&quot;naive_verify_failed_return&quot;</dt> 
<dd>(V) An attempt to confirm a positive assertion via direct contact (check_authentication) received an explicitly negative response (&quot;openid.is_valid = FALSE&quot;).</dd>
</dl>  <h2>PROTOCOL VARIANCES</h2>
<p>XRI-based identities are not supported.</p>
<p>Meanwhile, here are answers to the security profile questions from section 15.6 of the OpenID 2.0 specification &lt;http://openid.net/specs/openid-authentication-2_0.html#anchor47&gt; that are relevant to the Consumer/Relying-Party:</p>
<dl> 
<dt>1.</dt> 
<dd><i>Are wildcards allowed in realms?</i> <b>Yes.</b></dd> 
<dt>2.</dt> 
<dd>N/A.</dd> 
<dt>3.</dt> 
<dd><i>Types of claimed identifiers accepted.</i> <b>HTTP or HTTPS</b></dd> 
<dt>4.</dt> 
<dd><i>Are self-issued certificates allowed for authentication?</i> <b>Depends entirely on the user agent (</b><b>&quot;ua&quot;</b><b>) supplied. LWP::UserAgent, as of version 6.0, can be configured to only accept connections to sites with certificates deriving from a set of trusted roots.</b></dd> 
<dt>5.</dt> 
<dd><i>Must the XRDS file be signed?</i> <b>No.</b></dd> 
<dt>6.</dt> 
<dd><i>Must the XRDS file be retrieved over secure channel?</i> <b>No.</b></dd> 
<dt>7.</dt> 
<dd><i>What types of session types can be used when creating associations?</i> <b>Any of </b><b>&quot;no-encryption&quot;</b><b>,</b><b>&quot;DH-SHA1&quot;</b><b>,</b><b>&quot;DH-SHA256&quot;</b><b></b></dd> 
<dt>8.</dt> 
<dd>N/A.</dd> 
<dt>9.</dt> 
<dd>N/A.</dd> 
<dt>10.</dt> 
<dd><i>Must the association request take place over a secure channel?</i> <b>If the session type is </b><b>&quot;no-encryption&quot;</b><b>, then Yes for version 2.0 providers and likewise for version 1.1 providers if </b><b>&quot;allow_eavesdropping&quot;</b><b> is not set, otherwise No.</b></dd>
</dl> <h2>COPYRIGHT</h2>
<p>This module is Copyright (c) 2005 Brad Fitzpatrick. All rights reserved.</p>
<p>You may distribute under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file. If you need more liberal licensing terms, please contact the maintainer.</p> <h2>WARRANTY</h2>
<p>This is free software. IT COMES WITHOUT WARRANTY OF ANY KIND.</p> <h2>MAILING LIST</h2>
<p>The Net::OpenID family of modules has a mailing list powered by Google Groups. For more information, see &lt;http://groups.google.com/group/openid-perl&gt;.</p> <h2>SEE ALSO</h2>
<p>OpenID website: &lt;http://openid.net/&gt;</p>
<p>Net::OpenID::ClaimedIdentity -- part of this module</p>
<p>Net::OpenID::VerifiedIdentity -- part of this module</p>
<p>Net::OpenID::Server -- another module, for implementing an OpenID identity provider/server</p> <h2>AUTHORS</h2>
<p>Brad Fitzpatrick &lt;brad@danga.com&gt;</p>
<p>Tatsuhiko Miyagawa &lt;miyagawa@sixapart.com&gt;</p>
<p>Martin Atkins &lt;mart@degeneration.co.uk&gt;</p>
<p>Robert Norris &lt;rob@eatenbyagrue.org&gt;</p>
<p>Roger Crew &lt;crew@cs.stanford.edu&gt;</p>

---
title: "LW2(3)"
name: "lw2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lw2/"
description: "LW2 – Perl HTTP library version 2.5"
---

<p>LW2 – Perl HTTP library version 2.5</p> <h2>SYNOPSIS</h2>
<pre><code>use LW2;
require 'LW2.pm';</code></pre><h2>DESCRIPTION</h2>
<p>Libwhisker is a Perl library useful for HTTP testing scripts. It contains a pure-Perl reimplementation of functionality found in the &quot;LWP&quot;, &quot;URI&quot;, &quot;Digest::MD5&quot;, &quot;Digest::MD4&quot;, &quot;Data::Dumper&quot;, &quot;Authen::NTLM&quot;, &quot;HTML::Parser&quot;, &quot;HTML::FormParser&quot;, &quot;CGI::Upload&quot;, &quot;MIME::Base64&quot;, and &quot;GetOpt::Std&quot; modules.</p>
<p>Libwhisker is designed to be portable (a single perl file), fast (general benchmarks show libwhisker is faster than LWP), and flexible (great care was taken to ensure the library does exactly what you want to do, even if it means breaking the protocol).</p> <h2>FUNCTIONS</h2>
<p>The following are the functions contained in Libwhisker:</p>
<dl> 
<dt><b>auth_brute_force</b></dt> 
<dd>Params: $auth_method, \%req, $user, \@passwords [, $domain, $fail_code ] <p>Return: $first_valid_password, undef if error/none found</p> <p>Perform a HTTP authentication brute force against a server (host and URI defined in %req). It will try every password in the password array for the given user. The first password (in conjunction with the given user) that doesn't return HTTP 401 is returned (and the brute force is stopped at that point). You should retry the request with the given password and double-check that you got a useful HTTP return code that indicates successful authentication (200, 302), and not something a bit more abnormal (407, 500, etc). $domain is optional, and is only used for NTLM auth.</p> <p>Note: set up any proxy settings and proxy auth in %req before calling this function.</p> <p>You can brute-force proxy authentication by setting up the target proxy as proxy_host and proxy_port in %req, using an arbitrary host and uri (preferably one that is reachable upon successful proxy authorization), and setting the $fail_code to 407. The $auth_method passed to this function should be a proxy-based one ('proxy-basic', 'proxy-ntlm', etc).</p> <p>if your server returns something other than 401 upon auth failure, then set $fail_code to whatever is returned (and it needs to be something *different* than what is received on auth success, or this function won't be able to tell the difference).</p> </dd> 
<dt><b>auth_unset</b></dt> 
<dd>Params: \%req <p>Return: nothing (modifies %req)</p> <p>Modifes %req to disable all authentication (regular and proxy).</p> <p>Note: it only removes the values set by <b>auth_set()</b>. Manually-defined [Proxy-]Authorization headers will also be deleted (but you shouldn't be using the auth_* functions if you're manually handling your own auth...)</p> </dd> 
<dt><b>auth_set</b></dt> 
<dd>Params: $auth_method, \%req, $user, $password [, $domain] <p>Return: nothing (modifies %req)</p> <p>Modifes %req to use the indicated authentication info.</p> <p>Auth_method can be: 'basic', 'proxy-basic', 'ntlm', 'proxy-ntlm'.</p> <p>Note: this function may not necessarily set any headers after being called. Also, proxy-ntlm with SSL is not currently supported.</p> </dd> 
<dt><b>cookie_new_jar</b></dt> 
<dd>Params: none <p>Return: $jar</p> <p>Create a new cookie jar, for use with the other functions. Even though the jar is technically just a hash, you should still use this function in order to be future-compatible (should the jar format change).</p> </dd> 
<dt><b>cookie_read</b></dt> 
<dd>Params: $jar, \%response [, \%request, $reject ] <p>Return: $num_of_cookies_read</p> <p>Read in cookies from an %response hash, and put them in $jar.</p> <p>Notice: cookie_read uses internal magic done by http_do_request in order to read cookies regardless of 'Set-Cookie[2]' header appearance.</p> <p>If the optional %request hash is supplied, then it will be used to calculate default host and path values, in case the cookie doesn't specify them explicitly. If $reject is set to 1, then the %request hash values are used to calculate and reject cookies which are not appropriate for the path and domains of the given request.</p> </dd> 
<dt><b>cookie_parse</b></dt> 
<dd>Params: $jar, $cookie [, $default_domain, $default_path, $reject ] <p>Return: nothing</p> <p>Parses the cookie into the various parts and then sets the appropriate values in the cookie $jar. If the cookie value is blank, it will delete it from the $jar. See the 'docs/cookies.txt' document for a full explanation of how Libwhisker parses cookies and what RFC aspects are supported.</p> <p>The optional $default_domain value is taken literally. Values with no leading dot (e.g. 'www.host.com') are considered to be strict hostnames and will only match the identical hostname. Values with leading dots (e.g. '.host.com') are treated as sub-domain matches for a single domain level. If the cookie does not indicate a domain, and a $default_domain is not provided, then the cookie is considered to match all domains/hosts.</p> <p>The optional $default_path is used when the cookie does not specify a path. $default_path must be absolute (start with '/'), or it will be ignored. If the cookie does not specify a path, and $default_path is not provided, then the default value '/' will be used.</p> <p>Set $reject to 1 if you wish to reject cookies based upon the provided $default_domain and $default_path. Note that $default_domain and $default_path must be specified for $reject to actually do something meaningful.</p> </dd> 
<dt><b>cookie_write</b></dt> 
<dd>Params: $jar, \%request, $override <p>Return: nothing</p> <p>Goes through the given $jar and sets the Cookie header in %req pending the correct domain and path. If $override is true, then the secure, domain and path restrictions of the cookies are ignored and all cookies are essentially included.</p> <p>Notice: cookie expiration is currently not implemented. URL restriction comparision is also case-insensitive.</p> </dd> 
<dt><b>cookie_get</b></dt> 
<dd>Params: $jar, $name <p>Return: @elements</p> <p>Fetch the named cookie from the $jar, and return the components. The returned items will be an array in the following order:</p> <p>value, domain, path, expire, secure</p> <p>value = cookie value, should always be non-empty string domain = domain root for cookie, can be undefined path = URL path for cookie, should always be a non-empty string expire = undefined (depreciated, but exists for backwards-compatibility) secure = whether or not the cookie is limited to HTTPs; value is 0 or 1</p> </dd> 
<dt><b>cookie_get_names</b></dt> 
<dd>Params: $jar <p>Return: @names</p> <p>Fetch all the cookie names from the jar, which then let you <b>cooke_get()</b> them individually.</p> </dd> 
<dt><b>cookie_get_valid_names</b></dt> 
<dd>Params: $jar, $domain, $url, $ssl <p>Return: @names</p> <p>Fetch all the cookie names from the jar which are valid for the given $domain, $url, and $ssl values. $domain should be string scalar of the target host domain ('www.example.com', etc.). $url should be the absolute URL for the page ('/index.html', '/cgi-bin/foo.cgi', etc.). $ssl should be 0 for non-secure cookies, or 1 for all (secure and normal) cookies. The return value is an array of names compatible with <b>cookie_get()</b>.</p> </dd> 
<dt><b>cookie_set</b></dt> 
<dd>Params: $jar, $name, $value, $domain, $path, $expire, $secure <p>Return: nothing</p> <p>Set the named cookie with the provided values into the %jar. $name is required to be a non-empty string. $value is required, and will delete the named cookie from the $jar if it is an empty string. $domain and $path can be strings or undefined. $expire is ignored (but exists for backwards-compatibility). $secure should be the numeric value of 0 or 1.</p> </dd> 
<dt><b>crawl_new</b></dt> 
<dd>Params: $START, $MAX_DEPTH, \%request_hash [, \%tracking_hash ] <p>Return: $crawl_object</p> <p>The <b>crawl_new()</b> functions initializes a crawl object (hash) to the default values, and then returns it for later use by <b>crawl()</b>. $START is the starting URL (in the form of 'http://www.host.com/url'), and MAX_DEPTH is the maximum number of levels to crawl (the START URL counts as 1, so a value of 2 will crawl the START URL and all URLs found on that page). The request_hash is a standard initialized request hash to be used for requests; you should set any authentication information or headers in this hash in order for the crawler to use them. The optional tracking_hash lets you supply a hash for use in tracking URL results (otherwise <b>crawl_new()</b> will allocate a new anon hash).</p> </dd> 
<dt><b>crawl</b></dt> 
<dd>Params: $crawl_object [, $START, $MAX_DEPTH ] <p>Return: $count [ undef on error ]</p> <p>The heart of the crawl package. Will perform an HTTP crawl on the specified HOST, starting at START URI, proceeding up to MAX_DEPTH.</p> <p>Crawl_object needs to be the variable returned by <b>crawl_new()</b>. You can also indirectly call <b>crawl()</b> via the crawl_object itself:</p>  <pre>        $crawl_object-&gt;{crawl}-&gt;($START,$MAX_DEPTH)
    </pre> <p>Returns the number of URLs actually crawled (not including those skipped).</p> </dd> 
<dt><b>dump</b></dt> 
<dd>Params: $name, \@array [, $name, \%hash, $name, \$scalar ] <p>Return: $code [ undef on error ]</p> <p>The dump function will take the given $name and data reference, and will create an ASCII perl code representation suitable for eval'ing later to recreate the same structure. $name is the name of the variable that it will be saved as. Example:</p>  <pre> $output = LW2::dump('request',\%request);
    </pre> <p>NOTE: <b>dump()</b> creates anonymous structures under the name given. For example, if you dump the hash %hin under the name 'hin', then when you eval the dumped code you will need to use %$hin, since $hin is now a *reference* to a hash.</p> </dd> 
<dt><b>dump_writefile</b></dt> 
<dd>Params: $file, $name, \@array [, $name, \%hash, $name, \@scalar ] <p>Return: 0 if success; 1 if error</p> <p>This calls <b>dump()</b> and saves the output to the specified $file.</p> <p>Note: LW does not checking on the validity of the file name, it's creation, or anything of the sort. Files are opened in overwrite mode.</p> </dd> 
<dt><b>encode_base64</b></dt> 
<dd>Params: $data [, $eol] <p>Return: $b64_encoded_data</p> <p>This function does Base64 encoding. If the binary MIME::Base64 module is available, it will use that; otherwise, it falls back to an internal perl version. The perl version carries the following copyright:</p>  <pre> Copyright 1995-1999 Gisle Aas &lt;gisle@aas.no&gt;
    </pre> <p>NOTE: the $eol parameter will be inserted every 76 characters. This is used to format the data for output on a 80 character wide terminal.</p> </dd> 
<dt><b>decode_base64</b></dt> 
<dd>Params: $data <p>Return: $b64_decoded_data</p> <p>A perl implementation of base64 decoding. The perl code for this function was actually taken from an older MIME::Base64 perl module, and bears the following copyright:</p> <p>Copyright 1995-1999 Gisle Aas &lt;gisle@aas.no&gt;</p> </dd> 
<dt><b>encode_uri_hex</b></dt> 
<dd>Params: $data <p>Return: $result</p> <p>This function encodes every character (except the / character) with normal URL hex encoding.</p> </dd> 
<dt><b>encode_uri_randomhex</b></dt> 
<dd>Params: $data <p>Return: $result</p> <p>This function randomly encodes characters (except the / character) with normal URL hex encoding.</p> </dd> 
<dt><b>encode_uri_randomcase</b></dt> 
<dd>Params: $data <p>Return: $result</p> <p>This function randomly changes the case of characters in the string.</p> </dd> 
<dt><b>encode_unicode</b></dt> 
<dd>Params: $data <p>Return: $result</p> <p>This function converts a normal string into Windows unicode format (non-overlong or anything fancy).</p> </dd> 
<dt><b>decode_unicode</b></dt> 
<dd>Params: $unicode_string <p>Return: $decoded_string</p> <p>This function attempts to decode a unicode (UTF-8) string by converting it into a single-byte-character string. Overlong characters are converted to their standard characters in place; non-overlong (aka multi-byte) characters are substituted with the 0xff; invalid encoding characters are left as-is.</p> <p>Note: this function is useful for dealing with the various unicode exploits/vulnerabilities found in web servers; it is *not* good for doing actual UTF-8 parsing, since characters over a single byte are basically dropped/replaced with a placeholder.</p> </dd> 
<dt><b>encode_anti_ids</b></dt> 
<dd>Params: \%request, $modes <p>Return: nothing</p> <p>encode_anti_ids computes the proper anti-ids encoding/tricks specified by $modes, and sets up %hin in order to use those tricks. Valid modes are (the mode numbers are the same as those found in whisker 1.4):</p> </dd>
</dl> <dl> 
<dt>1 Encode some of the characters via normal URL encoding</dt> 
 
<dt>2 Insert directory self-references (/./)</dt> 
 
<dt>3 Premature URL ending (make it appear the request line is done)</dt> 
 
<dt>4 Prepend a long random string in the form of &quot;/string/../URL&quot;</dt> 
 
<dt>5 Add a fake URL parameter</dt> 
 
<dt>6 Use a tab instead of a space as a request spacer</dt> 
 
<dt>7 Change the case of the URL (works against Windows and Novell)</dt> 
 
<dt>8 Change normal seperators ('/') to Windows version ('\')</dt> 
 
<dt>9 Session splicing [NOTE: not currently available]</dt> 
 
<dt>A Use a carriage return (0x0d) as a request spacer</dt> 
 
<dt>B Use binary value 0x0b as a request spacer</dt> 

</dl> <p>You can set multiple modes by setting the string to contain all the modes desired; i.e. $modes=&quot;146&quot; will use modes 1, 4, and 6.</p> <dl> 
<dt><b>FORMS FUNCTIONS</b></dt> 
<dd>The goal is to parse the variable, human-readable HTML into concrete structures useable by your program. The forms functions does do a good job at making these structures, but I will admit: they are not exactly simple, and thus not a cinch to work with. But then again, representing something as complex as a HTML form is not a simple thing either. I think the results are acceptable for what's trying to be done. Anyways... <p>Forms are stored in perl hashes, with elements in the following format:</p>  <pre> $form{'element_name'}=@([ 'type', 'value', @params ])
    </pre> <p>Thus every element in the hash is an array of anonymous arrays. The first array value contains the element type (which is 'select', 'textarea', 'button', or an 'input' value of the form 'input-text', 'input-hidden', 'input-radio', etc).</p> <p>The second value is the value, if applicable (it could be undef if no value was specified). Note that select elements will always have an undef value--the actual values are in the subsequent options elements.</p> <p>The third value, if defined, is an anonymous array of additional tag parameters found in the element (like 'onchange=&quot;blah&quot;', 'size=&quot;20&quot;', 'maxlength=&quot;40&quot;', 'selected', etc).</p> <p>The array does contain one special element, which is stored in the hash under a NULL character (&quot;\0&quot;) key. This element is of the format:</p>  <pre> $form{&quot;\0&quot;}=['name', 'method', 'action', @parameters];
    </pre> <p>The element is an anonymous array that contains strings of the form's name, method, and action (values can be undef), and a @parameters array similar to that found in normal elements (above).</p> <p>Accessing individual values stored in the form hash becomes a test of your perl referencing skills. Hint: to access the 'value' of the third element named 'choices', you would need to do:</p>  <pre> $form{'choices'}-&gt;[2]-&gt;[1];
    </pre> <p>The '[2]' is the third element (normal array starts with 0), and the actual value is '[1]' (the type is '[0]', and the parameter array is '[2]').</p> </dd> 
<dt><b>forms_read</b></dt> 
<dd>Params: \$html_data <p>Return: \@found_forms</p> <p>This function parses the given $html_data into libwhisker form hashes. It returns a reference to an array of hash references to the found forms.</p> </dd> 
<dt><b>forms_write</b></dt> 
<dd>Params: \%form_hash <p>Return: $html_of_form [undef on error]</p> <p>This function will take the given %form hash and compose a generic HTML representation of it, formatted with tabs and newlines in order to make it neat and tidy for printing.</p> <p>Note: this function does *not* escape any special characters that were embedded in the element values.</p> </dd> 
<dt><b>html_find_tags</b></dt> 
<dd>Params: \$data, \&amp;callback_function [, $xml_flag, $funcref, \%tag_map] <p>Return: nothing</p> <p>html_find_tags parses a piece of HTML and 'extracts' all found tags, passing the info to the given callback function. The callback function must accept two parameters: the current tag (as a scalar), and a hash ref of all the tag's elements. For example, the tag &lt;a href=&quot;/file&quot;&gt; will pass 'a' as the current tag, and a hash reference which contains {'href'=&gt;&quot;/file&quot;}.</p> <p>The xml_flag, when set, causes the parser to do some extra processing and checks to accomodate XML style tags such as &lt;tag foo=&quot;bar&quot;/&gt;.</p> <p>The optional %tagmap is a hash of lowercase tag names. If a tagmap is supplied, then the parser will only call the callback function if the tag name exists in the tagmap.</p> <p>The optional $funcref variable is passed straight to the callback function, allowing you to pass flags or references to more complex structures to your callback function.</p> </dd> 
<dt><b>html_find_tags_rewrite</b></dt> 
<dd>Params: $position, $length, $replacement <p>Return: nothing</p> <p><b>html_find_tags_rewrite()</b> is used to 'rewrite' an HTML stream from within an <b>html_find_tags()</b> callback function. In general, you can think of html_find_tags_rewrite working as:</p> <p>substr(DATA, $position, $length) = $replacement</p> <p>Where DATA is the current HTML string the html parser is using. The reason you need to use this function and not <b>substr()</b> is because a few internal parser pointers and counters need to be adjusted to accomodate the changes.</p> <p>If you want to remove a piece of the string, just set the replacement to an empty string (''). If you wish to insert a string instead of overwrite, just set $length to 0; your string will be inserted at the indicated $position.</p> </dd> 
<dt><b>html_link_extractor</b></dt> 
<dd>Params: \$html_data <p>Return: @urls</p> <p>The <b>html_link_extractor()</b> function uses the internal crawl tests to extract all the HTML links from the given HTML data stream.</p> <p>Note: <b>html_link_extractor()</b> does not unique the returned array of discovered links, nor does it attempt to remove javascript links or make the links absolute. It just extracts every raw link from the HTML stream and returns it. You'll have to do your own post-processing.</p> </dd> 
<dt><b>http_new_request</b></dt> 
<dd>Params: %parameters <p>Return: \%request_hash</p> <p>This function basically 'objectifies' the creation of whisker request hash objects. You would call it like:</p>  <pre> $req = http_new_request( host=&gt;'www.example.com', uri=&gt;'/' )
    </pre> <p>where 'host' and 'uri' can be any number of {whisker} hash control values (see http_init_request for default list).</p> </dd> 
<dt><b>http_new_response</b></dt> 
<dd>Params: [none] <p>Return: \%response_hash</p> <p>This function basically 'objectifies' the creation of whisker response hash objects. You would call it like:</p>  <pre>        $resp = http_new_response()
    </pre> </dd> 
<dt><b>http_init_request</b></dt> 
<dd>Params: \%request_hash_to_initialize <p>Return: Nothing (modifies input hash)</p> <p>Sets default values to the input hash for use. Sets the host to 'localhost', port 80, request URI '/', using HTTP 1.1 with GET method. The timeout is set to 10 seconds, no proxies are defined, and all URI formatting is set to standard HTTP syntax. It also sets the Connection (Keep-Alive) and User-Agent headers.</p> <p>NOTICE!! It's important to use http_init_request before calling http_do_request, or http_do_request might puke. Thus, a special magic value is placed in the hash to let http_do_request know that the hash has been properly initialized. If you really must 'roll your own' and not use http_init_request before you call http_do_request, you will at least need to set the MAGIC value (amongst other things).</p> </dd> 
<dt><b>http_do_request</b></dt> 
<dd>Params: \%request, \%response [, \%configs] <p>Return: &gt;=1 if error; 0 if no error (also modifies response hash)</p> <p>*THE* core function of libwhisker. http_do_request actually performs the HTTP request, using the values submitted in %request, and placing result values in %response. This allows you to resubmit %request in subsequent requests (%response is automatically cleared upon execution). You can submit 'runtime' config directives as %configs, which will be spliced into $hin{whisker}-&gt;{} before anything else. That means you can do:</p> <p>LW2::http_do_request(\%req,\%resp,{'uri'=&gt;'/cgi-bin/'});</p> <p>This will set $req{whisker}-&gt;{'uri'}='/cgi-bin/' before execution, and provides a simple shortcut (note: it does modify %req).</p> <p>This function will also retry any requests that bomb out during the transaction (but not during the connecting phase). This is controlled by the {whisker}-&gt;{retry} value. Also note that the returned error message in hout is the *last* error received. All retry errors are put into {whisker}-&gt;{retry_errors}, which is an anonymous array.</p> <p>Also note that all NTLM auth logic is implemented in <b>http_do_request()</b>. NTLM requires multiple requests in order to work correctly, and so this function attempts to wrap that and make it all transparent, so that the final end result is what's passed to the application.</p> <p>This function will return 0 on success, 1 on HTTP protocol error, and 2 on non-recoverable network connection error (you can retry error 1, but error 2 means that the server is totally unreachable and there's no point in retrying).</p> </dd> 
<dt><b>http_req2line</b></dt> 
<dd>Params: \%request, $uri_only_switch <p>Return: $request</p> <p>req2line is used internally by http_do_request, as well as provides a convienient way to turn a %request configuration into an actual HTTP request line. If $switch is set to 1, then the returned $request will be the URI only ('/requested/page.html'), versus the entire HTTP request ('GET /requested/page.html HTTP/1.0\n\n'). Also, if the 'full_request_override' whisker config variable is set in %hin, then it will be returned instead of the constructed URI.</p> </dd> 
<dt><b>http_resp2line</b></dt> 
<dd>Params: \%response <p>Return: $response</p> <p>http_resp2line provides a convienient way to turn a %response hash back into the original HTTP response line.</p> </dd> 
<dt><b>http_fixup_request</b></dt> 
<dd>Params: $hash_ref <p>Return: Nothing</p> <p>This function takes a %hin hash reference and makes sure the proper headers exist (for example, it will add the Host: header, calculate the Content-Length: header for POST requests, etc). For standard requests (i.e. you want the request to be HTTP RFC-compliant), you should call this function right before you call http_do_request.</p> </dd> 
<dt><b>http_reset</b></dt> 
<dd>Params: Nothing <p>Return: Nothing</p> <p>The http_reset function will walk through the %http_host_cache, closing all open sockets and freeing SSL resources. It also clears out the host cache in case you need to rerun everything fresh.</p> <p>Note: if you just want to close a single connection, and you have a copy of the %request hash you used, you should use the <b>http_close()</b> function instead.</p> </dd> 
<dt><b>ssl_is_available</b></dt> 
<dd>Params: Nothing <p>Return: $boolean [, $lib_name, $version]</p> <p>The <b>ssl_is_available()</b> function will inform you whether SSL requests are allowed, which is dependant on whether the appropriate SSL libraries are installed on the machine. In scalar context, the function will return 1 or 0. In array context, the second element will be the SSL library name that is currently being used by LW2, and the third elment will be the SSL library version number. Elements two and three (name and version) will be undefined if called in array context and no SSL libraries are available.</p> </dd> 
<dt><b>http_read_headers</b></dt> 
<dd>Params: $stream, \%in, \%out <p>Return: $result_code, $encoding, $length, $connection</p> <p>Read HTTP headers from the given stream, storing the results in %out. On success, $result_code will be 1 and $encoding, $length, and $connection will hold the values of the Transfer-Encoding, Content-Length, and Connection headers, respectively. If any of those headers are not present, then it will have an 'undef' value. On an error, the $result_code will be 0 and $encoding will contain an error message.</p> <p>This function can be used to parse both request and response headers.</p> <p>Note: if there are multiple Transfer-Encoding, Content-Length, or Connection headers, then only the last header value is the one returned by the function.</p> </dd> 
<dt><b>http_read_body</b></dt> 
<dd>Params: $stream, \%in, \%out, $encoding, $length <p>Return: 1 on success, 0 on error (and sets $hout-&gt;{whisker}-&gt;{error})</p> <p>Read the body from the given stream, placing it in $out-&gt;{whisker}-&gt;{data}. Handles chunked encoding. Can be used to read HTTP (POST) request or HTTP response bodies. $encoding parameter should be lowercase encoding type.</p> <p>NOTE: $out-&gt;{whisker}-&gt;{data} is erased/cleared when this function is called, leaving {data} to just contain this particular HTTP body.</p> </dd> 
<dt><b>http_construct_headers</b></dt> 
<dd>Params: \%in <p>Return: $data</p> <p>This function assembles the headers in the given hash into a data string.</p> </dd> 
<dt><b>http_close</b></dt> 
<dd>Params: \%request <p>Return: nothing</p> <p>This function will close any open streams for the given request.</p> <p>Note: in order for <b>http_close()</b> to find the right connection, all original host/proxy/port parameters in %request must be the exact same as when the original request was made.</p> </dd> 
<dt><b>http_do_request_timeout</b></dt> 
<dd>Params: \%request, \%response, $timeout <p>Return: $result</p> <p>This function is identical to <b>http_do_request()</b>, except that it wraps the entire request in a timeout wrapper. $timeout is the number of seconds to allow for the entire request to be completed.</p> <p>Note: this function uses <b>alarm()</b> and signals, and thus will only work on Unix-ish platforms. It should be safe to call on any platform though.</p> </dd> 
<dt><b>md5</b></dt> 
<dd>Params: $data <p>Return: $hex_md5_string</p> <p>This function takes a data scalar, and composes a MD5 hash of it, and returns it in a hex ascii string. It will use the fastest MD5 function available.</p> </dd> 
<dt><b>md4</b></dt> 
<dd>Params: $data <p>Return: $hex_md4_string</p> <p>This function takes a data scalar, and composes a MD4 hash of it, and returns it in a hex ascii string. It will use the fastest MD4 function available.</p> </dd> 
<dt><b>multipart_set</b></dt> 
<dd>Params: \%multi_hash, $param_name, $param_value <p>Return: nothing</p> <p>This function sets the named parameter to the given value within the supplied multipart hash.</p> </dd> 
<dt><b>multipart_get</b></dt> 
<dd>Params: \%multi_hash, $param_name <p>Return: $param_value, undef on error</p> <p>This function retrieves the named parameter to the given value within the supplied multipart hash. There is a special case where the named parameter is actually a file--in which case the resulting value will be &quot;\0FILE&quot;. In general, all special values will be prefixed with a NULL character. In order to get a file's info, use <b>multipart_getfile()</b>.</p> </dd> 
<dt><b>multipart_setfile</b></dt> 
<dd>Params: \%multi_hash, $param_name, $file_path [, $filename] <p>Return: undef on error, 1 on success</p> <p>NOTE: this function does not actually add the contents of $file_path into the %multi_hash; instead, <b>multipart_write()</b> inserts the content when generating the final request.</p> </dd> 
<dt><b>multipart_getfile</b></dt> 
<dd>Params: \%multi_hash, $file_param_name <p>Return: $path, $name ($path=undef on error)</p> <p>multipart_getfile is used to retrieve information for a file parameter contained in %multi_hash. To use this you would most likely do:</p>  <pre> ($path,$fname)=LW2::multipart_getfile(\%multi,&quot;param_name&quot;);
    </pre> </dd> 
<dt><b>multipart_boundary</b></dt> 
<dd>Params: \%multi_hash [, $new_boundary_name] <p>Return: $current_boundary_name</p> <p>multipart_boundary is used to retrieve, and optionally set, the multipart boundary used for the request.</p> <p>NOTE: the function does no checking on the supplied boundary, so if you want things to work make sure it's a legit boundary. Libwhisker does *not* prefix it with any '---' characters.</p> </dd> 
<dt><b>multipart_write</b></dt> 
<dd>Params: \%multi_hash, \%request <p>Return: 1 if successful, undef on error</p> <p>multipart_write is used to parse and construct the multipart data contained in %multi_hash, and place it ready to go in the given whisker hash (%request) structure, to be sent to the server.</p> <p>NOTE: file contents are read into the final %request, so it's possible for the hash to get *very* large if you have (a) large file(s).</p> </dd> 
<dt><b>multipart_read</b></dt> 
<dd>Params: \%multi_hash, \%hout_response [, $filepath ] <p>Return: 1 if successful, undef on error</p> <p>multipart_read will parse the data contents of the supplied %hout_response hash, by passing the appropriate info to <b>multipart_read_data()</b>. Please see <b>multipart_read_data()</b> for more info on parameters and behaviour.</p> <p>NOTE: this function will return an error if the given %hout_response Content-Type is not set to &quot;multipart/form-data&quot;.</p> </dd> 
<dt><b>multipart_read_data</b></dt> 
<dd>Params: \%multi_hash, \$data, $boundary [, $filepath ] <p>Return: 1 if successful, undef on error</p> <p>multipart_read_data parses the contents of the supplied data using the given boundary and puts the values in the supplied %multi_hash. Embedded files will *not* be saved unless a $filepath is given, which should be a directory suitable for writing out temporary files.</p> <p>NOTE: currently only application/octet-stream is the only supported file encoding. All other file encodings will not be parsed/saved.</p> </dd> 
<dt><b>multipart_files_list</b></dt> 
<dd>Params: \%multi_hash <p>Return: @files</p> <p>multipart_files_list returns an array of parameter names for all the files that are contained in %multi_hash.</p> </dd> 
<dt><b>multipart_params_list</b></dt> 
<dd>Params: \%multi_hash <p>Return: @params</p> <p>multipart_files_list returns an array of parameter names for all the regular parameters (non-file) that are contained in %multi_hash.</p> </dd> 
<dt><b>ntlm_new</b></dt> 
<dd>Params: $username, $password [, $domain, $ntlm_only] <p>Return: $ntlm_object</p> <p>Returns a reference to an array (otherwise known as the 'ntlm object') which contains the various informations specific to a user/pass combo. If $ntlm_only is set to 1, then only the NTLM hash (and not the LanMan hash) will be generated. This results in a speed boost, and is typically fine for using against IIS servers.</p> <p>The array contains the following items, in order: username, password, domain, lmhash(password), ntlmhash(password)</p> </dd> 
<dt><b>ntlm_decode_challenge</b></dt> 
<dd>Params: $challenge <p>Return: @challenge_parts</p> <p>Splits the supplied challenge into the various parts. The returned array contains elements in the following order:</p> <p>unicode_domain, ident, packet_type, domain_len, domain_maxlen, domain_offset, flags, challenge_token, reserved, empty, raw_data</p> </dd> 
<dt><b>ntlm_client</b></dt> 
<dd>Params: $ntlm_obj [, $server_challenge] <p>Return: $response</p> <p><b>ntlm_client()</b> is responsible for generating the base64-encoded text you include in the HTTP Authorization header. If you call <b>ntlm_client()</b> without a $server_challenge, the function will return the initial NTLM request packet (message packet #1). You send this to the server, and take the server's response (message packet #2) and pass that as $server_challenge, causing <b>ntlm_client()</b> to generate the final response packet (message packet #3).</p> <p>Note: $server_challenge is expected to be base64 encoded.</p> </dd> 
<dt><b>get_page</b></dt> 
<dd>Params: $url [, \%request] <p>Return: $code, $data ($code will be set to undef on error, $data will 			contain error message)</p> <p>This function will fetch the page at the given URL, and return the HTTP response code and page contents. Use this in the form of: ($code,$html)=LW2::get_page(&quot;http://host.com/page.html&quot;)</p> <p>The optional %request will be used if supplied. This allows you to set headers and other parameters.</p> </dd> 
<dt><b>get_page_hash</b></dt> 
<dd>Params: $url [, \%request] <p>Return: $hash_ref (undef on no URL)</p> <p>This function will fetch the page at the given URL, and return the whisker HTTP response hash. The return code of the function is set to $hash_ref-&gt;{whisker}-&gt;{get_page_hash}, and uses the <b>http_do_request()</b> return values.</p> <p>Note: undef is returned if no URL is supplied</p> </dd> 
<dt><b>get_page_to_file</b></dt> 
<dd>Params: $url, $filepath [, \%request] <p>Return: $code ($code will be set to undef on error)</p> <p>This function will fetch the page at the given URL, place the resulting HTML in the file specified, and return the HTTP response code. The optional %request hash sets the default parameters to be used in the request.</p> <p>NOTE: libwhisker does not do any file checking; libwhisker will open the supplied filepath for writing, overwriting any previously-existing files. Libwhisker does not differentiate between a bad request, and a bad file open. If you're having troubles making this function work, make sure that your $filepath is legal and valid, and that you have appropriate write permissions to create/overwrite that file.</p> </dd> 
<dt><b>time_mktime</b></dt> 
<dd>Params: $seconds, $minutes, $hours, $day_of_month, $month, $year_minus_1900 <p>Return: $seconds [ -1 on error ]</p> <p>Performs a general mktime calculation with the given time components. Note that the input parameter values are expected to be in the format output by localtime/gmtime. Namely, $seconds is 0-60 (yes, there can be a leap second value of 60 occasionally), $minutes is 0-59, $hours is 0-23, $days is 1-31, $month is 0-11, and $year is 70-127. This function is limited in that it will not process dates prior to 1970 or after 2037 (that way 32-bit time_t overflow calculations aren't required).</p> <p>Additional parameters passed to the function are ignored, so it is safe to use the full localtime/gmtime output, such as:</p>  <pre>        $seconds = LW2::time_mktime( localtime( time ) );
    </pre> <p>Note: this function does not adjust for time zone, daylight savings time, etc. You must do that yourself.</p> </dd> 
<dt><b>time_gmtolocal</b></dt> 
<dd>Params: $seconds_gmt <p>Return: $seconds_local_timezone</p> <p>Takes a seconds value in UTC/GMT time and adjusts it to reflect the current timezone. This function is slightly expensive; it takes the <b>gmtime()</b> and <b>localtime()</b> representations of the current time, calculates the delta difference by turning them back into seconds via time_mktime, and then applies this delta difference to $seconds_gmt.</p> <p>Note that if you give this function a time and subtract the return value from the original time, you will get the delta value. At that point, you can just apply the delta directly and skip calling this function, which is a massive performance boost. However, this will cause problems if you have a long running program which crosses daylight savings time boundaries, as the DST adjustment will not be accounted for unless you recalculate the new delta.</p> </dd> 
<dt><b>uri_split</b></dt> 
<dd>Params: $uri_string [, \%request_hash] <p>Return: @uri_parts</p> <p>Return an array of the following values, in order: uri, protocol, host, port, params, frag, user, password. Values not defined are given an undef value. If a %request hash is passed in, then <b>uri_split()</b> will also set the appropriate values in the hash.</p> <p>Note: <b>uri_split()</b> will only set the %request hash if the protocol is HTTP or HTTPS!</p> </dd> 
<dt><b>uri_join</b></dt> 
<dd>Params: @vals <p>Return: $url</p> <p>Takes the @vals array output from http_split_uri, and returns a single scalar/string with them joined again, in the form of: protocol://user:pass@host:port/uri?params#frag</p> </dd> 
<dt><b>uri_absolute</b></dt> 
<dd>Params: $uri, $base_uri [, $normalize_flag ] <p>Return: $absolute_uri</p> <p>Double checks that the given $uri is in absolute form (that is, &quot;http://host/file&quot;), and if not (it's in the form &quot;/file&quot;), then it will append the given $base_uri to make it absolute. This provides a compatibility similar to that found in the URI subpackage.</p> <p>If $normalize_flag is set to 1, then the output will be passed through uri_normalize before being returned.</p> </dd> 
<dt><b>uri_normalize</b></dt> 
<dd>Params: $uri [, $fix_windows_slashes ] <p>Return: $normalized_uri [ undef on error ]</p> <p>Takes the given $uri and does any /./ and /../ dereferencing in order to come up with the correct absolute URL. If the $fix_ windows_slashes parameter is set to 1, all \ (back slashes) will be converted to / (forward slashes).</p> <p>Non-http/https URIs return an error.</p> </dd> 
<dt><b>uri_get_dir</b></dt> 
<dd>Params: $uri <p>Return: $uri_directory</p> <p>Will take a URI and return the directory base of it, i.e. /rfp/page.php will return /rfp/.</p> </dd> 
<dt><b>uri_strip_path_parameters</b></dt> 
<dd>Params: $uri [, \%param_hash] <p>Return: $stripped_uri</p> <p>This function removes all URI path parameters of the form</p>  <pre> /blah1;foo=bar/blah2;baz
    </pre> <p>and returns the stripped URI ('/blah1/blah2'). If the optional parameter hash reference is provided, the stripped parameters are saved in the form of 'blah1'=&gt;'foo=bar', 'blah2'=&gt;'baz'.</p> <p>Note: only the last value of a duplicate name is saved into the param_hash, if provided. So a $uri of '/foo;A/foo;B/' will result in a single hash entry of 'foo'=&gt;'B'.</p> </dd> 
<dt><b>uri_parse_parameters</b></dt> 
<dd>Params: $parameter_string [, $decode, $multi_flag ] <p>Return: \%parameter_hash</p> <p>This function takes a string in the form of:</p>  <pre> foo=1&amp;bar=2&amp;baz=3&amp;foo=4
    </pre> <p>And parses it into a hash. In the above example, the element 'foo' has two values (1 and 4). If $multi_flag is set to 1, then the 'foo' hash entry will hold an anonymous array of both values. Otherwise, the default is to just contain the last value (in this case, '4').</p> <p>If $decode is set to 1, then normal hex decoding is done on the characters, where needed (both the name and value are decoded).</p> <p>Note: if a URL parameter name appears without a value, then the value will be set to undef. E.g. for the string &quot;foo=1&amp;bar&amp;baz=2&quot;, the 'bar' hash element will have an undef value.</p> </dd> 
<dt><b>uri_escape</b></dt> 
<dd>Params: $data <p>Return: $encoded_data</p> <p>This function encodes the given $data so it is safe to be used in URIs.</p> </dd> 
<dt><b>uri_unescape</b></dt> 
<dd>Params: $encoded_data <p>Return: $data</p> <p>This function decodes the given $data out of URI format.</p> </dd> 
<dt><b>utils_recperm</b></dt> 
<dd>Params: $uri, $depth, \@dir_parts, \@valid, \&amp;func, \%track, \%arrays, \&amp;cfunc <p>Return: nothing</p> <p>This is a special function which is used to recursively-permutate through a given directory listing. This is really only used by whisker, in order to traverse down directories, testing them as it goes. See whisker 2.0 for exact usage examples.</p> </dd> 
<dt><b>utils_array_shuffle</b></dt> 
<dd>Params: \@array <p>Return: nothing</p> <p>This function will randomize the order of the elements in the given array.</p> </dd> 
<dt><b>utils_randstr</b></dt> 
<dd>Params: [ $size, $chars ] <p>Return: $random_string</p> <p>This function generates a random string between 10 and 20 characters long, or of $size if specified. If $chars is specified, then the random function picks characters from the supplied string. For example, to have a random string of 10 characters, composed of only the characters 'abcdef', then you would run:</p>  <pre> utils_randstr(10,'abcdef');
    </pre> <p>The default character string is alphanumeric.</p> </dd> 
<dt><b>utils_port_open</b></dt> 
<dd>Params: $host, $port <p>Return: $result</p> <p>Quick function to attempt to make a connection to the given host and port. If a connection was successfully made, function will return true (1). Otherwise it returns false (0).</p> <p>Note: this uses standard TCP connections, thus is not recommended for use in port-scanning type applications. Extremely slow.</p> </dd> 
<dt><b>utils_lowercase_keys</b></dt> 
<dd>Params: \%hash <p>Return: $number_changed</p> <p>Will lowercase all the header names (but not values) of the given hash.</p> </dd> 
<dt><b>utils_find_lowercase_key</b></dt> 
<dd>Params: \%hash, $key <p>Return: $value, undef on error or not exist</p> <p>Searches the given hash for the $key (regardless of case), and returns the value. If the return value is placed into an array, the will dereference any multi-value references and return an array of all values.</p> <p>WARNING! In scalar context, $value can either be a single-value scalar or an array reference for multiple scalar values. That means you either need to check the return value and act appropriately, or use an array context (even if you only want a single value). This is very important, even if you know there are no multi-value hash keys. This function may still return an array of multiple values even if all hash keys are single value, since lowercasing the keys could result in multiple keys matching. For example, a hash with the values { 'Foo'=&gt;'a', 'fOo'=&gt;'b' } technically has two keys with the lowercase name 'foo', and so this function will either return an array or array reference with both 'a' and 'b'.</p> </dd> 
<dt><b>utils_find_key</b></dt> 
<dd>Params: \%hash, $key <p>Return: $value, undef on error or not exist</p> <p>Searches the given hash for the $key (case-sensitive), and returns the value. If the return value is placed into an array, the will dereference any multi-value references and return an array of all values.</p> </dd> 
<dt><b>utils_delete_lowercase_key</b></dt> 
<dd>Params: \%hash, $key <p>Return: $number_found</p> <p>Searches the given hash for the $key (regardless of case), and deletes the key out of the hash if found. The function returns the number of keys found and deleted (since multiple keys can exist under the names 'Key', 'key', 'keY', 'KEY', etc.).</p> </dd> 
<dt><b>utils_getline</b></dt> 
<dd>Params: \$data [, $resetpos ] <p>Return: $line (undef if no more data)</p> <p>Fetches the next \n terminated line from the given data. Use the optional $resetpos to reset the internal position pointer. Does *NOT* return trialing \n.</p> </dd> 
<dt><b>utils_getline_crlf</b></dt> 
<dd>Params: \$data [, $resetpos ] <p>Return: $line (undef if no more data)</p> <p>Fetches the next \r\n terminated line from the given data. Use the optional $resetpos to reset the internal position pointer. Does *NOT* return trialing \r\n.</p> </dd> 
<dt><b>utils_save_page</b></dt> 
<dd>Params: $file, \%response <p>Return: 0 on success, 1 on error</p> <p>Saves the data portion of the given whisker %response hash to the indicated file. Can technically save the data portion of a %request hash too. A file is not written if there is no data.</p> <p>Note: LW does not do any special file checking; files are opened in overwrite mode.</p> </dd> 
<dt><b>utils_getopts</b></dt> 
<dd>Params: $opt_str, \%opt_results <p>Return: 0 on success, 1 on error</p> <p>This function is a general implementation of GetOpts::Std. It will parse @ARGV, looking for the options specified in $opt_str, and will put the results in %opt_results. Behavior/parameter values are similar to GetOpts::Std's <b>getopts()</b>.</p> <p>Note: this function does *not* support long options (--option), option grouping (-opq), or options with immediate values (-ovalue). If an option is indicated as having a value, it will take the next argument regardless.</p> </dd> 
<dt><b>utils_text_wrapper</b></dt> 
<dd>Params: $long_text_string [, $crlf, $width ] <p>Return: $formatted_test_string</p> <p>This is a simple function used to format a long line of text for display on a typical limited-character screen, such as a unix shell console.</p> <p>$crlf defaults to &quot;\n&quot;, and $width defaults to 76.</p> </dd> 
<dt><b>utils_bruteurl</b></dt> 
<dd>Params: \%req, $pre, $post, \@values_in, \@values_out <p>Return: Nothing (adds to @out)</p> <p>Bruteurl will perform a brute force against the host/server specified in %req. However, it will make one request per entry in @in, taking the value and setting $hin{'whisker'}-&gt;{'uri'}= $pre.value.$post. Any URI responding with an HTTP 200 or 403 response is pushed into @out. An example of this would be to brute force usernames, putting a list of common usernames in @in, setting $pre='/~' and $post='/'.</p> </dd> 
<dt><b>utils_join_tag</b></dt> 
<dd>Params: $tag_name, \%attributes <p>Return: $tag_string [undef on error]</p> <p>This function takes the $tag_name (like 'A') and a hash full of attributes (like {href=&gt;'http://foo/'}) and returns the constructed HTML tag string (&lt;A href=&quot;http://foo&quot;&gt;).</p> </dd> 
<dt><b>utils_request_clone</b></dt> 
<dd>Params: \%from_request, \%to_request <p>Return: 1 on success, 0 on error</p> <p>This function takes the connection/request-specific values from the given from_request hash, and copies them to the to_request hash.</p> </dd> 
<dt><b>utils_request_fingerprint</b></dt> 
<dd>Params: \%request [, $hash ] <p>Return: $fingerprint [undef on error]</p> <p>This function constructs a 'fingerprint' of the given request by using a cryptographic hashing function on the constructed original HTTP request.</p> <p>Note: $hash can be 'md5' (default) or 'md4'.</p> </dd> 
<dt><b>utils_flatten_lwhash</b></dt> 
<dd>Params: \%lwhash <p>Return: $flat_version [undef on error]</p> <p>This function takes a %request or %response libwhisker hash, and creates an approximate flat data string of the original request/ response (i.e. before it was parsed into components and placed into the libwhisker hash).</p> </dd> 
<dt><b>utils_carp</b></dt> 
<dd>Params: [ $package_name ] <p>Return: nothing</p> <p>This function acts like Carp's carp function. It warn's with the file and line number of user's code which causes a problem. It traces up the call stack and reports the first function that is not in the LW2 or optional $package_name package package.</p> </dd> 
<dt><b>utils_croak</b></dt> 
<dd>Params: [ $package_name ] <p>Return: nothing</p> <p>This function acts like Carp's croak function. It die's with the file and line number of user's code which causes a problem. It traces up the call stack and reports the first function that is not in the LW2 or optional $package_name package package.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>LWP</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009 Jeff Forristal</p>

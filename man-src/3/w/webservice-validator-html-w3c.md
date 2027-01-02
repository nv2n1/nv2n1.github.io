---
title: "WebService::Validator::HTML::W3C(3)"
name: "webservice-validator-html-w3c"
section: "3"
letter: "w"
url: "/docs/linux/man/3-webservice-validator-html-w3c/"
description: "WebService::Validator::HTML::W3C – Access the W3Cs online HTML validator"
---

<p>WebService::Validator::HTML::W3C – Access the W3Cs online HTML validator</p> <h2>SYNOPSIS</h2>
<pre><code>    use WebService::Validator::HTML::W3C;
    my $v = WebService::Validator::HTML::W3C-&gt;new(
                detailed    =&gt;  1
            );
    if ( $v-&gt;validate("http://www.example.com/") ) {
        if ( $v-&gt;is_valid ) {
            printf ("%s is valid\n", $v-&gt;uri);
        } else {
            printf ("%s is not valid\n", $v-&gt;uri);
            foreach my $error ( @{$v-&gt;errors} ) {
                printf("%s at line %d\n", $error-&gt;msg,
                                          $error-&gt;line);
            }
        }
    } else {
        printf ("Failed to validate the website: %s\n", $v-&gt;validator_error);
    }</code></pre><h2>DESCRIPTION</h2>
<p>WebService::Validator::HTML::W3C provides access to the W3C's online Markup validator. As well as reporting on whether a page is valid it also provides access to a detailed list of the errors and where in the validated document they occur.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $v = WebService::Validator::HTML::W3C-&gt;new();
</pre>
<p>Returns a new instance of the WebService::Validator::HTML::W3C object.</p>
<p>There are various options that can be set when creating the Validator object like so:</p>

<pre>    my $v = WebService::Validator::HTML::W3C-&gt;new( http_timeout =&gt; 20 );
</pre>
<dl> 
<dt>validator_uri</dt> 
<dd>The URI of the validator to use. By default this accesses the W3Cs validator at http://validator.w3.org/check. If you have a local installation of the validator ( recommended if you wish to do a lot of testing ) or wish to use a validator at another location then you can use this option. Please note that you need to use the full path to the validator cgi.</dd> 
<dt>ua</dt> 
<dd>The user agent to use. Should be an LWP::UserAgent object or something that provides the same interface. If this argument is provided, the &quot;http_timeout&quot; and &quot;proxy&quot; arguments are ignored.</dd> 
<dt>http_timeout</dt> 
<dd>How long (in seconds) to wait for the HTTP connection to timeout when contacting the validator. By default this is 30 seconds.</dd> 
<dt>detailed</dt> 
<dd>This fetches the XML response from the validator in order to provide information for the errors method. You should set this to true if you intend to use the errors method.</dd> 
<dt>proxy</dt> 
<dd>An HTTP proxy to use when communicating with the validation service.</dd> 
<dt>output</dt> 
<dd>Controls which output format is used. Can be either xml or soap12. <p>The default is soap12 as the XML format is deprecated and is likely to be removed in the future.</p> <p>The default will always work so unless you're using a locally installed Validator you can safely ignore this.</p> </dd>
</dl> <h3>validate</h3>
<pre>    $v-&gt;validate( 'http:://www.example.com/' );
</pre>
<p>Validate a URI. Returns 0 if the validation fails (e.g if the validator cannot be reached), otherwise 1.</p> <h3>validate_file</h3>
<pre>    $v-&gt;validate_file( './file.html' );
</pre>
<p>Validate a file by uploading it to the W3C Validator. NB This has only been tested on a Linux box so may not work on non unix machines.</p> <h3>validate_markup</h3>
<pre>    $v-&gt;validate_markup( $markup );
</pre>
<p>Validate a scalar containing HTML.</p> <h3>Alternate interface</h3>
<p>You can also pass a hash in to specify what you wish to validate. This is provided to ensure compatibility with the CSS validator module.</p>

<pre>        $v-&gt;validate( uri =&gt; 'http://example.com/' );
        $v-&gt;validate( string =&gt; $markup );
        $v-&gt;validate( file =&gt; './file.html' );
</pre> <h3>is_valid</h3>
<pre>    $v-&gt;is_valid;
</pre>
<p>Returns true (1) if the URI validated otherwise 0.</p> <h3>uri</h3>
<pre>    $v-&gt;uri();
</pre>
<p>Returns the URI of the last page on which validation succeeded.</p> <h3>num_errors</h3>
<pre>    $num_errors = $v-&gt;num_errors();
</pre>
<p>Returns the number of errors that the validator encountered.</p> <h3>errorcount</h3>
<p>Synonym for num_errors. There to match CSS Validator interface.</p> <h3>warningcount</h3>
<pre>    $num_errors = $v-&gt;warningcount();
</pre>
<p>Returns the number of warnings that the validator encountered.</p> <h3>errors</h3>
<pre>    $errors = $v-&gt;errors();
    
    foreach my $err ( @$errors ) {
        printf(&quot;line: %s, col: %s\n\terror: %s\n&quot;, 
                $err-&gt;line, $err-&gt;col, $err-&gt;msg);
    }
</pre>
<p>Returns an array ref of WebService::Validator::HTML::W3C::Error objects. These have line, col and msg methods that return a line number, a column in that line and the error that occurred at that point.</p>
<p>Note that you need XML::XPath for this to work and you must have initialised WebService::Validator::HTML::W3C with the detailed option. If you have not set the detailed option a warning will be issued, the detailed option will be set and a second request made to the validator in order to fetch the required information.</p>
<p>If there was a problem processing the detailed information then this method will return 0.</p> <h3>warnings</h3>
<pre>    $warnings = $v-&gt;warnings();
</pre>
<p>Works exactly the same as errors only returns an array ref of WebService::Validator::HTML::W3C::Warning objects. In all other respects it's the same.</p> <h3>validator_error</h3>
<pre>    $error = $v-&gt;validator_error();
</pre>
<p>Returns a string indicating why validation may not have occurred. This is not the reason that a webpage was invalid. It is the reason that no meaningful information about the attempted validation could be obtained. This is most likely to be an HTTP error</p>
<p>Possible values are:</p>
<dl> 
<dt>You need to supply a URI to validate</dt> 
<dd>You didn't pass a URI to the validate method</dd> 
<dt>You need to supply a URI with a scheme</dt> 
<dd>The URI you passed to validate didn't have a scheme on the front. The W3C validator can't handle URIs like www.example.com but instead needs URIs of the form http://www.example.com/.</dd> 
<dt>Not a W3C Validator or Bad URI</dt> 
<dd>The URI did not return the headers that WebService::Validator::HTML::W3C relies on so it is likely that there is not a W3C Validator at that URI. The other possibility is that it didn't like the URI you provided. Sadly the Validator doesn't give very useful feedback on this at the moment.</dd> 
<dt>Could not contact validator</dt> 
<dd>WebService::Validator::HTML::W3C could not establish a connection to the URI.</dd> 
<dt>Did not get a sensible result from the validator</dt> 
<dd>Should never happen and most likely indicates a problem somewhere but on the off chance that WebService::Validator::HTML::W3C is unable to make sense of the response from the validator you'll get this error.</dd> 
<dt>Result format does not appear to be SOAP|XML</dt> 
<dd>If you've asked for detailed results and the reponse from the validator isn't in the expected format then you'll get this error. Most likely to happen if you ask for SOAP output from a validator that doesn't support that format.</dd> 
<dt>You need to provide a uri, string or file to validate</dt> 
<dd>You've passed in a hash ( or in fact more than one argument ) to validate but the hash does not contain one of the three expected keys.</dd>
</dl> <h3>validator_uri</h3>
<pre>    $uri = $v-&gt;validator_uri();
    $v-&gt;validator_uri('http://validator.w3.org/check');
</pre>
<p>Returns or sets the URI of the validator to use. Please note that you need to use the full path to the validator cgi.</p> <h3>http_timeout</h3>
<pre>    $timeout = $v-&gt;http_timeout();
    $v-&gt;http_timeout(10);
</pre>
<p>Returns or sets the timeout for the HTTP request.</p> <h2>OTHER MODULES</h2>
<p>Please note that there is also an official W3C module that is part of the W3C::LogValidator distribution. However that module is not very useful outside the constraints of that package. WebService::Validator::HTML::W3C is meant as a more general way to access the W3C Validator.</p>
<p>HTML::Validator uses nsgmls to validate against the W3Cs DTDs. You have to fetch the relevant DTDs and so on.</p>
<p>There is also the HTML::Parser based HTML::Lint which mostly checks for known tags rather than XML/HTML validity.</p>
<p>WebService::Validator::CSS::W3C provides the same functionality as this module for the W3C's CSS validator.</p> <h2>IMPORTANT</h2>
<p>This module is not in any way associated with the W3C so please do not report any problems with this module to them. Also please remember that the online Validator is a shared resource so do not abuse it. This means sleeping between requests. If you want to do a lot of testing against it then please consider downloading and installing the Validator software which is available from the W3C. Debian testing users will also find that it is available via apt-get.</p> <h2>BUGS</h2>
<p>While the interface to the Validator is fairly stable it may be updated. I will endeavour to track any changes with this module so please check on CPAN for new versions if you find things break. Also note that this module is only guaranteed to work with the currently stable version of the validator. It will most likely work with any Beta versions but don't rely on it.</p>
<p>If in doubt please try and run the test suite before reporting bugs. Note that in order to run tests against the validator service you will need to have a connection to the internet and also set an environment variable called TEST_AUTHOR.</p>
<p>That said I'm very happy to hear about bugs. All the more so if they come with patches ;).</p>
<p>Please use &lt;http://rt.cpan.org/&gt; for filing bug reports, and indeed feature requests. The code can also be found on github &lt;https://github.com/struan/webservice-validator-html-w3c&gt;.</p> <h2>THANKS</h2>
<p>To the various people on the code review ladder mailing list who provided useful suggestions.</p>
<p>Carl Vincent provided a patch to allow for proxy support.</p>
<p>Chris Dolan provided a patch to allow for custom user agents.</p>
<p>Matt Ryder provided a patch for support of the explanations in the SOAP output.</p> <h2>SUPPORT</h2>
<p>author email or via &lt;http://rt.cpan.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Struan Donald &lt;struan@cpan.org&gt;</p>
<p>&lt;http://www.exo.org.uk/code/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2008 Struan Donald. All rights reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>

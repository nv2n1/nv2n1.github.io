---
title: "Data::Validate::URI(3)"
name: "data-validate-uri"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-validate-uri/"
description: "Data::Validate::URI – common url validation methods"
---

<p>Data::Validate::URI – common url validation methods</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Validate::URI qw(is_uri);
  
  if(is_uri($suspect)){
        print "Looks like an URI\n";
  } else {
        print "Not a URI\n";
  }
  # or as an object
  my $v = Data::Validate::URI-&gt;new();
  
  die "not a URI" unless ($v-&gt;is_uri('foo'));</code></pre><h2>DESCRIPTION</h2>
<p>This module collects common URI validation routines to make input validation, and untainting easier and more readable.</p>
<p>All functions return an untainted value if the test passes, and undef if it fails. This means that you should always check for a defined status explicitly. Don't assume the return will be true.</p>
<p>The value to test is always the first (and often only) argument.</p>
<p>There are a number of other URI validation modules out there as well (see below.) This one focuses on being fast, lightweight, and relatively 'real-world'. i.e. it's good if you want to check user input, and don't need to parse out the URI/URL into chunks.</p>
<p>Right now the module focuses on HTTP URIs, since they're arguably the most common. If you have a specialized scheme you'd like to have supported, let me know.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>new</b> - constructor for OO usage</dt> 
<dd> <pre>  new(%options);
    </pre> </dd>
</dl> <dl> 
<dt><i>Description</i></dt> 
<dd>Returns a Data::Validator::URI object. This lets you access all the validator function calls as methods without importing them into your namespace or using the clumsy <b>Data::Validate::URI::function_name()</b> format.</dd> 
<dt><i>Arguments</i></dt> 

</dl> <dl> 
<dt>%options</dt> 
<dd>Options to be passed into the underlying Data::Validate::Domain module</dd>
</dl> 
<dl> 
<dt><i>Returns</i></dt> 
<dd>Returns a Data::Validate::URI object</dd>
</dl> 
<dl> 
<dt><b>is_uri</b> - is the value a well-formed uri?</dt> 
<dd> <pre>  is_uri($value);
    </pre> </dd>
</dl> <dl> 
<dt><i>Description</i></dt> 
<dd>Returns the untainted URI if the test value appears to be well-formed. Note that you may really want one of the more practical methods like is_http_uri or is_https_uri, since the URI standard (RFC 3986) allows a lot of things you probably don't want.</dd> 
<dt><i>Arguments</i></dt> 

</dl> <dl> 
<dt>$value</dt> 
<dd>The potential URI to test.</dd>
</dl> 
<dl> 
<dt><i>Returns</i></dt> 
<dd>Returns the untainted URI on success, undef on failure.</dd> 
<dt><i>Notes, Exceptions, &amp; Bugs</i></dt> 
<dd>This function does not make any attempt to check whether the URI is accessible or 'makes sense' in any meaningful way. It just checks that it is formatted correctly.</dd>
</dl> 
<dl> 
<dt><b>is_http_uri</b> - is the value a well-formed HTTP uri?</dt> 
<dd> <pre>  is_http_uri($value, \%options);
    </pre> </dd>
</dl> <dl> 
<dt><i>Description</i></dt> 
<dd>Specialized version of <b>is_uri()</b> that only likes http:// urls. As a result, it can also do a much more thorough job validating. Also, unlike <b>is_uri()</b> it is more concerned with only allowing real-world URIs through. Things like relative hostnames are allowed by the standards, but probably aren't wise. Conversely, null paths aren't allowed per RFC 2616 (should be '/' instead), but are allowed by this function. <p>This function only works for fully-qualified URIs. /bob.html won't work. See RFC 3986 for the appropriate method to turn a relative URI into an absolute one given its context.</p> <p>Returns the untainted URI if the test value appears to be well-formed.</p> <p>Note that you probably want to either call this in combo with <b>is_https_uri()</b>. i.e.</p> <p>print &quot;Good&quot; if(is_http_uri($uri) || is_https_uri($uri));</p> <p>or use the convenience method is_web_uri which is equivalent and faster, because it does the work only once.</p> </dd> 
<dt><i>Arguments</i></dt> 

</dl> <dl> 
<dt>$value</dt> 
<dd>The potential URI to test.</dd> 
<dt>\%options</dt> 
<dd>Options to be passed into the underlying Data::Validate::Domain module. If called as a method, the options are ignored.</dd>
</dl> 
<dl> 
<dt><i>Returns</i></dt> 
<dd>Returns the untainted URI on success, undef on failure.</dd> 
<dt><i>Notes, Exceptions, &amp; Bugs</i></dt> 
<dd>This function does not make any attempt to check whether the URI is accessible or 'makes sense' in any meaningful way. It just checks that it is formatted correctly.</dd>
</dl> 
<dl> 
<dt><b>is_https_uri</b> - is the value a well-formed HTTPS uri?</dt> 
<dd> <pre>  is_https_uri($value. \%options);
    </pre> </dd>
</dl> <dl> 
<dt><i>Description</i></dt> 
<dd>See <b>is_http_uri()</b> for details. This version only likes the https URI scheme. Otherwise it's identical to <b>is_http_uri()</b></dd> 
<dt><i>Arguments</i></dt> 

</dl> <dl> 
<dt>$value</dt> 
<dd>The potential URI to test.</dd> 
<dt>\%options</dt> 
<dd>Options to be passed into the underlying Data::Validate::Domain module. If called as a method, the options are ignored.</dd>
</dl> 
<dl> 
<dt><i>Returns</i></dt> 
<dd>Returns the untainted URI on success, undef on failure.</dd> 
<dt><i>Notes, Exceptions, &amp; Bugs</i></dt> 
<dd>This function does not make any attempt to check whether the URI is accessible or 'makes sense' in any meaningful way. It just checks that it is formatted correctly.</dd>
</dl> 
<dl> 
<dt><b>is_web_uri</b> - is the value a well-formed HTTP or HTTPS uri?</dt> 
<dd> <pre>  is_web_uri($value, \%options);
    </pre> </dd>
</dl> <dl> 
<dt><i>Description</i></dt> 
<dd>This is just a convinience method that combines is_http_uri and is_https_uri to accept most common real-world URLs. But it's faster, because it does the work only once.</dd> 
<dt><i>Arguments</i></dt> 

</dl> <dl> 
<dt>$value</dt> 
<dd>The potential URI to test.</dd> 
<dt>\%options</dt> 
<dd>Options to be passed into the underlying Data::Validate::Domain module. If called as a method, the options are ignored.</dd>
</dl> 
<dl> 
<dt><i>Returns</i></dt> 
<dd>Returns the untainted URI on success, undef on failure.</dd> 
<dt><i>Notes, Exceptions, &amp; Bugs</i></dt> 
<dd>This function does not make any attempt to check whether the URI is accessible or 'makes sense' in any meaningful way. It just checks that it is formatted correctly.</dd>
</dl> 
<dl> 
<dt><b>is_tel_uri</b> - is the value a well-formed telephone uri?</dt> 
<dd> <pre>  is_tel_uri($value);
    </pre> </dd>
</dl> <dl> 
<dt><i>Description</i></dt> 
<dd>Specialized version of <b>is_uri()</b> that only likes tel: urls. As a result, it can also do a much more thorough job validating according to RFC 3966. <p>Returns the untainted URI if the test value appears to be well-formed.</p> </dd> 
<dt><i>Arguments</i></dt> 

</dl> <dl> 
<dt>$value</dt> 
<dd>The potential URI to test.</dd>
</dl> 
<dl> 
<dt><i>Returns</i></dt> 
<dd>Returns the untainted URI on success, undef on failure.</dd> 
<dt><i>Notes, Exceptions, &amp; Bugs</i></dt> 
<dd>This function does not make any attempt to check whether the URI is accessible or 'makes sense' in any meaningful way. It just checks that it is formatted correctly.</dd>
</dl>  <h2>SEE ALSO</h2>
<p>URI, RFC 3986, RFC 3966, RFC 4694, RFC 4759, RFC 4904</p> <h2>AUTHOR</h2>
<p>Richard Sonnen &lt;<i>sonnen@richardsonnen.com</i>&gt;.</p>
<p>is_tel_uri by David Dick &lt;<i>ddick@cpan.org</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005 Richard Sonnen. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

---
title: "Data::Validate::Email(3)"
name: "data-validate-email"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-validate-email/"
description: "Data::Validate::Email – common email validation methods"
---

<p>Data::Validate::Email – common email validation methods</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Validate::Email qw(is_email is_email_rfc822);
  
  if(is_email($suspect)){
        print "Looks like an email address\n";
  } elsif(is_email_rfc822($suspect)){
        print "Doesn't much look like an email address, but passes rfc822\n";
  } else {
        print "Not an email address\n";
  }
  # or as an object
  my $v = Data::Validate::Email-&gt;new();
  
  die "not an email" unless ($v-&gt;is_email('foo'));</code></pre><h2>DESCRIPTION</h2>
<p>This module collects common email validation routines to make input validation, and untainting easier and more readable.</p>
<p>All functions return an untainted value if the test passes, and undef if it fails. This means that you should always check for a defined status explicitly. Don't assume the return will be true. (e.g. is_username('0'))</p>
<p>The value to test is always the first (and often only) argument.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>new</b> - constructor for OO usage</dt> 
<dd> <pre>  new([\%opts]);
    </pre> </dd>
</dl> <dl> 
<dt><i>Description</i></dt> 
<dd>Returns a Data::Validator::Email object. This lets you access all the validator function calls as methods without importing them into your namespace or using the clumsy <b>Data::Validate::Email::function_name()</b> format.</dd> 
<dt><i>Arguments</i></dt> 
<dd>An optional hash reference is retained and passed on to other function calls in the Data::Validate module series. This module does not utilize the extra data, but some child calls do. See Data::Validate::Domain for an example.</dd> 
<dt><i>Returns</i></dt> 
<dd>Returns a Data::Validate::Email object</dd>
</dl> 
<dl> 
<dt><b>is_email</b> - is the value a well-formed email address?</dt> 
<dd> <pre>  is_email($value);
    </pre> </dd>
</dl> <dl> 
<dt><i>Description</i></dt> 
<dd>Returns the untainted address if the test value appears to be a well-formed email address. This method tries to match real-world addresses, rather than trying to support everything that rfc822 allows. (see is_email_rfc822 if you want the more permissive behavior.) <p>In short, it pretty much looks for something@something.tld. It does not understand real names (&quot;bob smith&quot; &lt;bsmith@test.com&gt;), or other comments. It will not accept partially-qualified addresses ('bob', or 'bob@machine')</p> </dd> 
<dt><i>Arguments</i></dt> 

</dl> <dl> 
<dt>$value</dt> 
<dd>The potential address to test.</dd>
</dl> 
<dl> 
<dt><i>Returns</i></dt> 
<dd>Returns the untainted address on success, undef on failure.</dd> 
<dt><i>Notes, Exceptions, &amp; Bugs</i></dt> 
<dd>This function does not make any attempt to check whether an address is genuinely deliverable. It only looks to see that the format is email-like. <p>The function accepts an optional hash reference as a second argument to change the validation behavior. It is passed on unchanged to Neil Neely's <b>Data::Validate::Domain::is_domain()</b> function. See that module's documentation for legal values.</p> </dd>
</dl> 
<dl> 
<dt><b>is_email_rfc822</b> - does the value look like an RFC 822 address?</dt> 
<dd> <pre>  is_email_rfc822($value);
    </pre> </dd>
</dl> <dl> 
<dt><i>Description</i></dt> 
<dd>Returns the untainted address if the test value appears to be a well-formed email address according to RFC822. Note that the standard allows for a wide variety of address formats, including ones with real names and comments. <p>In most cases you probably want to use <b>is_email()</b> instead. This one will accept things that you probably aren't expecting ('foo@bar', for example.)</p> </dd> 
<dt><i>Arguments</i></dt> 

</dl> <dl> 
<dt>$value</dt> 
<dd>The potential address to test.</dd>
</dl> 
<dl> 
<dt><i>Returns</i></dt> 
<dd>Returns the untainted address on success, undef on failure.</dd> 
<dt><i>Notes, Exceptions, &amp; Bugs</i></dt> 
<dd>This check uses Email::Address::XS module to do its validation. <p>The function does not make any attempt to check whether an address is genuinely deliverable. It only looks to see that the format is email-like.</p> </dd>
</dl> 
<dl> 
<dt><b>is_domain</b> - does the value look like a domain name?</dt> 
<dd> <pre>  is_domain($value);
    </pre> </dd>
</dl> <dl> 
<dt><i>Description</i></dt> 
<dd>Returns the untainted domain if the test value appears to be a well-formed domain name. This test uses the same logic as <b>is_email()</b>, rather than the somewhat more permissive pattern specified by RFC822.</dd> 
<dt><i>Arguments</i></dt> 

</dl> <dl> 
<dt>$value</dt> 
<dd>The potential domain to test.</dd>
</dl> 
<dl> 
<dt><i>Returns</i></dt> 
<dd>Returns the untainted domain on success, undef on failure.</dd> 
<dt><i>Notes, Exceptions, &amp; Bugs</i></dt> 
<dd>The function does not make any attempt to check whether a domain is actually exists. It only looks to see that the format is appropriate. <p>As of version 0.03, this is a direct pass-through to Neil Neely's <b>Data::Validate::Domain::is_domain()</b> function.</p> <p>The function accepts an optional hash reference as a second argument to change the validation behavior. It is passed on unchanged to Neil Neely's <b>Data::Validate::Domain::is_domain()</b> function. See that module's documentation for legal values.</p> </dd>
</dl> 
<dl> 
<dt><b>is_username</b> - does the value look like a username?</dt> 
<dd> <pre>  is_username($value);
    </pre> </dd>
</dl> <dl> 
<dt><i>Description</i></dt> 
<dd>Returns the untainted username if the test value appears to be a well-formed username. More specifically, it tests to see if the value is legal as the username component of an email address as defined by <b>is_email()</b>. Note that this definition is more restrictive than the one in RFC822.</dd> 
<dt><i>Arguments</i></dt> 

</dl> <dl> 
<dt>$value</dt> 
<dd>The potential username to test.</dd>
</dl> 
<dl> 
<dt><i>Returns</i></dt> 
<dd>Returns the untainted username on success, undef on failure.</dd> 
<dt><i>Notes, Exceptions, &amp; Bugs</i></dt> 
<dd>The function does not make any attempt to check whether a username actually exists on your system. It only looks to see that the format is appropriate.</dd>
</dl>  <h2>AUTHOR</h2>
<p>Richard Sonnen &lt;<i>sonnen@richardsonnen.com</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 Richard Sonnen. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

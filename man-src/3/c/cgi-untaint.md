---
title: "CGI::Untaint(3)"
name: "cgi-untaint"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-untaint/"
description: "CGI::Untaint – process CGI input parameters"
---

<p>CGI::Untaint – process CGI input parameters</p> <h2>SYNOPSIS</h2>
<pre><code>  use CGI::Untaint;
  my $q = new CGI;
  my $handler = CGI::Untaint-&gt;new( $q-&gt;Vars );
  my $handler2 = CGI::Untaint-&gt;new({
        INCLUDE_PATH =&gt; 'My::Untaint',
  }, $apr-&gt;parms);
  my $name     = $handler-&gt;extract(-as_printable =&gt; 'name');
  my $homepage = $handler-&gt;extract(-as_url =&gt; 'homepage');
  my $postcode = $handler-&gt;extract(-as_postcode =&gt; 'address6');
  # Create your own handler...
  package MyRecipes::CGI::Untaint::legal_age;
  use base 'CGI::Untaint::integer';
  sub is_valid { 
    shift-&gt;value &gt; 21;
  }
  package main;
  my $age = $handler-&gt;extract(-as_legal_age =&gt; 'age');</code></pre><h2>DESCRIPTION</h2>
<p>Dealing with large web based applications with multiple forms is a minefield. It's often hard enough to ensure you validate all your input at all, without having to worry about doing it in a consistent manner. If any of the validation rules change, you often have to alter them in many different places. And, if you want to operate taint-safe, then you're just adding even more headaches.</p>
<p>This module provides a simple, convenient, abstracted and extensible manner for validating and untainting the input from web forms.</p>
<p>You simply create a handler with a hash of your parameters (usually $q-&gt;Vars), and then iterate over the fields you wish to extract, performing whatever validations you choose. The resulting variable is guaranteed not only to be valid, but also untainted.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>  my $handler  = CGI::Untaint-&gt;new( $q-&gt;Vars );
  my $handler2 = CGI::Untaint-&gt;new({
        INCLUDE_PATH =&gt; 'My::Untaint',
  }, $apr-&gt;parms);
</pre>
<p>The simplest way to contruct an input handler is to pass a hash of parameters (usually $q-&gt;Vars) to <b>new()</b>. Each parameter will then be able to be extracted later by calling an <b>extract()</b> method on it.</p>
<p>However, you may also pass a leading reference to a hash of configuration variables.</p>
<p>Currently the only such variable supported is 'INCLUDE_PATH', which allows you to specify a local path in which to find extraction handlers. See &quot;LOCAL EXTRACTION HANDLERS&quot;.</p> <h2>METHODS</h2> <h3>extract</h3>
<pre>  my $homepage = $handler-&gt;extract(-as_url =&gt; 'homepage');
  my $state = $handler-&gt;extract(-as_us_state =&gt; 'address4');
  my $state = $handler-&gt;extract(-as_like_us_state =&gt; 'address4');
</pre>
<p>Once you have constructed your Input Handler, you call the 'extract' method on each piece of data with which you are concerned.</p>
<p>The takes an -as_whatever flag to state what type of data you require. This will check that the input value correctly matches the required specification, and return an untainted value. It will then call the <b>is_valid()</b> method, where applicable, to ensure that this doesn't just _look_ like a valid value, but actually is one.</p>
<p>If you want to skip this stage, then you can call -as_like_whatever which will perform the untainting but not the validation.</p> <h3>error</h3>
<pre>  my $error = $handler-&gt;error;
</pre>
<p>If the validation failed, this will return the reason why.</p> <h2>LOCAL EXTRACTION HANDLERS</h2>
<p>As well as as the handlers supplied with this module for extracting data, you may also create your own. In general these should inherit from 'CGI::Untaint::object', and must provide an '_untaint_re' method which returns a compiled regular expression, suitably bracketed such that $1 will return the untainted value required.</p>
<p>e.g. if you often extract single digit variables, you could create</p>

<pre>  package My::Untaint::digit;
  use base 'CGI::Untaint::object';
  sub _untaint_re { qr/^(\d)$/ }
  1;
</pre>
<p>You should specify the path 'My::Untaint' in the INCLUDE_PATH configuration option. (See <b>new()</b> above.)</p>
<p>When <b>extract()</b> is called CGI::Untaint will also check to see if you have an <b>is_valid()</b> method also, and if so will run this against the value extracted from the regular expression (available as $self-&gt;value).</p>
<p>If this returns a true value, then the extracted value will be returned, otherwise we return undef.</p>
<p><b>is_valid()</b> can also modify the value being returned, by assigning <br/> $self-&gt;value($new_value)</p>
<p>e.g. in the above example, if you sometimes need to ensure that the digit extracted is prime, you would supply:</p>

<pre>  sub is_valid { (1 x shift-&gt;value) !~ /^1?$|^(11+?)\1+$/ };
</pre>
<p>Now, when users call <b>extract()</b>, it will also check that the value is <b>valid()</b>, i.e. prime:</p>

<pre>  my $number = $handler-&gt;extract(-as_digit =&gt; 'value');
</pre>
<p>A user wishing to skip the validation, but still ensure untainting can call</p>

<pre>  my $number = $handler-&gt;extract(-as_like_digit =&gt; 'value');
</pre> <h3>Test::CGI::Untaint</h3>
<p>If you create your own local handlers, then you may wish to explore Test::CGI::Untaint, available from the CPAN. This makes it very easy to write tests for your handler. (Thanks to Profero Ltd.)</p> <h2>AVAILABLE HANDLERS</h2>
<p>This package comes with the following simplistic handlers:</p>

<pre>  printable  - a printable string
  integer    - an integer
  hex        - a hexadecimal number (as a string)
</pre>
<p>To really make this work for you you either need to write, or download from CPAN, other handlers. Some of the handlers available on CPAN include:</p>

<pre>  asin         - an Amazon ID
  boolean      - boolean value
  country      - a country code or name
  creditcard   - a credit card number
  date         - a date (into a Date::Simple)
  datetime     - a date (into a DateTime)
  email        - an email address
  hostname     - a DNS host name
  html         - sanitized HTML
  ipaddress    - an IP address
  isbn         - an ISBN
  uk_postcode  - a UK Postcode
  url          - a URL
  zipcode      - a US zipcode
</pre> <h2>BUGS</h2>
<p>None known yet.</p> <h2>SEE ALSO</h2>
<p>CGI. perlsec. Test::CGI::Untaint.</p> <h2>AUTHOR</h2>
<p>Tony Bowden</p> <h2>BUGS and QUERIES</h2>
<p>Please direct all correspondence regarding this module to: <br/> bug-CGI-Untaint@rt.cpan.org</p> <h2>COPYRIGHT and LICENSE</h2>
<p>Copyright (C) 2001-2005 Tony Bowden. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

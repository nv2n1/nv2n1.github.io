---
title: "CGI::Application::Plugin::Authentication::Driver(3)"
name: "cgi-application-plugin-authentication-driver"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-authentication-driver/"
description: "CGI::Application::Plugin::Authentication::Driver – Base module for building driver classes for CGI::Application::Plugin::Authentication"
---

<p>CGI::Application::Plugin::Authentication::Driver – Base module for building driver classes for CGI::Application::Plugin::Authentication</p> <h2>SYNOPSIS</h2>
<pre><code> package CGI::Application::Plugin::Authentication::Driver::MyDriver;
 use base qw(CGI::Application::Plugin::Authentication::Driver);
  sub verify_credentials {
      my $self = shift;
      my @credentials = @_;
      if ( &gt;&gt;&gt; Validate Credentials &lt;&lt;&lt; ) {
          return $credentials[0];
      }
      return;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module is a base class for all driver classes for the CGI::Application::Plugin::Authentication plugin. Each driver class is required to provide only one method to validate the given credentials. Normally only two credentials will be passed in (username and password), but you can configure the plugin to handle any number of credentials (for example you may require the user to enter a group name, or domain name as well as a username and password).</p> <h2>FIELD FILTERS</h2>
<p>It is quite common for passwords to be stored using some form of one way encryption. Unix crypt being the old standard in the Unix community, however MD5 or SHA1 hashes are more popular today. In order to simplify the validation routines some methods have been provided to help test these passwords. When configuring a Driver (and if the driver supports it), you can specify which fields are encoded, and which method is used for the encoding by specifying a filter on the field in question.</p>

<pre> CREDENTIALS =&gt; ['authen_username', 'authen_password'],
 DRIVERS     =&gt; [ 'DBI',
                    DSN         =&gt; '...',
                    TABLE       =&gt; 'users',
                    CONSTRAINTS =&gt; {
                        username       =&gt; '__CREDENTIAL_1__',
                        'MD5:password' =&gt; '__CREDENTIAL_2__',
                    }
                ],
</pre>
<p>Here we are saying that the password field is encoded using an MD5 hash, and should be checked accordingly.</p> <h3>Filter options</h3>
<p>Some of the filters may have multiple forms. For example there are three forms of MD5 hashes: binary, base64 and hex. You can specify these extra options by using an underscore to separate it from the filter name.</p>

<pre> 'MD5_base64:password'
</pre> <h3>Chained Filters</h3>
<p>it is possible to chain multiple filters. This can be useful if your MD5 strings are stored in hex format. Hex numbers are case insensitive, so the may be stored in either upper or lower case. To make this consistent, you can MD5 encode the password first, and then upper case the results. The filters are applied from the inside out:</p>

<pre> 'uc:MD5_hex:password'
</pre> <h3>Custom Filters</h3>
<p>If your field is encoded using a custom technique, then you can provide a custom filter function. This can be be done by providing a FILTERS option that contains a hash of filter subroutines that are keyed by their name. You can then use the filter name on any of the fields as if it was a builtin filter.</p>

<pre> CREDENTIALS =&gt; ['authen_username', 'authen_password'],
 DRIVERS     =&gt; [ 'DBI', 
                    DSN      =&gt; '...',
                    TABLE    =&gt; 'users',
                    CONSTRAINTS =&gt; {
                        username         =&gt; '__CREDENTIAL_1__',
                        'rot13:password' =&gt; '__CREDENTIAL_2__',
                    }
                    FILTERS =&gt; { rot13 =&gt; \&amp;rot13_filter },
                ],
 sub rot13_filter {
     my $param = shift;
     my $value = shift;
     $value =~ tr/A-Za-z/N-ZA-Mn-za-m/;
     return $value;
 }
</pre>
<p>Please see the documentation for the driver that you are using to make sure that it supports encoded fields.</p> <h3>Builtin Filters</h3>
<p>Here is a list of the filters that are provided with this module:</p>
<dl> 
<dt>crypt - provided by perl &quot;crypt&quot; function</dt> 
 
<dt>MD5 - requires Digest::MD5</dt> 
 
<dt>SHA1 - requires Digest::SHA1</dt> 
 
<dt>uc - provided by the perl &quot;uc&quot; function</dt> 
 
<dt>lc - provided by the perl &quot;lc&quot; function</dt> 
 
<dt>trim - removed whitespace from the start and end of the field</dt> 

</dl> <h2>METHODS</h2> <h3>new</h3>
<p>This is a constructor that can create a new Driver object. It requires an Authentication object as its first parameter, and any number of other parameters that will be used as options depending on which Driver object is being created. You shouldn't need to call this as the Authentication plugin takes care of creating Driver objects.</p> <h3>initialize</h3>
<p>This method will be called right after a new Driver object is created. So any startup customizations can be dealt with here.</p> <h3>options</h3>
<p>This will return a list of options that were provided when this driver was configured by the user.</p> <h3>authen</h3>
<p>This will return the underlying CGI::Application::Plugin::Authentication object. In most cases it will not be necessary to access this.</p> <h3>find_option</h3>
<p>This method will search the Driver options for a specific key and return the value it finds.</p> <h3>verify_credentials</h3>
<p>This method needs to be provided by the driver class. It needs to be an object method that accepts a list of credentials, and will verify that the credentials are valid, and return a username that will be used to identify this login (usually you will just return the value of the first credential, however you are not bound to that)..</p> <h3>filter</h3>
<p>This method can be used to filter a field (usually password fields) using a number of standard or custom encoding techniques. See the section on Builtin Filters above to see what filters are available When using a custom filter, you will need to provide a FILTERS option in the configuration of the DRIVER (See the section on FIELD FILTERS above for an example). By default, if no filter is specified, it is returned as is. This means that you can run all fields through this function even if they don't have any filters to simplify the driver code.</p>

<pre> my $filtered = $self-&gt;filter('MD5_hex:password', 'foobar');
 - or -
 # custom filter
 my $filtered = $self-&gt;filter('foobar:password', 'foo');
 - or -
 # effectively a noop
 my $filtered = $self-&gt;filter('username', 'foo');
</pre> <h3>check_filtered</h3>
<p>This method can be used to test filtered fields (usually password fields) against a number of standard or custom encoding techniques. The following encoding techniques are provided: plain, MD5, SHA1, crypt. When using a custom encoder, you will need to provide it in the configuration of the DRIVERS (See the section on ENCODED PASSWORDS above for an example). By default, if no encoding is specified, it is assumed to be 'plain'. This means that you can run all fields through this function even if they don't have any encoding to simplify the driver code.</p>

<pre> my $verified = $self-&gt;check_filtered('MD5:password', 'foobar', 'OFj2IjCsPJFfMAxmQxLGPw');
 - or -
 # custom encoder
 my $verified = $self-&gt;check_filtered('foobar:password', 'foo', 'bar');
 - or -
 # a field that isn't filtered (effectively just checks for equality on second and third args)
 my $verified = $self-&gt;check_filtered('username', 'foobar', 'foobar');
 my $verified = $self-&gt;check_filtered('plain:username', 'foobar', 'foobar');
</pre> <h3>strip_field_names</h3>
<p>This method will take a field name (or list of names) and strip off the leading encoding type. For example if you passed in 'MD5:password' the method would return 'password'.</p>

<pre> my $fieldname = $self-&gt;strip_field_names('MD5:password');
</pre> <h2>SEE ALSO</h2>
<p>CGI::Application::Plugin::Authentication, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Cees Hek &lt;ceeshek@gmail.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005, SiteSuite. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>

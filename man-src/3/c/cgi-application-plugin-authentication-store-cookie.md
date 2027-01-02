---
title: "CGI::Application::Plugin::Authentication::Store::Cookie(3)"
name: "cgi-application-plugin-authentication-store-cookie"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-authentication-store-cookie/"
description: "CGI::Application::Plugin::Authentication::Store::Cookie – Cookie based Store"
---

<p>CGI::Application::Plugin::Authentication::Store::Cookie – Cookie based Store</p> <h2>SYNOPSIS</h2>
<pre><code> use base qw(CGI::Application);
 use CGI::Application::Plugin::Session;
 use CGI::Application::Plugin::Authentication;
  __PACKAGE__-&gt;authen-&gt;config(
        STORE =&gt; ['Cookie', SECRET =&gt; "Shhh, don't tell anyone", NAME =&gt; 'CAPAUTH_DATA', EXPIRY =&gt; '+1y'],
  );</code></pre><h2>DESCRIPTION</h2>
<p>This module uses a cookie to store authentication information across multiple requests. It works by creating a cookie that contains the information we would like to store (like the name of the user that is currently authenticated), and then base64 encoding the data. In order to ensure that the information is not manipulated by the end-user, we include a CRC checksum that is generated along with our secret. Since the user does not know the value of the secret, they will not be able to recreate the checksum if they change some of the values, so we will be able to tell if the information in the cookie has been manipulated.</p> <h2>THE SECRET</h2> <h3>Choosing a good secret</h3>
<p>An easy way to generate a relatively good secret is to run the following perl snippet:</p>

<pre>  perl -MDigest::MD5=md5_base64 -l -e 'print md5_base64($$,time(),rand(9999))'
</pre>
<p>Just use the resulting string as your secret.</p> <h3>Configuring the secret</h3>
<p>There are three ways that you can provide a secret to the module:</p>
<dl> 
<dt>Hardcode the secret</dt> 
<dd>You can hardcode a secret right in the CGI::Application::Plugin::Authentication::Store::Cookie module, so that you don't have to remember to provide one every time you use the module. Just open the source in a text editor and look at the top of the file where it defines 'our $SECRET' and follow the instruction listed there.</dd> 
<dt>Provide the SECRET option when using the module</dt> 
<dd>You can also just provide the secret as an option when using the module using the SECRET parameter.  <pre>  __PACKAGE__-&gt;authen-&gt;config(
        STORE =&gt; ['Cookie', SECRET =&gt; &quot;Shhh, don't tell anyone&quot;],
  );
    </pre> </dd> 
<dt>Let the module choose a secret for you</dt> 
<dd>And lastly, if you forget to do either of these, the module will use the name of your application as the secret, but that is not a very good value to use, so a warning will be spit out everytime it uses this. This is the least desirable choice, and is only included as a last resort.</dd>
</dl> <h2>DEPENDENCIES</h2>
<p>This module requires the following modules to be available.</p>
<dl> 
<dt>MIME::Base64</dt> 
 
<dt>Digest::SHA</dt> 
 
<dt>CGI::Cookie</dt> 

</dl> <h2>METHODS</h2> <h3>fetch</h3>
<p>This method accepts a list of parameters and fetches them from the cookie data.</p> <h3>save</h3>
<p>This method accepts a hash of parameters and values and stores them in the cookie data.</p> <h3>delete</h3>
<p>This method accepts a list of parameters and deletes them from the cookie data.</p> <h3>initialize</h3>
<p>This method will check for an existing cookie, and decode the contents for later retrieval.</p> <h3>cookie_name</h3>
<p>This method will return the name of the cookie</p> <h2>SEE ALSO</h2>
<p>CGI::Application::Plugin::Authentication::Store, CGI::Application::Plugin::Authentication, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Cees Hek &lt;ceeshek@gmail.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005, SiteSuite. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>

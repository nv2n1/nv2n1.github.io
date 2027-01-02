---
title: "WWW::Facebook::API::Profile(3)"
name: "www-facebook-api-profile"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-facebook-api-profile/"
description: "WWW::Facebook::API::Profile – Facebook Profile"
---

<p>WWW::Facebook::API::Profile – Facebook Profile</p> <h2>SYNOPSIS</h2>
<pre><code>    use WWW::Facebook::API;</code></pre><h2>DESCRIPTION</h2>
<p>Methods for accessing profiles with WWW::Facebook::API</p> <h2>SUBROUTINES/METHODS</h2>
<dl> 
<dt>base</dt> 
<dd>Returns the WWW::Facebook::API base object.</dd> 
<dt>new</dt> 
<dd>Constructor.</dd> 
<dt>get_fbml( uid =&gt; $single_uid )</dt> 
<dd>The profile.getFBML method of the Facebook API.</dd> 
<dt>set_fbml( profile =&gt; $fbml_markup, uid =&gt; $single_uid, ... )</dt> 
<dd>The profile.setFBML method of the Facebook API.</dd> 
<dt>get_info( %params )</dt> 
<dd>The profile.getInfo method of the Facebook API. &quot;uid&quot; is the only required parameter.  <pre>        $client-&gt;profile-&gt;get_info( uid =&gt; 'user_id' );
    </pre> </dd> 
<dt>get_info_options( %params )</dt> 
<dd>The profile.getInfoOptions method of the Facebook API. &quot;field&quot; is the only required parameter.  <pre>        $client-&gt;profile-&gt;get_info_options( field =&gt; 'field_title' );
    </pre> </dd> 
<dt>set_info( %params )</dt> 
<dd>The profile.setInfo method of the Facebook API. All parameters are required.  <pre>        $client-&gt;profile-&gt;set_info(
                                                title           =&gt; 'title',
                                                type            =&gt; '1|5',
                                                info_fields =&gt; 'JSON',
                                                uid                     =&gt; 'user_id',
        );
    </pre> <p>The format for &quot;info_fields&quot; is described on the developer wiki: http://wiki.developers.facebook.com/index.php/Profile.setInfo</p> </dd> 
<dt>set_info_options( %params )</dt> 
<dd>The profile.setInfoOptions method of the Facebook API. &quot;field&quot; and &quot;options&quot; parameters are required.  <pre>    $client-&gt;profile-&gt;set_info_options(
                        field       =&gt; 'field_title',
                        options     =&gt; 'JSON',
    );
    </pre> <p>The format for &quot;options&quot; is described on the developer wiki: http://wiki.developers.facebook.com/index.php/Profile.setInfoOptions</p> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>WWW::Facebook::API::Profile requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>See WWW::Facebook::API</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-www-facebook-api@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>David Romano &quot;&lt;unobe@cpan.org&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2007-2010, David Romano &quot;&lt;unobe@cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>

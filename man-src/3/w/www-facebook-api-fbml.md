---
title: "WWW::Facebook::API::FBML(3)"
name: "www-facebook-api-fbml"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-facebook-api-fbml/"
description: "WWW::Facebook::API::FBML – Facebook Markup Language"
---

<p>WWW::Facebook::API::FBML – Facebook Markup Language</p> <h2>SYNOPSIS</h2>
<pre><code>    use WWW::Facebook::API;</code></pre><h2>DESCRIPTION</h2>
<p>Methods for updating FBML references with WWW::Facebook::API</p> <h2>SUBROUTINES/METHODS</h2>
<dl> 
<dt>base</dt> 
<dd>Returns the WWW::Facebook::API base object.</dd> 
<dt>new</dt> 
<dd>Constructor.</dd> 
<dt>delete_custom_tags( names =&gt; [@tag_names] )</dt> 
<dd>The fbml.deleteCustomTags method of the Facebook API.</dd> 
<dt>get_custom_tags( app_id =&gt; $id )</dt> 
<dd>The fbml.getCustomTags method of the Facebook API.</dd> 
<dt>register_custom_tags( tags =&gt; [@json_tags] )</dt> 
<dd>The fbml.registerCustomTags method of the Facebook API.</dd> 
<dt>set_ref_handle( handle =&gt; 'handleName', fbml =&gt; 'fbml' )</dt> 
<dd>The fbml.setRefHandle method of the Facebook API. See this page on the wiki: http://wiki.developers.facebook.com/index.php/Changing_profile_content</dd> 
<dt>refresh_img_src( url =&gt; $url )</dt> 
<dd>Request an image in Facebook's cache (at the given URL) be refreshed. See this page on the wiki: http://wiki.developers.facebook.com/index.php/Changing_profile_content</dd> 
<dt>refresh_ref_url( url =&gt; $url )</dt> 
<dd>Have Facebook call the given URL to generate the FBML. See this page on the wiki: http://wiki.developers.facebook.com/index.php/Changing_profile_content</dd> 
<dt>upload_native_strings ( %params )</dt> 
<dd>The fbml.uploadNativeStrings method of the Facebook API. &quot;native_strings&quot; is the only parameter required.  <pre>        $client-&gt;fbml-&gt;upload_native_strings(
                                                        native_strings =&gt; 'JSON'
        );
    </pre> <p>The format for &quot;native_strings&quot; is described on the developers wiki: http://wiki.developers.facebook.com/index.php/Fbml.uploadNativeStrings</p> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>WWW::Facebook::API::FBML requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>See WWW::Facebook::API</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-www-facebook-api@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>TSIBLEY &quot;&lt;tsibley@cpan.org&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, TSIBLEY &quot;&lt;tsibley@cpan.org&gt;&quot;. All rights reserved. Certain part copyright (c) 2010, David Romano &quot;&lt;unobe@cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>

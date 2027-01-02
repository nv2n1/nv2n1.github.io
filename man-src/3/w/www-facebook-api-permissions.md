---
title: "WWW::Facebook::API::Permissions(3)"
name: "www-facebook-api-permissions"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-facebook-api-permissions/"
description: "WWW::Facebook::API::Permissions – Facebook Permissions"
---

<p>WWW::Facebook::API::Permissions – Facebook Permissions</p> <h2>SYNOPSIS</h2>
<p>Implementation of the Facebook Permissions API:</p><pre><code>    use WWW::Facebook::API;
        
        # setup, etc
        # see below for full documentation
        $client-&gt;permissions-&gt;grant_api_access( ... );
        $client-&gt;permissions-&gt;check_available_api_access( ... );
        $client-&gt;permissions-&gt;revoke_api_access( ... );
        $client-&gt;permissions-&gt;check_granted_api_access( ... );</code></pre><h2>DESCRIPTION</h2>
<p>Methods for accessing Permissions functions with WWW::Facebook::API</p> <h2>SUBROUTINES/METHODS</h2>
<dl> 
<dt>begin($call_as_apikey)</dt> 
<dd>Mimics &quot;begin_permissions_mode&quot; of official PHP API. Successive calls will automatically insert the &quot;call_as_apikey&quot; key and whatever value is passed in as &lt;$call_as_apikey&gt;.  <pre>    $client-&gt;permissions-&gt;begin(
        call_as_apikey =&gt; $key,
    );
    </pre> </dd> 
<dt>end</dt> 
<dd>Mimics &quot;end_permissions_mode&quot; of official PHP API. Opposite of &quot;begin&quot;.  <pre>    $client-&gt;permissions-&gt;end(
        call_as_apikey =&gt; $key,
    );
    </pre> </dd> 
<dt>grant_api_access</dt> 
<dd>This method gives another application access to certain API calls on behalf of the application calling it. <p>You <b>MUST</b> supply the API key of the application you want to grant access to. You <b>MAY</b> also supply an array of methods/namespaces for which access should be granted.</p>  <pre>    $client-&gt;permissions-&gt;grant_api_access(
        permissions_apikey =&gt; $otherkey,
        method_arr =&gt; '[&quot;admin.&quot;]'
    );
    </pre> <p>&lt;http://wiki.developers.facebook.com/index.php/Permissions.grantApiAccess&gt;</p> </dd> 
<dt>check_available_api_access</dt> 
<dd>This method returns the API methods to which access has been granted by the specified application. <p>You <b>MUST</b> supply the API key of the application you want to check.</p>  <pre>    $client-&gt;permissions-&gt;check_available_api_access(
        permissions_apikey =&gt; $master_key
    );
    </pre> <p>&lt;http://wiki.developers.facebook.com/index.php/Permissions.checkAvailableApiAccess&gt;</p> </dd> 
<dt>revoke_api_access</dt> 
<dd>This method revokes the API access granted to the specified application. <p>You <b>MUST</b> supply the API key of the application for which you want to revoke access.</p>  <pre>    $client-&gt;permissions-&gt;revoke_api_access(
        permissions_apikey =&gt; $other_key
    );
    </pre> <p>&lt;http://wiki.developers.facebook.com/index.php/Permissions.revokeApiAccess&gt;</p> </dd> 
<dt>check_granted_api_access</dt> 
<dd>This method returns the API methods to which the specified application has been given access. <p>You <b>MUST</b> supply the API key of the application for which you want the check to be made.</p>  <pre>    $client-&gt;permissions-&gt;check_granted_api_access(
        permissions_apikey =&gt; $other_key
    );
    </pre> <p>&lt;http://wiki.developers.facebook.com/index.php/Permissions.checkGrantedApiAccess&gt;</p> </dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-www-facebook-api@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHORS</h2>
<p>Pedro Figueiredo, &quot;&lt;pedro.figueiredo at playfish.com&gt;&quot;</p>
<p>David Romano &quot;&lt;unobe@cpan.org&gt;&quot;</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc WWW::Facebook::API::Permissions
</pre>
<p>You can also look for information at:</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2010 Playfish. All Rights reserved. Certain parts copyright (c) 2010, David Romano &quot;&lt;unobe@cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>

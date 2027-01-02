---
title: "WWW::Facebook::API::Admin(3)"
name: "www-facebook-api-admin"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-facebook-api-admin/"
description: "WWW::Facebook::API::Admin – Facebook Admin"
---

<p>WWW::Facebook::API::Admin – Facebook Admin</p> <h2>SYNOPSIS</h2>
<pre><code>    use WWW::Facebook::API;</code></pre><h2>DESCRIPTION</h2>
<p>Methods for accessing Admin functions with WWW::Facebook::API</p> <h2>SUBROUTINES/METHODS</h2>
<dl> 
<dt>base</dt> 
<dd>Returns the WWW::Facebook::API base object.</dd> 
<dt>new</dt> 
<dd>Constructor.</dd> 
<dt>get_allocation( %params )</dt> 
<dd>The Admin.getAllocation method of the Facebook API.  <pre>    $allocation = $client-&gt;Admin-&gt;get_allocation(
        integration_point_name =&gt; 'notifications_per_day',
    );
    </pre> </dd> 
<dt>get_metrics( %params )</dt> 
<dd>The Admin.getMetrics method of the Facebook API.  <pre>    $result = $client-&gt;Admin-&gt;get_metrics(
      start_time =&gt; 1222285298,
      end_time   =&gt; 1222300000,
      period     =&gt; 86400,
      metrics    =&gt; '[&quot;active_users&quot;, &quot;canvas_page_views&quot;]'
    );
    </pre> </dd> 
<dt>get_app_properties( %params )</dt> 
<dd>The Admin.getAppProperties method of the Facebook API.  <pre>    $properties = $client-&gt;Admin-&gt;get_app_properties(
      properties =&gt; '[&quot;application_name&quot;,&quot;callback_url&quot;]'
    );
    </pre> </dd> 
<dt>set_app_properties( %params )</dt> 
<dd>The Admin.setAppProperties method of the Facebook API.  <pre>    $result = $client-&gt;Admin-&gt;set_app_properties(
      properties =&gt; encode_json {
        application_name =&gt; 'testapp',
        callback_url =&gt; 'http://example.com/testapp/'
        }
    );
    </pre> </dd> 
<dt>get_restriction_info( %params )</dt> 
<dd>The Admin.getRestrictionInfo method of the Facebook API.  <pre>    $result = $client-&gt;Admin-&gt;get_restriction_info();
    </pre> </dd> 
<dt>set_restriction_info( %params )</dt> 
<dd>The Admin.setRestrictionInfo method of the Facebook API.  <pre>    $result = $client-&gt;Admin-&gt;set_restriction_info(
        encode_json { age =&gt; '21+', location =&gt; 'us' }
    );
    </pre> </dd> 
<dt>ban_users( %params )</dt> 
<dd>The Admin.banUsers method of the Facebook API.  <pre>    $result = $client-&gt;Admin-&gt;ban_users( uids =&gt; [@uids] );
    </pre> <p>==item unban_users( %params )</p> <p>The Admin.unbanUsers method of the Facebook API.</p>  <pre>    $result = $client-&gt;Admin-&gt;unban_users( uids =&gt; [@uids] );
    </pre> </dd> 
<dt>get_banned_users( %params )</dt> 
<dd>The Admin.getBannedUsers method of the Facebook API.  <pre>    $result = $client-&gt;Admin-&gt;getBannedUsers();
    </pre> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>WWW::Facebook::API::Admin requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>See WWW::Facebook::API</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-www-facebook-api@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHORS</h2>
<p>David Romano &quot;&lt;unobe@cpan.org&gt;&quot;</p>
<p>Thomas Burke &quot;&lt;tburke@cpan.org&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2008-2010, David Romano &quot;&lt;unobe@cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>

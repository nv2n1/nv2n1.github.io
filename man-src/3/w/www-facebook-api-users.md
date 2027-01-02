---
title: "WWW::Facebook::API::Users(3)"
name: "www-facebook-api-users"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-facebook-api-users/"
description: "WWW::Facebook::API::Users – Facebook Users"
---

<p>WWW::Facebook::API::Users – Facebook Users</p> <h2>SYNOPSIS</h2>
<pre><code>    use WWW::Facebook::API;</code></pre><h2>DESCRIPTION</h2>
<p>Methods for accessing users with WWW::Facebook::API</p> <h2>SUBROUTINES/METHODS</h2>
<dl> 
<dt>base</dt> 
<dd>Returns the WWW::Facebook::API base object.</dd> 
<dt>new</dt> 
<dd>Constructor.</dd> 
<dt>get_info( uids =&gt; $uids, fields =&gt; $fields )</dt> 
<dd>The users.getInfo method of the Facebook API:  <pre>    $response = $client-&gt;users-&gt;get_info(
        uids =&gt; [ 2343, 3435 ],
        fields =&gt; 'about_me'
    );
    $response = $client-&gt;users-&gt;get_info(
        uids =&gt; 2343,
        fields =&gt; [ qw/about_me quotes/ ]
    );
    </pre> </dd> 
<dt>get_logged_in_user</dt> 
<dd>The users.getLoggedInUser method of the Facebook API:  <pre>    $uid = $client-&gt;users-&gt;get_logged_in_user;
    </pre> </dd> 
<dt>has_app_permission</dt> 
<dd>The users.hasAppPermission method of the Facebook API:  <pre>    $response = $client-&gt;users-&gt;has_app_permission(
        ext_perm =&gt; 'status_update|photo_upload'
    );
    </pre> </dd> 
<dt>is_app_user</dt> 
<dd>The users.isAppUser method of the Facebook API:  <pre>    $app_added = $client-&gt;users-&gt;is_app_user;
    </pre> </dd> 
<dt>set_status</dt> 
<dd>The users.setStatus method of the Facebook API:  <pre>    $response = $client-&gt;users-&gt;set_status(
        status =&gt; 'status message',
        clear =&gt; 1|0,
    );
    </pre> </dd> 
<dt>is_verified</dt> 
<dd>The users.isVerified method of the Facebook API:  <pre>    $verified = $client-&gt;users-&gt;is_verified;
    </pre> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>WWW::Facebook::API::Users requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>See WWW::Facebook::API</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-www-facebook-api@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>David Romano &quot;&lt;unobe@cpan.org&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2007-2010, David Romano &quot;&lt;unobe@cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>

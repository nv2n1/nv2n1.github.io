---
title: "WWW::Facebook::API::Friends(3)"
name: "www-facebook-api-friends"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-facebook-api-friends/"
description: "WWW::Facebook::API::Friends – Facebook Friends"
---

<p>WWW::Facebook::API::Friends – Facebook Friends</p> <h2>SYNOPSIS</h2>
<pre><code>    use WWW::Facebook::API;</code></pre><h2>DESCRIPTION</h2>
<p>Methods for accessing friends with WWW::Facebook::API</p> <h2>SUBROUTINES/METHODS</h2>
<dl> 
<dt>base</dt> 
<dd>Returns the WWW::Facebook::API base object.</dd> 
<dt>new</dt> 
<dd>Constructor.</dd> 
<dt>get(flid =&gt; 'id')</dt> 
<dd>The friends.get method of the Facebook API:  <pre>    $response = $client-&gt;friends-&gt;get();
    $response = $client-&gt;friends-&gt;get(flid =&gt; '23432');
    </pre> </dd> 
<dt><b>get_app_users()</b></dt> 
<dd>The friends.getAppUsers method of the Facebook API:  <pre>    $response = $client-&gt;friends-&gt;get_app_users;
    </pre> </dd> 
<dt>are_friends( uids1 =&gt; [ ... ], uids2 =&gt; [ ... ] )</dt> 
<dd>The friends.areFriends method of the Facebook API. The two arguments are array refs that make up an associative array:  <pre>    $response
        = $client-&gt;friends-&gt;are_friends( uids1 =&gt; [1,7,8], uids2 =&gt; [2,3,4] );
    </pre> <p>See the Facebook API Documentation for more information.</p> </dd> 
<dt><b>get_lists()</b></dt> 
<dd>The friends.getLists method of the Facebook API:  <pre>    $response = $client-&gt;friends-&gt;get_lists;
    </pre> </dd> 
<dt>get_mutual_friends( %params )</dt> 
<dd>The friends.getMutualFriends method of the Facebook API:  <pre>    $response = $client-&gt;friends-&gt;get_mutual_friends(
        target_uid =&gt; $target_uid,
        source_uid =&gt; $source_uid,
    );
    </pre> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>WWW::Facebook::API::Friends requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>See WWW::Facebook::API</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-www-facebook-api@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>David Romano &quot;&lt;unobe@cpan.org&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2007-2010, David Romano &quot;&lt;unobe@cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>

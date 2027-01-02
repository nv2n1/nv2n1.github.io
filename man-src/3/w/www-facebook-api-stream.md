---
title: "WWW::Facebook::API::Stream(3)"
name: "www-facebook-api-stream"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-facebook-api-stream/"
description: "WWW::Facebook::API::Stream – Facebook Stream"
---

<p>WWW::Facebook::API::Stream – Facebook Stream</p> <h2>SYNOPSIS</h2>
<pre><code>    use WWW::Facebook::API;</code></pre><h2>DESCRIPTION</h2>
<p>Methods for accessing stream with WWW::Facebook::API</p> <h2>SUBROUTINES/METHODS</h2>
<dl> 
<dt>base</dt> 
<dd>Returns the WWW::Facebook::API base object.</dd> 
<dt>new</dt> 
<dd>Constructor.</dd> 
<dt>add_comment( %params )</dt> 
<dd>The stream.add_comment method of the Facebook API.  <pre>    $client-&gt;stream-&gt;add_comment(
        uid           =&gt; $uid,
    );
    </pre> </dd> 
<dt>add_like( %params )</dt> 
<dd>The stream.add_like method of the Facebook API.  <pre>    $client-&gt;stream-&gt;add_like(
        uid        =&gt; $uid,
        post_id    =&gt; $post_id,
    );
    </pre> </dd> 
<dt>get( %params )</dt> 
<dd>The stream.get method of the Facebook API.  <pre>    $client-&gt;stream-&gt;get(
        viewer_id    =&gt; id,
        source_ids   =&gt; [@source_ids],
    );
    </pre> </dd> 
<dt>get_comments( %params )</dt> 
<dd>The stream.get_comments method of the Facebook API.  <pre>    $client-&gt;stream-&gt;get_comments(
        post_id    =&gt; $number,
    );
    </pre> </dd> 
<dt>get_filters( %params )</dt> 
<dd>The stream.getFilters method of the Facebook API.  <pre>    $client-&gt;stream-&gt;get_filters(
        uid         =&gt; $uid,
        session_key =&gt; $key,
    );
    </pre> </dd> 
<dt>publish( %params )</dt> 
<dd>The stream.publish method of the Facebook API.  <pre>    $client-&gt;stream-&gt;publish(
        message      =&gt; $message,
        attachment   =&gt; $json,
        action_links =&gt; [@links],
    );
    </pre> </dd> 
<dt>remove( %params )</dt> 
<dd>The stream.remove method of the Facebook API.  <pre>    $client-&gt;stream-&gt;remove(
        post_id      =&gt; $post_id,
    );
    </pre> </dd> 
<dt>remove_comment( %params )</dt> 
<dd>The stream.removeComment method of the Facebook API.  <pre>    $client-&gt;stream-&gt;remove_comment(
        comment_id      =&gt; $comment_id,
    );
    </pre> </dd> 
<dt>remove_like( %params )</dt> 
<dd>The stream.removeLike method of the Facebook API.  <pre>    $client-&gt;stream-&gt;remove_like(
        post_id      =&gt; $post_id,
    );
    </pre> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>WWW::Facebook::API::Stream requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>See WWW::Facebook::API</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-www-facebook-api@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHORS</h2>
<p>Herman Polloni &quot;&lt;hpolloni@gmail.com&gt;&quot;</p>
<p>David Romano &quot;&lt;unobe@cpan.org&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2010, David Romano &quot;&lt;unobe@cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>

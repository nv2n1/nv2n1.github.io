---
title: "WWW::Facebook::API::Feed(3)"
name: "www-facebook-api-feed"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-facebook-api-feed/"
description: "WWW::Facebook::API::Feed – Facebook Feeds"
---

<p>WWW::Facebook::API::Feed – Facebook Feeds</p> <h2>SYNOPSIS</h2>
<pre><code>    use WWW::Facebook::API;</code></pre><h2>DESCRIPTION</h2>
<p>Methods for accessing feeds with WWW::Facebook::API</p> <h2>SUBROUTINES/METHODS</h2>
<dl> 
<dt>base</dt> 
<dd>Returns the WWW::Facebook::API base object.</dd> 
<dt>new</dt> 
<dd>Constructor.</dd> 
<dt>publish_user_action( %params )</dt> 
<dd>The feed.publishUserAction method of the Facebook API. &quot;template_bundle_id&quot; and &quot;template_data&quot; are the only parameters required.  <pre>    $client-&gt;feed-&gt;publish_user_action(
        template_bundle_id =&gt; 'id',
        template_data      =&gt; 'JSON',
        body_general       =&gt; 'markup',
        target_ids         =&gt; [@array_of_ids],
    );
    </pre> <p>The format for &quot;template_data&quot; is described on the developer wiki: http://wiki.developers.facebook.com/index.php/Feed.publishUserAction</p> </dd> 
<dt>register_template_bundle( %params )</dt> 
<dd>The feed.registerTemplateBundle method of the Facebook API. &quot;one_line_story_templates&quot; is the only parameter required.  <pre>    $client-&gt;feed-&gt;register_template_bundle(
        one_line_story_templates =&gt; 'JSON',
        short_story_templates    =&gt; 'JSON',
        full_story_template      =&gt; 'JSON',
    );
    </pre> <p>The formats for &quot;one_line_story_templates&quot;, &quot;short_story_templates&quot;, &quot;full_story_template&quot; are described on the developer wiki: http://wiki.developers.facebook.com/index.php/Feed.registerTemplateBundle</p> </dd> 
<dt>deactivate_template_bundle( %params )</dt> 
<dd>The feed.deactivateTemplateBundleById method of the Facebook API. &quot;template_bundle_id&quot; is the only parameter required.  <pre>    $client-&gt;feed-&gt;deactivate_template_bundle(
                template_bundle_id =&gt; 'template_bundle_id'
    );
    </pre> </dd> 
<dt>get_registered_template_bundle</dt> 
<dd>The combined feed.getRegisteredTemplateBundleByID and feed.getRegisteredTemplateBundles methods of the Facebook API. If the &quot;template_bundle_id&quot; parameter is present only that template bundle will be fetched.  <pre>    $client-&gt;feed-&gt;get_registered_template_bundle(
        template_bundle_id =&gt; 'template_bundle_id'
    );
    </pre> </dd> 
<dt>publish_templatized_action( %params )</dt> 
<dd>The feed.publishTemplatizedAction method of the Facebook API. &quot;actor_id&quot; and &quot;title_template&quot; are required parameters.  <pre>    $client-&gt;feed-&gt;publish_templatized_action(
        page_actor_id   =&gt; 'page_id',
        title_template  =&gt; 'markup',
        title_data      =&gt; 'JSON',
        body_template   =&gt; 'markup',
        body_general    =&gt; 'markup',
        body_data       =&gt; 'JSON',
        image_1         =&gt; 'image url',
        image_1_link    =&gt; 'destination url',
        image_2         =&gt; 'image url',
        image_2_link    =&gt; 'destination url',
        image_3         =&gt; 'image url',
        image_3_link    =&gt; 'destination url',
        image_4         =&gt; 'image url',
        image_4_link    =&gt; 'destination url',
        target_ids      =&gt; [@array_of_ids],
    );
    </pre> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>WWW::Facebook::API::Feed requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>See WWW::Facebook::API</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-www-facebook-api@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>David Romano &quot;&lt;unobe@cpan.org&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2007-2010, David Romano &quot;&lt;unobe@cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>

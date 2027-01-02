---
title: "WWW::Facebook::API::Photos(3)"
name: "www-facebook-api-photos"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-facebook-api-photos/"
description: "WWW::Facebook::API::Photos – Facebook Photos"
---

<p>WWW::Facebook::API::Photos – Facebook Photos</p> <h2>SYNOPSIS</h2>
<pre><code>    use WWW::Facebook::API;</code></pre><h2>DESCRIPTION</h2>
<p>Methods for accessing photos with WWW::Facebook::API</p> <h2>SUBROUTINES/METHODS</h2>
<dl> 
<dt>base</dt> 
<dd>Returns the WWW::Facebook::API base object.</dd> 
<dt>new</dt> 
<dd>Constructor.</dd> 
<dt>add_tag( %params )</dt> 
<dd>The photos.addTag method of the Facebook API:  <pre>    $response = $client-&gt;photos-&gt;add_tag(
            pid =&gt; 2,
            tag_uid =&gt; 3,
            tag_text =&gt; &quot;me&quot;,
            x =&gt; 5,
            y =&gt; 6,
        );
    </pre> <p>or</p>  <pre>   $response = $client-&gt;photos-&gt;add_tag( tags =&gt; $json_serialized );
    </pre> <p>&quot;tag_text&quot; is ignored if &quot;tag_uid&quot; is set.</p> </dd> 
<dt>create_album( name =&gt; $name, location =&gt; $loc, description =&gt; $descr )</dt> 
<dd>The photos.createAlbum method of the Facebook API:  <pre>    $response = $client-&gt;photos-&gt;create_album(
            name =&gt; 'fun in the sun',
            location =&gt; 'California',
            description =&gt; &quot;Summer '07&quot;,
    );
    </pre> </dd> 
<dt>get( subj_id =&gt; 'uid', aid =&gt; $album_id, pids =&gt; [ @photo_ids ] )</dt> 
<dd>The photos.get method of the Facebook API:  <pre>    $response = $client-&gt;photos-&gt;get( subj_id =&gt; 3, aid =&gt; 2, pids =&gt; [4,7,8] );
    </pre> </dd> 
<dt>get_albums( uid =&gt; $uid, aids =&gt; [ @album_ids ] )</dt> 
<dd>The photos.getAlbums method of the Facebook API:  <pre>    $response = $client-&gt;photos-&gt;get_albums( uid =&gt; 1, aids =&gt; [3,5] );
    </pre> </dd> 
<dt>get_tags( pids =&gt; [ @photo_ids ] )</dt> 
<dd>The photos.getTags method of the Facebook API:  <pre>    $response = $client-&gt;photos-&gt;get_tags( pids =&gt; [4,5] );
    </pre> </dd> 
<dt>upload( aid =&gt; $album_id, caption =&gt; $caption, data =&gt; $data )</dt> 
<dd>The photos.upload method of the Facebook API:  <pre>    $response = $client-&gt;photos-&gt;upload(
        aid =&gt; 5,
        caption =&gt; 'beach',
        data =&gt; 'raw data',
        filename =&gt; 'filename', # not in official API, but might be useful
    );
    </pre> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>WWW::Facebook::API::Photos requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>See WWW::Facebook::API</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-www-facebook-api@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>David Romano &quot;&lt;unobe@cpan.org&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2007-2010, David Romano &quot;&lt;unobe@cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>

---
title: "WWW::Facebook::API::Canvas(3)"
name: "www-facebook-api-canvas"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-facebook-api-canvas/"
description: "WWW::Facebook::API::Canvas – Facebook Canvas"
---

<p>WWW::Facebook::API::Canvas – Facebook Canvas</p> <h2>SYNOPSIS</h2>
<pre><code>    use WWW::Facebook::API;</code></pre><h2>DESCRIPTION</h2>
<p>Methods for using the canvas with WWW::Facebook::API</p>
<p>The $q parameter should implement the param and cookie methods (for example a CGI or Apache::Request object).</p> <h2>SUBROUTINES/METHODS</h2>
<dl> 
<dt>base</dt> 
<dd>Returns the WWW::Facebook::API base object.</dd> 
<dt>new</dt> 
<dd>Constructor.</dd> 
<dt>get_user( $q )</dt> 
<dd>Return the UID of the canvas user or &quot;&quot; if it does not exist (See DESCRIPTION):  <pre>    $response = $client-&gt;canvas-&gt;get_user( $q )
    </pre> <p>If $q is not passed in, the value returned by &quot;$client-&gt;base-&gt;query()&quot; is used.</p> </dd> 
<dt>get_fb_params( $q )</dt> 
<dd>Return a hash reference to the signed parameters sent via Facebook (See DESCRIPTION):  <pre>    $response = $client-&gt;canvas-&gt;get_fb_params( $q )
    </pre> <p>If $q is not passed in, the value returned by &quot;$client-&gt;base-&gt;query()&quot; is used.</p> </dd> 
<dt>get_non_fb_params( $q )</dt> 
<dd>Return a hash reference to the parameters that are not part of the signed facebook parameters. This is useful if your app send a POST request to Facebook and you want to use the data you POSTed:  <pre>    $non_fb_params = $client-&gt;canvas-&gt;get_non_fb_params( $q )
    </pre> <p>If $q is not passed in, the value returned by &quot;$client-&gt;base-&gt;query()&quot; is used.</p> </dd> 
<dt>in_fb_canvas( $q )</dt> 
<dd>Return true if inside a canvas (See DESCRIPTION):  <pre>    $response = $client-&gt;canvas-&gt;in_fb_canvas( $q )
    </pre> <p>If $q is not passed in, the value returned by &quot;$self-&gt;base-&gt;query()&quot; is used.</p> </dd> 
<dt>in_frame( $q )</dt> 
<dd>Return true if inside an iframe or canvas (See DESCRIPTION):  <pre>    $response = $client-&gt;canvas-&gt;in_frame( $q )
    </pre> <p>If $q is not passed in, the value returned by &quot;$self-&gt;base-&gt;query()&quot; is used.</p> </dd> 
<dt>validate_sig( $q )</dt> 
<dd>Return a hash reference containing the fb_sig_* params (with &quot;fb_sig_&quot; stripped) if the signature of the $q object is valid for this application (See DESCRIPTION):  <pre>    $fb_params = $client-&gt;canvas-&gt;validate_sig( $q )
    # $fb_params doesn't contain a sig key
    </pre> <p>If $q is not passed in, the value returned by &quot;$self-&gt;base-&gt;query()&quot; is used.</p> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Multiple values for %s. Are you using POST for forms?</dt> 
<dd>Your forms are most likely using GET rather than POST to the Facebook URLs. Change your forms to using POST and the problem should be resolved. (See RT#31620 and RT#31944 for more information).</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>WWW::Facebook::API::Canvas requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>See WWW::Facebook::API</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-www-facebook-api@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHORS</h2>
<p>David Leadbeater &quot;http://dgl.cx&quot;</p>
<p>David Romano &quot;&lt;unobe@cpan.org&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, David Leadbeater &quot;http://dgl.cx&quot;. Certain parts copyright (c) 2007-2010, David Romano &quot;&lt;unobe@cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>

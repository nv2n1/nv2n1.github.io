---
title: "Catalyst::Plugin::SubRequest(3)"
name: "catalyst-plugin-subrequest"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-plugin-subrequest/"
description: "Catalyst::Plugin::SubRequest – Make subrequests to actions in Catalyst"
---

<p>Catalyst::Plugin::SubRequest – Make subrequests to actions in Catalyst</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catalyst 'SubRequest';
    my $res_body = $c-&gt;subreq('/test/foo/bar', { template =&gt; 'magic.tt' });
    my $res_body = $c-&gt;subreq( {
       path            =&gt; '/test/foo/bar',
       body            =&gt; $body
    }, {
       template        =&gt; 'magic.tt'
    });
    # Get the full response object
    my $res = $c-&gt;subreq_res('/test/foo/bar', {
        template =&gt; 'mailz.tt'
    }, {
        param1   =&gt; 23
    });
    $c-&gt;log-&gt;warn( $res-&gt;content_type );</code></pre><h2>DESCRIPTION</h2>
<p>Make subrequests to actions in Catalyst. Uses the catalyst dispatcher, so it will work like an external url call. Methods are provided both to get the body of the response and the full response (Catalyst::Response) object.</p> <h2>METHODS</h2>
<dl> 
<dt>subreq [path as string or hash ref], [stash as hash ref], [parameters as hash ref]</dt> 
 
<dt>subrequest</dt> 
 
<dt>sub_request</dt> 
<dd>Takes a full path to a path you'd like to dispatch to. <p>If the path is passed as a hash ref then it can include body, action, match and path.</p> <p>An optional second argument as hashref can contain data to put into the stash of the subrequest.</p> <p>An optional third argument as hashref can contain data to pass as parameters to the subrequest.</p> <p>Returns the body of the response.</p> </dd> 
<dt>subreq_res [path as string or hash ref], [stash as hash ref], [parameters as hash ref]</dt> 
 
<dt>subrequest_response</dt> 
 
<dt>sub_request_response</dt> 
<dd>Like &quot;sub_request()&quot;, but returns a full Catalyst::Response object.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Catalyst.</p> <h2>AUTHORS</h2>
<p>Marcus Ramberg, &quot;mramberg@cpan.org&quot;</p>
<p>Tomas Doran (t0m) &quot;bobtfish@bobtfish.net&quot;</p> <h2>MAINTAINERS</h2>
<p>Eden Cardim (edenc) &quot;eden@insoli.de&quot;</p> <h2>THANK YOU</h2>
<p>SRI, for writing the awesome Catalyst framework</p>
<p>MIYAGAWA, for writing the awesome Plack toolkit</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005 - 2011 the Catalyst::Plugin::SubRequest &quot;AUTHORS&quot; as listed above.</p> <h2>LICENSE</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>

---
title: "OpenGuides::Utils(3)"
name: "openguides-utils"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openguides-utils/"
description: "OpenGuides::Utils – General utility methods for OpenGuides scripts."
---

<p>OpenGuides::Utils – General utility methods for OpenGuides scripts.</p> <h2>DESCRIPTION</h2>
<p>Provides general utility methods for OpenGuides scripts. Distributed and installed as part of the OpenGuides project, not intended for independent installation. This documentation is probably only useful to OpenGuides developers.</p> <h2>SYNOPSIS</h2>
<pre><code>  use OpenGuide::Config;
  use OpenGuides::Utils;
  my $config = OpenGuides::Config-&gt;new( file =&gt; "wiki.conf" );
  my $wiki = OpenGuides::Utils-&gt;make_wiki_object( config =&gt; $config );</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>make_wiki_object</b></dt> 
<dd> <pre>  my $config = OpenGuides::Config-&gt;new( file =&gt; &quot;wiki.conf&quot; );
  my $wiki = OpenGuides::Utils-&gt;make_wiki_object( config =&gt; $config );
    </pre> <p>Croaks unless an &quot;OpenGuides::Config&quot; object is supplied. Returns a &quot;Wiki::Toolkit&quot; object made from the given config file on success, croaks if any other error occurs.</p> <p>The config file needs to define at least the following variables:</p> </dd>
</dl> <ul> <li>dbtype - one of &quot;postgres&quot;, &quot;mysql&quot; and &quot;sqlite&quot;</li> <li>dbname</li> <li>indexing_directory - for the Search::InvertedIndex, Plucene, or &quot;Lucy&quot; files to go in</li>
</ul> 
<dl> 
<dt><b>get_wgs84_coords</b></dt> 
<dd>Returns coordinate data suitable for use with Google Maps (and other GIS systems that assume WGS-84 data).  <pre>    my ($wgs84_long, $wgs84_lat) = OpenGuides::Utils-&gt;get_wgs84_coords(
                                        longitude =&gt; $longitude,
                                        latitude =&gt; $latitude,
                                        config =&gt; $config
                                   );
    </pre> </dd> 
<dt><b>get_wgs84_min_max</b></dt> 
<dd>Given a set of WGS84 coordinate data, returns the minimum, maximum, and centre latitude and longitude.  <pre>    %data = OpenGuides::Utils-&gt;get_wgs84_min_max(
        nodes =&gt; [
                   { wgs84_lat =&gt; 51.1, wgs84_long =&gt; 1.1 },
                   { wgs84_lat =&gt; 51.2, wgs84_long =&gt; 1.2 },
                 ]
    );
    print &quot;Top right-hand corner is $data{max_lat}, $data{max_long}&quot;;
    print &quot;Centre point is $data{centre_lat}, $data{centre_long}&quot;;
    </pre> <p>The hashes in the &quot;nodes&quot; argument can include other key/value pairs; these will just be ignored.</p> <p>Returns false if it can't find any valid geodata in the nodes.</p> </dd> 
<dt><b>get_index_page_description</b></dt> 
<dd> <pre>    $tt_vars{page_description} =
        OpenGuides::Utils-&gt;get_index_page_description(
            format =&gt; &quot;map&quot;,
            criteria =&gt; [ type =&gt; &quot;locale&quot;, value =&gt; &quot;croydon&quot; ],
    );
    </pre> <p>Returns a sentence that can be used as a summary of what's shown on an index page.</p> </dd> 
<dt><b>detect_redirect</b></dt> 
<dd> <pre>    $redir = OpenGuides::Utils-&gt;detect_redirect( content =&gt; &quot;foo&quot; );
    </pre> <p>Checks the content of a node to see if the node is a redirect to another node. If so, returns the name of the node that this one redirects to. If not, returns false.</p> <p>(Also returns false if no content is provided.)</p> </dd> 
<dt><b>validate_edit</b></dt> 
<dd> <pre>    my $fails = OpenGuides::Utils-&gt;validate_edit(
        id       =&gt; $node,
        cgi_obj  =&gt; $q
    );
    </pre> <p>Checks supplied content for general validity. If anything is invalid, returns an array ref of errors to report to the user.</p> </dd> 
<dt><b>parse_change_comment</b></dt> 
<dd> <pre>    my $change_comment = parse_change_comment($string, $base_url);
    </pre> <p>Given a base URL (for example, &quot;http://example.com/wiki.cgi?&quot;), takes a string, replaces &quot;[[page]]&quot; and &quot;[[page|titled link]]&quot; with</p>  <pre>    &lt;a href=&quot;http://example.com/wiki.cgi?page&quot;&gt;page&lt;/a&gt;
    </pre> <p>and</p>  <pre>    &lt;a href=&quot;http://example.com/wiki.cgi?page&quot;&gt;titled link&lt;/a&gt;
    </pre> <p>respectively, and returns it. This is a limited subset of wiki markup suitable for use in page change comments.</p> </dd> 
<dt><b>send_email</b></dt> 
<dd> <pre>    eval { OpenGuides::Utils-&gt;send_email(
            config        =&gt; $config,
            subject       =&gt; &quot;Subject&quot;,
            body          =&gt; &quot;Test body&quot;,
            admin         =&gt; 1,
            nobcc         =&gt; 1,
            return_output =&gt; 1
    ) };
    if ($@) {
        print &quot;Error mailing admin: $@\n&quot;;
    } else {
        print &quot;Mailed admin\n&quot;;
    }
    </pre> <p>Send out email. If &quot;admin&quot; is true, the email will be sent to the site admin. If &quot;to&quot; is defined, email will be sent to addresses in that arrayref. If &quot;nobcc&quot; is true, there will be no Bcc to the admin.</p> <p>&quot;subject&quot; and &quot;body&quot; are mandatory arguments.</p> <p>Debugging: if &quot;return_output&quot; is true, the message will be returned as a string instead of being sent by email.</p> </dd> 
<dt><b>in_moderate_whitelist</b></dt> 
<dd> <pre> if (OpenGuides::Utils-&gt;in_moderate_whitelist( '127.0.0.1' )) {
     # skip moderation and apply new verson to published site
 }
    </pre> <p>Admins can supply a comma separated list of IP addresses or CIDR-notation subnets indicating the hosts which can bypass enforced moderation. Any values which cannot be parsed by &quot;NetAddr::IP&quot; will be ignored.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>The OpenGuides Project (openguides-dev@lists.openguides.org)</p> <h2>COPYRIGHT</h2>
<pre>     Copyright (C) 2003-2013 The OpenGuides Project.  All Rights Reserved.
</pre>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

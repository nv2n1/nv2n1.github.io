---
title: "Net::EPP::Frame::ObjectSpec(3)"
name: "net-epp-frame-objectspec"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-epp-frame-objectspec/"
description: "Net::EPP::Frame::ObjectSpec – metadata about EPP objects and extensions."
---

<p>Net::EPP::Frame::ObjectSpec – metadata about EPP objects and extensions.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::EPP::Frame;
        use strict;
        # create an EPP frame:
        my $check = Net::EPP::Frame::Command::Check-&gt;new;
        # get the spec:
        my @spec = Net::EPP::Frame::ObjectSpec-&gt;spec('domain');
        # create an object:
        my $domain = $check-&gt;addObject(@spec);
        # set the attributes:
        my $name = $check-&gt;createElement('domain:name');
        $name-&gt;addText('example.tld');
        # assemble the frame:
        $domain-&gt;appendChild($name);
        $check-&gt;getCommandNode-&gt;appendChild($domain);
        print $check-&gt;toString;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::EPP::Frame::ObjectSpec&quot; is a simple module designed to provide easy access to metadata for the objects and extensions defined in EPP and various extensions.</p> <h2>METHODS</h2> <h3>xmlns()</h3>
<pre>    my $xmlns = Net::EPP::Frame::ObjectSpec-&gt;xmlns($type);
</pre>
<p>Returns a string containing the XML namespace URI of the thing identified by $type, or &quot;undef&quot; if $type is unknown.</p>
<p>See below for possible values of $type.</p> <h3>spec()</h3>
<pre>        my @spec = Net::EPP::Frame::ObjectSpec-&gt;spec($type);
</pre>
<p>This function returns an array containing metadata for the given object type. If no metadata is registered then the function returns &quot;undef&quot;.</p>
<p>The returned array contains three members:</p>

<pre>        @spec = (
                $type,
                $xmlns,
                $schemaLocation, # (deprecated)
        );
</pre>
<p>$type is the same as the supplied argument, while $xmlns is the XML namespace URI for the given type. The third argument is suitable for inclusion in a &quot;schemaLocation&quot; attribute, but is now deprecated and will be &quot;undef&quot; for any value of $type other than &quot;domain&quot;, &quot;host&quot; &quot;contact&quot;, &quot;secDNS&quot; and &quot;rgp&quot;.</p> <h2>THE $type ARGUMENT</h2>
<p>The $type argument to xmlns() and spec() identifies the object or extension desired. Possible values are:</p> <h3>OBJECT MAPPINGS</h3>
<ul> <li>&quot;domain&quot;, for domain names;</li> <li>&quot;host&quot;, for host objects;</li> <li>&quot;contact&quot;, for contact objects;</li> <li>&quot;org&quot;, for organization object.</li>
</ul> <h3>EXTENSIONS</h3>
<ul> <li>&quot;secDNS&quot;, for the DNSSEC extension;</li> <li>&quot;rgp&quot;, for Registry Grace Period extension;</li> <li>&quot;ttl&quot;, for the TTL extension;</li> <li>&quot;maintenance&quot;, for the Maintenance extension;</li> <li>&quot;secure-authinfo-transfer&quot;, for the Secure authInfo extension;</li> <li>&quot;b-dn&quot;, for the bundled domain names extension;</li> <li>&quot;unhandled-namespaces&quot;, for the unhandled namespaces extension;</li> <li>&quot;loginSec&quot;, for the Login Security extension;</li> <li>&quot;fee&quot;, for the Fee extension;</li> <li>&quot;changePoll&quot;, for the Change Poll extension;</li> <li>&quot;orgext&quot;, for the Organization extension;</li> <li>&quot;allocationToken&quot;, for the Allocation Token extension;</li> <li>&quot;launch&quot;, for the Launch extension;</li> <li>&quot;keyrelay&quot;, for the Key Relay extension;</li> <li>&quot;ttl&quot;, for the TTL extension.</li>
</ul> <h2>COPYRIGHT</h2>
<p>This module is (c) 2008 - 2023 CentralNic Ltd and 2024 Gavin Brown. This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

---
title: "Furl::Headers(3)"
name: "furl-headers"
section: "3"
letter: "f"
url: "/docs/linux/man/3-furl-headers/"
description: "Furl::Headers – HTTP Headers object"
---

<p>Furl::Headers – HTTP Headers object</p>  <h2>CONSTRUCTOR</h2>
<dl> 
<dt>my $headers = Furl::Headers-&gt;new(\%headers);</dt> 
<dd>The constructor takes one argument. It is a hashref. Every key of hashref must be lower-cased. <p>The format of the argument is like following:</p>  <pre>    +{
        'content-length' =&gt; [30],
        'set-cookies'    =&gt; ['auth_token=; path=/; expires=Thu, 01 Jan 1970 00:00:00 GMT', '_twitter_sess=JKLJBNBLKSFJBLKSJBLKSJLKJFLSDJFjkDKFUFIOSDUFSDVjOTUzNzUwNTE2%250AZWFiMWRiNDZhMDcwOWEwMWQ5IgpmbGFzaElDOidBY3Rpb25Db250cm9sbGVy%250AOjpGbGFzaDo6Rmxhc2hIYXNoewAGOgpAdXNlZHsA--d9ce07496a22525bc178jlkhafklsdjflajfl411; domain=.twitter.com; path=/'],
    }
    </pre> </dd>
</dl> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>my @values = $headers-&gt;header($key);</dt> 
<dd>Get the header value in array.</dd> 
<dt>my $values_joined = $headers-&gt;header($key);</dt> 
<dd>Get the header value in scalar. This is not a first value of header. This is same as:  <pre>    my $values = join(&quot;, &quot;, $headers-&gt;header($key))
    </pre> </dd> 
<dt>$headers-&gt;header($key, $val);</dt> 
 
<dt>$headers-&gt;header($key, \@val);</dt> 
<dd>Set the new value of headers.</dd> 
<dt>$headers-&gt;remove_header($key);</dt> 
<dd>Delete key from headers.</dd> 
<dt>my @h = $headers-&gt;<b>flatten()</b>;</dt> 
<dd>Gets pairs of keys and values.</dd> 
<dt>my @keys = $headers-&gt;<b>keys()</b>;</dt> 
 
<dt>my @keys = $headers-&gt;<b>header_field_names()</b>;</dt> 
<dd>Returns keys of headers in array. The return value do not contains duplicated value.</dd> 
<dt>my $str = $headers-&gt;<b>as_string()</b>;</dt> 
<dd>Return the header fields as a formatted MIME header.</dd> 
<dt>my $val = $headers-&gt;<b>referer()</b></dt> 
 
<dt>my $val = $headers-&gt;<b>expires()</b></dt> 
 
<dt>my $val = $headers-&gt;<b>last_modified()</b></dt> 
 
<dt>my $val = $headers-&gt;<b>if_modified_since()</b></dt> 
 
<dt>my $val = $headers-&gt;<b>content_type()</b></dt> 
 
<dt>my $val = $headers-&gt;<b>content_length()</b></dt> 
 
<dt>my $val = $headers-&gt;<b>content_encoding()</b></dt> 
<dd>These methods are shortcut for popular headers.</dd> 
<dt>$headers-&gt;<b>clone()</b>;</dt> 
<dd>Returns a copy of this &quot;Furl::Headers&quot; object.</dd>
</dl> <h2>SEE ALSO</h2>
<p>HTTP::Headers</p>

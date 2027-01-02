---
title: "Net::DAAP::DMAP(3)"
name: "net-daap-dmap"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-daap-dmap/"
description: "Net::DAAP::DMAP – Perl module for reading and writing DAAP structures"
---

<p>Net::DAAP::DMAP – Perl module for reading and writing DAAP structures</p> <h3>SYNOPSIS</h3>
<pre>  use Net::DAAP::DMAP qw(:all);
  $hash_ref = dmap_to_hash_ref($dmap);       # crude
  $array_ref = dmap_to_array_ref($dmap);     # crude
  $array_ref = dmap_unpack($dmap);           # knows about data types
  $node      = dmap_seek($array_ref, $path);
  $flattened = dmap_flatten($array_ref);     # convert to path = data formta
  $flat_list = dmap_flat_list($array_ref);   # convert to [ path, data ] format
  $xml       = dmap_to_xml($dmap);           # convert to XML fragment
  $dmap      = dmap_pack($dmap);             # convert to DMAP packet
  update_content_codes($unpacked_content_codes_response);
</pre> <h2>DESCRIPTION</h2> <h3>WARNING!</h3>
<p>Until 2.0, I reserve the right to change the interface. In particular, I think &quot;dmap_flatten&quot;, &quot;dmap_to_hash_ref&quot;, and &quot;dmap_to_array_ref&quot; are likely to disappear. And I suspect the hive brain of Perl can come up with a better data structure than I have.</p> <h3>Back to the Description</h3>
<p>A DMAP structure is a binary record used in Apple's DAAP protocol. A DMAP structure may contain other DMAP structures. Fields in a DMAP structure are identified by a short name (&quot;msdc&quot;). The short name is what's in the binary record, but a content codes list gives a long name (&quot;dmap.databasescount&quot;) and a data type for the record (32-bit integer).</p>
<p>A parsed DMAP structure is built out of arrays. For example:</p>

<pre>  [
    [
      'dmap.loginresponse',
      [
         [
           'dmap.status',
           200
         ],
         [
           'dmap.sessionid',
            2393
         ]
      ]
    ]
  ]
</pre>
<p>(&quot;dmap_unpack&quot; returns this kind of structure)</p>
<p>There are two rules here: a field is wrapped in an array, and a container's values are wrapped in an array. So the structure is programmatically built as:</p>

<pre>  $status_field = [ 'dmap.status', 200 ];
  $session_id_field = [ 'dmap.sessionid', 2393 ];
  $response_value = [ $status_field, $session_id_field ];
  $login_response_field = [ 'dmap.loginresponse', $response_value ];
  $entire_response = [ $login_response_field ];
</pre>
<p>The outer array is necessary because not every response has only one top-level container as this does.</p>
<p>In XML you'd write the response as:</p>

<pre>  &lt;dmap.loginresponse&gt;
      &lt;dmap.status&gt;200&lt;/dmap.status&gt;
      &lt;dmap.sessionid&gt;2393&lt;/dmap.sessionid&gt;
  &lt;/dmap.loginresponse&gt;
</pre>
<p>This is what &quot;dmap_to_xml&quot; returns.</p>
<p>A much more convenient structure for representing this data would be:</p>

<pre>  {
    'dmap.loginresponse' =&gt; {
      { 'dmap.status' =&gt; 200,
        'dmap.sessionid' =&gt; 2393,
      },
  }
</pre>
<p>This is the output of &quot;dmap_to_hash_ref&quot;, but beware! This isn't suitable for every response. The hash is indexed by field name and a structure may contain many elements of the same name. For example, requesting the content codes list gives you a list of records that have the field name &quot;dmap.dictionary&quot;.</p>
<p>The array structure returned by &quot;dmap_to_array_ref&quot; is complex, but the &quot;dmap_seek&quot; function makes it easier. This takes a structure and a path expressed as a slash-separated list of field names:</p>

<pre>  dmap.loginresponse/dmap.sessionid
</pre>
<p>The return value is the the value of the first &quot;dmap.sessionid&quot; found in the first &quot;dmap.loginresponse&quot; structure. In the case of the sample record above, it would be 2393.</p>
<p>Another way to handle these complex arrays is to &quot;dmap_flatten&quot; them. This returns an array of &quot;<i>path</i> = value&quot; lines, where <i>path</i> is a slash-separated path. For example:</p>

<pre>  [
    '/dmap.loginresponse/dmap.status = 200',
    '/dmap.loginresponse/dmap.sessionid = 2393'
  ]
</pre>
<p>You can use &quot;grep&quot; and regexps to find data if that's the way your mind works.</p>
<p>&quot;dmap_flatten&quot; has a similar looking cousin called &quot;dmap_flat_list&quot;, which returns an array of &quot;<i>path</i> =&gt; <i>value</i>&quot; pairs. For example:</p>

<pre>  [
    '/dmap.loginresponse/dmap.status' =&gt; 200,
    '/dmap.loginresponse/dmap.sessionid' =&gt; 2393,
  ]
</pre>
<p>You can then turn this into a hash (which may of course lose you the first elements), or iterate over it in pairs, if that's easier.</p>
<p>You can, but don't have to, update the tables of field names (&quot;content codes&quot;) and data types. DAAP offers a request that returns a packet of content codes. Feed that packet to &quot;update_content_codes&quot;.</p> <h3>Implementation Details</h3>
<p>It's all implementation details. Here are the various data types.</p>

<pre> 1, 3, 5, 7 = ints, size 8,16,32,64 bit
 9 = string, 10 = time_t-style time
 11 = version (two 16-bit ints, I think)
 12 = container
</pre>
<p>This uses Math::BigInt for 64-bit quantities, as not every platform has 64-bit int support available.</p>
<p>There's no support for types 2, 4, 6, 8 yet because nobody'd found examples of them in the field: are they endian changes, or signedness changes. The assumption is that all numbers are unsigned (why allow the possibility of a negative number of songs?).</p> <h2>AUTHOR</h2>
<p>Nathan Torkington, &lt;nathan AT torkington.com&gt;. For support, join the DAAP developers mailing list by sending mail to &lt;daap-dev-subscribe AT develooper.com&gt;.</p>
<p>Richard Clamp &lt;richardc@unixbeard.net&gt; is the current maintainer, and took over in July 2004.</p>

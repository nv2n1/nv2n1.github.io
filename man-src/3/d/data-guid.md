---
title: "Data::GUID(3)"
name: "data-guid"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-guid/"
description: "Data::GUID – globally unique identifiers"
---

<p>Data::GUID – globally unique identifiers</p> <h2>VERSION</h2>
<p>version 0.051</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::GUID;
  my $guid = Data::GUID-&gt;new;
  my $string = $guid-&gt;as_string; # or "$guid"
  my $other_guid = Data::GUID-&gt;from_string($string);
  if (($guid &lt;=&gt; $other_guid) == 0) {
    print "They're the same!\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>Data::GUID provides a simple interface for generating and using globally unique identifiers.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even an extremely long time ago. It should work on any version of perl released in the last ten years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>GETTING A NEW GUID</h2> <h3>new</h3>
<pre>  my $guid = Data::GUID-&gt;new;
</pre>
<p>This method returns a new globally unique identifier.</p> <h2>GUIDS FROM EXISTING VALUES</h2>
<p>These method returns a new Data::GUID object for the given GUID value. In all cases, these methods throw an exception if given invalid input.</p> <h3>from_string</h3>
<pre>  my $guid = Data::GUID-&gt;from_string(&quot;B0470602-A64B-11DA-8632-93EBF1C0E05A&quot;);
</pre> <h3>from_hex</h3>
<pre>  # note that a hex guid is a guid string without hyphens and with a leading 0x
  my $guid = Data::GUID-&gt;from_hex(&quot;0xB0470602A64B11DA863293EBF1C0E05A&quot;);
</pre> <h3>from_base64</h3>
<pre>  my $guid = Data::GUID-&gt;from_base64(&quot;sEcGAqZLEdqGMpPr8cDgWg==&quot;);
</pre> <h3>from_data_uuid</h3>
<p>This method returns a new Data::GUID object if given a Data::UUID value. Because Data::UUID values are not blessed and because Data::UUID provides no validation method, this method will only throw an exception if the given data is of the wrong size.</p> <h2>IDENTIFYING GUIDS</h2> <h3>string_guid_regex</h3> <h3>hex_guid_regex</h3> <h3>base64_guid_regex</h3>
<p>These methods return regex objects that match regex strings of the appropriate type.</p> <h3>from_any_string</h3>
<pre>  my $string = get_string_from_ether;
  my $guid = Data::GUID-&gt;from_any_string($string);
</pre>
<p>This method returns a Data::GUID object for the given string, trying all known string interpretations. An exception is thrown if the value is not a valid GUID string.</p> <h3>best_guess</h3>
<pre>  my $value = get_value_from_ether;
  my $guid = Data::GUID-&gt;best_guess($value);
</pre>
<p>This method returns a Data::GUID object for the given value, trying everything it can. It works like &quot;from_any_string&quot;, but will also accept Data::UUID values. (In effect, this means that any sixteen byte value is acceptable.)</p> <h2>GUIDS INTO STRINGS</h2>
<p>These methods return various string representations of a GUID.</p> <h3>as_string</h3>
<p>This method returns a &quot;traditional&quot; GUID/UUID string representation. This is five hexadecimal strings, delimited by hyphens. For example:</p>

<pre>  B0470602-A64B-11DA-8632-93EBF1C0E05A
</pre>
<p>This method is also used to stringify Data::GUID objects.</p> <h3>as_hex</h3>
<p>This method returns a plain hexadecimal representation of the GUID, with a leading &quot;0x&quot;. For example:</p>

<pre>  0xB0470602A64B11DA863293EBF1C0E05A
</pre> <h3>as_base64</h3>
<p>This method returns a base-64 string representation of the GUID. For example:</p>

<pre>  sEcGAqZLEdqGMpPr8cDgWg==
</pre> <h2>OTHER METHODS</h2> <h3>compare_to_guid</h3>
<p>This method compares a GUID to another GUID and returns -1, 0, or 1, as do other comparison routines.</p> <h3>as_binary</h3>
<p>This method returns the packed binary representation of the GUID. At present this method relies on Data::GUID's underlying use of Data::UUID. It is not guaranteed to continue to work the same way, or at all. <i>Caveat invocator</i>.</p> <h2>IMPORTING</h2>
<p>Data::GUID does not export any subroutines by default, but it provides a few routines which will be imported on request. These routines may be called as class methods, or may be imported to be called as subroutines. Calling them by fully qualified name is incorrect.</p>

<pre>  use Data::GUID qw(guid);
  my $guid = guid;             # OK
  my $guid = Data::GUID-&gt;guid; # OK
  my $guid = Data::GUID::guid; # NOT OK
</pre> <h3>guid</h3>
<p>This routine returns a new Data::GUID object.</p> <h3>guid_string</h3>
<p>This returns the string representation of a new GUID.</p> <h3>guid_hex</h3>
<p>This returns the hex representation of a new GUID.</p> <h3>guid_base64</h3>
<p>This returns the base64 representation of a new GUID.</p> <h3>guid_from_anything</h3>
<p>This returns the result of calling the &quot;from_any_string&quot; method.</p> <h2>TODO</h2>
<ul> <li>add namespace support</li> <li>remove dependency on wretched Data::UUID</li> <li>make it work on 5.005</li>
</ul> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTOR</h2>
<p>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

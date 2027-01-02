---
title: "Net::Radius::Dictionary(3)"
name: "net-radius-dictionary"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-radius-dictionary/"
description: "Net::Radius::Dictionary – RADIUS dictionary parser"
---

<p>Net::Radius::Dictionary – RADIUS dictionary parser</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::Radius::Dictionary;
  my $dict = new Net::Radius::Dictionary "/etc/radius/dictionary";
  $dict-&gt;readfile("/some/other/file");
  my $num = $dict-&gt;attr_num('User-Name');
  my $name = $dict-&gt;attr_name(1);
  my $vsa_num = $dict-&gt;vsattr_num(9, 'cisco-avpair');
  my $vsa_name = $dict-&gt;vsattr_name(9, 1);</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple module that reads a RADIUS dictionary file and parses it, allowing conversion between dictionary names and numbers. Vendor-Specific attributes are supported in a way consistent to the standards.</p>
<p>A few earlier versions of this module attempted to make dictionaries case-insensitive. This proved to be a very bad decision. From this version on, this tendency is reverted: Dictionaries and its contents are to be case-sensitive to prevent random, hard to debug failures in production code.</p> <h3>METHODS</h3>
<dl> 
<dt><b>new($dict_file, ...)</b></dt> 
<dd>Returns a new instance of a Net::Radius::Dictionary object. This object will have no attributes defined, as expected. <p>If given an (optional) list of filenames, it calls <i>readfile</i> for you for all of them, in the given order.</p> </dd> 
<dt><b>-&gt;readfile($dict_file)</b></dt> 
<dd>Parses a dictionary file and learns the mappings to use. It can be called multiple times for the same object. The result will be that new entries will override older ones, thus you could load a default dictionary and then have a smaller dictionary that override specific entries.</dd> 
<dt><b>-&gt;vendor_num($vendorname)</b></dt> 
<dd>Return the vendor number for the given vendor name.</dd> 
<dt><b>-&gt;attr_num($attrname)</b></dt> 
<dd>Returns the number of the named attribute.</dd> 
<dt><b>-&gt;attr_type($attrname)</b></dt> 
<dd>Returns the type (<i>string</i>, <i>integer</i>, <i>ipaddr</i>, or <i>time</i>) of the named attribute.</dd> 
<dt><b>-&gt;attr_name($attrnum)</b></dt> 
<dd>Returns the name of the attribute with the given number.</dd> 
<dt><b>-&gt;attr_numtype($attrnum)</b></dt> 
<dd>Returns the type of the attribute with the given number.</dd> 
<dt><b>-&gt;attr_has_val($attrnum)</b></dt> 
<dd>Returns a true or false value, depending on whether or not the numbered attribute has any known value constants.</dd> 
<dt><b>-&gt;val_has_name($attrnum)</b></dt> 
<dd>Alternate (bad) name for <i>attr_has_val</i>.</dd> 
<dt><b>-&gt;val_num($attrnum, </b><b>$valname</b><b>)</b></dt> 
<dd>Returns the number of the named value for the attribute number supplied.</dd> 
<dt><b>-&gt;val_name($attrnum, </b><b>$valnumber</b><b>)</b></dt> 
<dd>Returns the name of the numbered value for the attribute number supplied.</dd>
</dl>
<p>There is an equivalent family of accessor methods for Vendor-Specific attributes and its values. Those methods are identical to their standard attributes counterparts with two exceptions. Their names have a <i>vsa</i> prepended to the accessor name and the first argument to each one is the vendor code on which they apply.</p> <h2>CAVEATS</h2>
<p>This module is mostly for the internal use of Net::Radius::Packet, and may otherwise cause insanity and/or blindness if studied.</p> <h2>AUTHOR</h2>
<p>Christopher Masto &lt;chris@netmonger.net&gt;, Luis E. Muñoz &lt;luismunoz@cpan.org&gt; contributed the VSA code.</p> <h2>SEE ALSO</h2>
<p>Net::Radius::Packet</p>

---
title: "JE::Object::RegExp(3)"
name: "je-object-regexp"
section: "3"
letter: "j"
url: "/docs/linux/man/3-je-object-regexp/"
description: "JE::Object::RegExp – JavaScript regular expression (RegExp object) class"
---

<p>JE::Object::RegExp – JavaScript regular expression (RegExp object) class</p> <h2>SYNOPSIS</h2>
<pre><code>  use JE;
  use JE::Object::RegExp;
  $j = new JE;
  $js_regexp = new JE::Object::RegExp $j, "(.*)", 'ims';
  $perl_qr = $js_regexp-&gt;value;
  $some_string =~ $js_regexp; # You can use it as a qr//</code></pre><h2>DESCRIPTION</h2>
<p>This class implements JavaScript regular expressions for JE.</p>
<p>See JE::Types for a description of most of the interface. Only what is specific to JE::Object::RegExp is explained here.</p>
<p>A RegExp object will stringify the same way as a &quot;qr//&quot;, so that you can use &quot;=~&quot; on it. This is different from the return value of the &quot;to_string&quot; method (the way it stringifies in JS).</p>
<p>Since JE's regular expressions use Perl's engine underneath, the features that Perl provides that are not part of the ECMAScript spec are supported, except for &quot;(?s)&quot; and &quot;(?m)&quot;, which don't do anything, and &quot;(?|...)&quot;, which is unpredictable.</p>
<p>In versions prior to 0.042, a hyphen adjacent to &quot;\d&quot;, &quot;\s&quot; or &quot;\w&quot; in a character class would be unpredictable (sometimes a syntax error). Now it is interpreted literally. This matches what most implementations do, which happens to be the same as Perl's behaviour. (It is a syntax error in ECMAScript.)</p> <h2>METHODS</h2>
<dl> 
<dt>value</dt> 
<dd>Returns a Perl &quot;qr//&quot; regular expression. <p>If the regular expression or the string that is being matched against it contains characters outside the Basic Multilingual Plane (whose character codes exceed 0xffff), the behavior is undefined--for now at least. I still need to solve the problem caused by JS's unintuitive use of raw surrogates. (In JS, &quot;/../&quot; will match a surrogate pair, which is considered to be one character in Perl. This means that the same regexp matched against the same string will produce different results in Perl and JS.)</p> </dd> 
<dt>class</dt> 
<dd>Returns the string 'RegExp'.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>JE</dt> 
 
<dt>JE::Types</dt> 
 
<dt>JE::Object</dt> 

</dl>

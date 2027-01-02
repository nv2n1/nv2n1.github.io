---
title: "JE::String(3)"
name: "je-string"
section: "3"
letter: "j"
url: "/docs/linux/man/3-je-string/"
description: "JE::String – JavaScript string value"
---

<p>JE::String – JavaScript string value</p> <h2>SYNOPSIS</h2>
<pre><code>  use JE;
  use JE::String;
  $j = JE-&gt;new;
  $js_str = new JE::String $j, "etetfyoyfoht";
  $perl_str = $js_str-&gt;value;
  $js_str-&gt;to_object; # retuns a new JE::String::Object;</code></pre><h2>DESCRIPTION</h2>
<p>This class implements JavaScript string values for JE. The difference in use between this and JE::Object::String is that that module implements string <i>objects,</i> while this module implements the <i>primitive</i> values.</p>
<p>The stringification operator is overloaded.</p> <h2>THE FUNCTION</h2>
<p>There are two exportable functions, &quot;surrogify&quot; and &quot;desurrogify&quot;, which convert characters outside the BMP into surrogate pairs, and convert surrogate pairs in the string input argument into the characters they represent, respectively, and return the modified string. E.g.:</p>

<pre>  use JE::String qw 'desurrogify surrogify';
  
  {
          no warnings 'utf8';
          $str = &quot;\x{d834}\x{dd2b}&quot;;
  }
  $str = desurrogify $str;  # $str now contains &quot;\x{1d12b}&quot; (double flat)
  $str = surrogify $str;    # back to &quot;\x{d834}\x{dd2b}&quot;
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>JE</dt> 
 
<dt>JE::Types</dt> 
 
<dt>JE::Object::String</dt> 

</dl>

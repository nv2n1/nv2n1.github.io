---
title: "JE::Object::Date(3)"
name: "je-object-date"
section: "3"
letter: "j"
url: "/docs/linux/man/3-je-object-date/"
description: "JE::Object::Date – JavaScript Date object class"
---

<p>JE::Object::Date – JavaScript Date object class</p> <h2>SYNOPSIS</h2>
<pre><code>  use JE;
  $j = new JE;
  $js_date = new JE::Object::Date $j;
  $js_date-&gt;value; # 1174886940.466
  "$js_date";      # Sun Mar 25 22:29:00 2007 -0700</code></pre><h2>DESCRIPTION</h2>
<p>This class implements JavaScript Date objects for JE.</p> <h2>METHODS</h2>
<p>See JE::Types and JE::Object for descriptions of most of the methods. Only what is specific to JE::Object::Date is explained here.</p>
<dl> 
<dt>value</dt> 
<dd>Returns the date as the number of seconds since the epoch, with up to three decimal places.</dd> 
<dt>class</dt> 
<dd>Returns the string 'Date'.</dd>
</dl> <h2>SEE ALSO</h2>
<p>JE, JE::Types, JE::Object</p>

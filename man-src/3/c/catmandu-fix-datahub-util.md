---
title: "Catmandu::Fix::Datahub::Util(3)"
name: "catmandu-fix-datahub-util"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-datahub-util/"
description: "Catmandu::Fix::Datahub – Utility functions and generic fixes developed for the Datahub project"
---

<p>Catmandu::Fix::Datahub – Utility functions and generic fixes developed for the Datahub project</p> <h2>SYNOPSIS</h2>
<pre><code>  use Catmandu::Fix::Datahub::Util;</code></pre><h2>DESCRIPTION</h2>
<pre>  use Catmandu::Fix::Datahub::Util;
</pre>
<dl> 
<dt>&quot;declare_source($fixer, $var, $declared_var)&quot;</dt> 
<dd>For an item $var, which is a path (as a string) in a Catmandu fix, assign the value at the path to $declared_var, which is a variable that was previously declared in the fix code:  <pre>  my $f_var = $self-&gt;fixer-&gt;generate_var();
  $code .= &quot;my ${f_var};&quot;;
  $code .= declare_source($self-&gt;fixer, 'foo.bar', $f_var);
    </pre> </dd> 
<dt>&quot;walk($fixer, $path, $key, $h)&quot;</dt> 
<dd>Walk through a $path (as an arrayref) until at $key. Assign the value of $key to $h. $h must be declared in the fix code.  <pre>  my $f_var = $self-&gt;fixer-&gt;generate_var();
  $code .= &quot;my ${f_var};&quot;;
  $code .= walk($self-&gt;fixer, ['foo', 'bar'], $f_var);
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Pieter De Praetere &lt;pieter@packed.be&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017- PACKED vzw</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Catmandu</p>

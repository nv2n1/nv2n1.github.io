---
title: "Catmandu::Fix::Datahub(3)"
name: "catmandu-fix-datahub"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-datahub/"
description: "Catmandu::Fix::Datahub – Utility functions and generic fixes developed for the Datahub project"
---

<p>Catmandu::Fix::Datahub – Utility functions and generic fixes developed for the Datahub project</p> <h2>SYNOPSIS</h2>
<p>Catmandu::Fix::Datahub::Util:</p><pre><code>  use Catmandu::Fix::Datahub::Util;</code></pre><p>Catmandu::Fix::Bind::each:</p><pre><code>  do each(path: demo, var: d)
    
    copy_field(d.key, var.$append)
  
  end</code></pre><h2>DESCRIPTION</h2> <h3>Catmandu::Fix::Datahub::Util</h3>
<p>Utility functions for use in Catmandu fixes.</p>
<dl> 
<dt>&quot;declare_source($fixer, $var, $declared_var)&quot;</dt> 
 
<dt>&quot;walk($fixer, $path, $key, $h)&quot;</dt> 

</dl> <h3>Catmandu::Fix::Bind::each</h3>
<p>A bind to iterate over a hash.</p> <h2>AUTHOR</h2>
<p>Pieter De Praetere &lt;pieter@packed.be&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017- PACKED vzw</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Catmandu</p>

---
title: "Declare::Constraints::Simple::Library::Exportable(3)"
name: "declare-constraints-simple-library-exportable"
section: "3"
letter: "d"
url: "/docs/linux/man/3-declare-constraints-simple-library-exportable/"
description: "Declare::Constraints::Simple::Library::Exportable – Export Facilities"
---

<p>Declare::Constraints::Simple::Library::Exportable – Export Facilities</p> <h2>DESCRIPTION</h2>
<p>This contains the constraint export logic of the module.</p> <h2>METHODS</h2> <h3>import($flag, @args)</h3>
<pre>  use ExportableModule-&gt;All;
  # or
  use ExportableModule-Only =&gt; qw(Constraint1 ...);
  # or
  use ExportableModule-Library;
</pre>
<p>Exports the constraints to the calling namespace. This includes all libraries in Declare::Constraints::Simple::Library, that package itself (providing all default constraints) or Declare::Constraints::Simple itself as a shortcut.</p>
<p>Possible flags are</p>
<dl> 
<dt>All</dt> 
<dd>Imports all constraints registered in the class and its base classes.</dd> 
<dt>Only</dt> 
<dd> <pre>  use Declare::Constraints::Simple::Library::Scalar-Only =&gt; 'HasLength';
    </pre> <p>The above line would only import the &quot;HasLength&quot; constraints from the &quot;Scalar&quot; default library. Note however, that you could also just have said</p>  <pre>  use Declare::Constraints::Simple-Only =&gt; 'HasLength';
    </pre> <p>as both &quot;::Simple&quot; and &quot;::Simple::Library&quot; work on all default libraries.</p> </dd> 
<dt>Library</dt> 
<dd>You can use this to define your own constraint library. For more information, see Declare::Constraints::Simple::Library::Base.</dd>
</dl> <h3><b>_build_handle_map()</b></h3>
<p>Internal method to build constraint-to-class mappings.</p> <h3>_export_all($target, $handle_map)</h3>
<p>Internal method. Exports all handles in $handle_map into the $target namespace.</p> <h3>_export_these($target, $handle_map, @constraints)</h3>
<p>Internal method. Exports all @constraints from $handle_map into the $target namespace.</p> <h2>SEE ALSO</h2>
<p>Declare::Constraints::Simple, Declare::Constraints::Simple::Library, Declare::Constraints::Simple::Library::Base</p> <h2>AUTHOR</h2>
<p>Robert 'phaylon' Sedlacek &quot;&lt;phaylon@dunkelheit.at&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This module is free software, you can redistribute it and/or modify it under the same terms as perl itself.</p>

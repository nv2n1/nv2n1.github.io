---
title: "Attean::API::BulkUpdatableModel(3)"
name: "attean-api-bulkupdatablemodel"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-api-bulkupdatablemodel/"
description: "Attean::API::BulkUpdatableModel – Role representing models that can perform bulk update operations"
---

<p>Attean::API::BulkUpdatableModel – Role representing models that can perform bulk update operations</p> <h2>VERSION</h2>
<p>This document describes Attean::API::BulkUpdatableModel version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;</code></pre><h2>DESCRIPTION</h2>
<p>This is a Moo role for Attean::API::MutableModels that can perform bulk update operations.</p>
<p>Model-provided mutating methods (e.g. &quot;load_triples&quot;, &quot;add_iter&quot;, and &quot;add_list&quot;) are automatically wrapped in matching &quot;begin_bulk_updates&quot; and &quot;end_bulk_updates&quot; calls.</p>
<p>Read-only model methods (e.g. &quot;get_quads&quot;, &quot;get_bindings&quot;, &quot;count_quads&quot;, &quot;get_graphs&quot;, &quot;subject&quot;, &quot;predicate&quot;, &quot;object&quot;, and &quot;graph&quot;) are automatically preceded by a &quot;end_bulk_updates&quot; call.</p> <h2>REQUIRED METHODS</h2>
<p>Classes consuming this role must provide the following methods:</p>
<dl> 
<dt>&quot;begin_bulk_updates&quot;</dt> 
<dd>Indicates that all subsequent updates (until a call to &quot;end_bulk_updates&quot;) should be performed in bulk.</dd> 
<dt>&quot;end_bulk_updates&quot;</dt> 
<dd>Indicates that pending bulk updates should be performed. The model must allow calls to this method, even when no matching call to &quot;begin_bulk_updates&quot; was made.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

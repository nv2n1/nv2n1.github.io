---
title: "CPAN::Meta::Merge(3)"
name: "cpan-meta-merge"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-meta-merge/"
description: "CPAN::Meta::Merge – Merging CPAN Meta fragments"
---

<p>CPAN::Meta::Merge – Merging CPAN Meta fragments</p> <h2>VERSION</h2>
<p>version 2.150010</p> <h2>SYNOPSIS</h2>
<pre><code> my $merger = CPAN::Meta::Merge-&gt;new(default_version =&gt; "2");
 my $meta = $merger-&gt;merge($base, @additional);</code></pre> <h2>METHODS</h2> <h3>new</h3>
<p>This creates a CPAN::Meta::Merge object. It takes one mandatory named argument, &quot;version&quot;, declaring the version of the meta-spec that must be used for the merge. It can optionally take an &quot;extra_mappings&quot; argument that allows one to add additional merging functions for specific elements.</p>
<p>The &quot;extra_mappings&quot; arguments takes a hash ref with the same type of structure as described in CPAN::Meta::Spec, except with its values as one of the defined merge strategies or a code ref to a merging function.</p>

<pre>  my $merger = CPAN::Meta::Merge-&gt;new(
      default_version =&gt; '2',
      extra_mappings =&gt; {
          'optional_features' =&gt; \&amp;custom_merge_function,
          'x_custom' =&gt; 'set_addition',
          'x_meta_meta' =&gt; {
              name =&gt; 'identical',
              tags =&gt; 'set_addition',
          }
      }
  );
</pre> <h3>merge(@fragments)</h3>
<p>Merge all @fragments together. It will accept both CPAN::Meta objects and (possibly incomplete) hashrefs of metadata.</p> <h2>MERGE STRATEGIES</h2>
<p>&quot;merge&quot; uses various strategies to combine different elements of the CPAN::Meta objects. The following strategies can be used with the extra_mappings argument of &quot;new&quot;:</p>
<dl> 
<dt>identical</dt> 
<dd>The elements must be identical</dd> 
<dt>set_addition</dt> 
<dd>The union of two array refs  <pre>  [ a, b ] U [ a, c]  = [ a, b, c ]
    </pre> </dd> 
<dt>uniq_map</dt> 
<dd>Key value pairs from the right hash are merged to the left hash. Key collisions are only allowed if their values are the same. This merge function will recurse into nested hash refs following the same merge rules.</dd> 
<dt>improvise</dt> 
<dd>This merge strategy will try to pick the appropriate predefined strategy based on what element type. Array refs will try to use the &quot;set_addition&quot; strategy, Hash refs will try to use the &quot;uniq_map&quot; strategy, and everything else will try the &quot;identical&quot; strategy.</dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>Adam Kennedy &lt;adamk@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by David Golden, Ricardo Signes, Adam Kennedy and Contributors.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

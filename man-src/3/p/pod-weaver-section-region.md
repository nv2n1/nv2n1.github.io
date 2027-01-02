---
title: "Pod::Weaver::Section::Region(3)"
name: "pod-weaver-section-region"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-weaver-section-region/"
description: "Pod::Weaver::Section::Region – find a region and put its contents in place where desired"
---

<p>Pod::Weaver::Section::Region – find a region and put its contents in place where desired</p> <h2>VERSION</h2>
<p>version 4.020</p> <h2>OVERVIEW</h2>
<p>This section will find and include a located hunk of Pod. In general, it will find a region with the specified name, such as:</p>

<pre>  =begin :myfoo
  =head1 More Pod Here
  =end :myfoo
</pre>
<p>In other words, if your configuration include:</p>

<pre>  [Region]
  region_name = myfoo
</pre>
<p>...then this weaver will look for &quot;=begin :myfoo&quot; ( and &quot;=for :myfoo&quot; and... ) and include it at the appropriate location in your output.</p>
<p>Since you'll probably want to use Region several times, and that will require giving each use a unique name, you can omit &quot;region_name&quot; if you provide a plugin name, and it will default to the plugin name. In other words, the configuration above could be specified just as:</p>

<pre>  [Region / myfoo]
</pre>
<p>If the &quot;required&quot; attribute is given, and true, then an exception will be raised if this region can't be found.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>required</h3>
<p>A boolean value specifying whether this region is required to be present or not. Defaults to false.</p>
<p>If it's enabled and the region can't be found an exception will be raised.</p> <h3>region_name</h3>
<p>The name of this region. Defaults to the plugin name.</p> <h3>allow_nonpod</h3>
<p>A boolean value specifying whether nonpod regions are allowed or not. Defaults to false.</p>
<p>&quot;nonpod&quot; regions are regions <i>without</i> a &quot;:&quot; prefix as explained in perlpodspec</p>

<pre>  # region_name = myregion
  # is_pod = false
  =begin myregion
  # region_name = myregion
  # is_pod = true
  =begin :myregion
</pre> <h3>flatten</h3>
<p>A boolean value specifying whether the region's contents should be flattened or not. Defaults to true.</p>

<pre>  #unflattened
  =begin :myregion
  =head1
  =end :myregion
  #flattened
  =head1
</pre> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

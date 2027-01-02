---
title: "Module::Package::RDF(3)"
name: "module-package-rdf"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-package-rdf/"
description: "Module::Package::RDF – drive your distribution with RDF"
---

<p>Module::Package::RDF – drive your distribution with RDF</p> <h2>SYNOPSIS</h2>
<p>In your Makefile.PL:</p><pre><code>  use inc::Module::Package 'RDF';</code></pre><p>That's all folks!</p><h2>DESCRIPTION</h2>
<p>Really simple Makefile.PL.</p> <h2>FLAVOURS</h2>
<p>Currently this module only defines the &quot;:standard&quot; flavour.</p> <h3>:standard</h3>
<p>This is the default, so the following are equivalent:</p>

<pre>  use inc::Module::Package 'RDF';
  use inc::Module::Package 'RDF:standard';
</pre>
<p>In addition to the inherited behavior, this flavour uses the following plugins:</p>
<ul> <li>AutoLicense</li> <li>AutoManifest</li> <li>Copyright</li> <li>Credits</li> <li>DOAP</li> <li>DOAPChangeSets</li> <li>RDF</li> <li>ReadmeFromPod</li> <li>TrustMetaYml</li>
</ul>
<p>And sets &quot;static_config&quot; and &quot;sign&quot;.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>Module::Package, Module::Install::RDF, Module::Install::DOAP, Module::Install::DOAPChangeSets .</p>
<p>&lt;http://www.perlrdf.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2011-2013 by Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>

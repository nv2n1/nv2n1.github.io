---
title: "Module::Install::AutoManifest(3)"
name: "module-install-automanifest"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install-automanifest/"
description: "Module::Install::AutoManifest – generate MANIFEST automatically"
---

<p>Module::Install::AutoManifest – generate MANIFEST automatically</p> <h2>VERSION</h2>
<p>Version 0.003</p> <h2>SYNOPSIS</h2>
<p>In Makefile.PL:</p><pre><code>  auto_manifest;</code></pre><p>In MANIFEST.SKIP:</p><pre><code>  # put your list of patterns here
  ^\.git/
  ^your-crazy-files-whatever$</code></pre><p>In MANIFEST:</p><pre><code>  Nothing, remove it</code></pre><h2>METHODS</h2> <h3>auto_manifest</h3>
<p>This extension to Module::Install adds behavior for automatically generating MANIFEST.</p>
<p>Before &quot;make distdir&quot;, &quot;make manifest&quot; will be run for you automatically. Likewise, &quot;make distclean&quot; will remove your automatically-generated MANIFEST.</p> <h2>AUTHOR</h2>
<p>Hans Dieter Pearcey, &quot;&lt;hdp at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-module-install-automanifest at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Module-Install-AutoManifest&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Module::Install::AutoManifest
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Module-Install-AutoManifest&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Module-Install-AutoManifest&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Module-Install-AutoManifest&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Module-Install-AutoManifest&gt;</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>Module::Install</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008 Hans Dieter Pearcey, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

---
title: "Module::Install::Bundle(3)"
name: "module-install-bundle"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install-bundle/"
description: "Module::Install::Bundle – Bundle distributions along with your distribution"
---

<p>Module::Install::Bundle – Bundle distributions along with your distribution</p> <h2>SYNOPSIS</h2>
<p>Have your Makefile.PL read as follows:</p><pre><code>  use inc::Module::Install;
  
  name      'Foo-Bar';
  all_from  'lib/Foo/Bar.pm';
  requires  'Baz' =&gt; '1.60';
  
  # one of either:
  bundle    'Baz' =&gt; '1.60';
  # OR:
  auto_bundle;
  
  WriteAll;</code></pre><h2>DESCRIPTION</h2>
<p>Module::Install::Bundle allows you to bundle a CPAN distribution within your distribution. When your end-users install your distribution, the bundled distribution will be installed along with yours, unless a newer version of the bundled distribution already exists on their local filesystem.</p>
<p>While bundling will increase the size of your distribution, it has several benefits:</p>

<pre>  Allows installation of bundled distributions when CPAN is unavailable
  Allows installation of bundled distributions when networking is unavailable
  Allows everything your distribution needs to be packaged in one place
</pre>
<p>Bundling differs from auto-installation in that when it comes time to install, a bundled distribution will be installed based on the distribution bundled with your distribution, whereas with auto-installation the distribution to be installed will be acquired from CPAN and then installed.</p> <h2>METHODS</h2>
<ul> <li><b>auto_bundle()</b> <p>Takes no arguments, will bundle every distribution specified by a requires(). When you, as a module author, do a &quot;perl Makefile.PL&quot; the latest versions of the distributions to be bundled will be acquired from CPAN and placed in <i>inc/BUNDLES/</i>.</p> </li> <li>bundle($name, $version) <p>Takes a list of key/value pairs specifying a distribution name and version number. When you, as a module author, do a perl Makefile.PL the distributions that you specified with bundle() will be acquired from CPAN and placed in <i>inc/BUNDLES/</i>.</p> </li> <li>bundle_deps($name, $version) <p>Same as &quot;bundle&quot;, except that all dependencies of the bundled modules are also detected and bundled. To use this function, you need to declare the minimum supported perl version first, like this:</p>  <pre>    perl_version( '5.005' );
    </pre> </li> <li>auto_bundle_deps <p>Same as &quot;auto_bundle&quot;, except that all dependencies of the bundled modules are also detected and bundled. This function has the same constraints as bundle_deps.</p> </li>
</ul> <h2>BUGS</h2>
<p>Please report any bugs to (patches welcome):</p>

<pre>    http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Module-Install
</pre> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;autrijus@autrijus.org&gt;</p>
<p>Documentation by Adam Foxson &lt;afoxson@pobox.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003, 2004, 2005 by Audrey Tang &lt;autrijus@autrijus.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

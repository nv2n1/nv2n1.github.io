---
title: "Moose::Manual::Support(3)"
name: "moose-manual-support"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-manual-support/"
description: "Moose::Manual::Support – Policies regarding support, releases, and compatibility."
---

<p>Moose::Manual::Support – Policies regarding support, releases, and compatibility.</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SUPPORT POLICY</h2>
<p>There are two principles to Moose's policy of supported behavior.</p>
<dl> 
<dt>1.</dt> 
<dd>Moose favors correctness over everything.</dd> 
<dt>2.</dt> 
<dd>Moose supports documented and tested behavior, not accidental behavior or side effects.</dd>
</dl>
<p>If a behavior has never been documented or tested, the behavior is <i>officially</i> undefined. Relying upon undocumented and untested behavior is done at your own risk.</p>
<p>If a behavior is documented or tested but found to be incorrect later, the behavior will go through a deprecation period. During the deprecation period, use of that feature will cause a warning. Eventually, the deprecated feature will be removed.</p>
<p>In some cases, it is not possible to deprecate a behavior. In this case, the behavior will simply be changed in a major release.</p> <h2>RELEASE SCHEDULE AND TYPES</h2>
<p>Moose has no set release schedule.</p>
<p>If contentious, a trial release will be made first, with some amount of delay before making a stable release.</p>
<p>Minor releases are made as needed between major releases. A minor release is defined as one that makes every attempt to preserve backwards compatibility. Currently this means that we did not introduce any new dependency conflicts, and that we did not make any changes to documented or tested behavior (this typically means that minor releases will not change any existing tests in the test suite, although they can add new ones). A minor release can include new features and bug fixes.</p>
<p>Major releases may be backwards incompatible. Moose prioritizes correctness over backwards compatibility or performance; see the DEPRECATION POLICY to understand how backwards incompatible changes are announced.</p> <h2>DEPRECATION POLICY</h2>
<p>Moose has always prioritized correctness over performance and backwards compatibility.</p>
<p>Major deprecations or API changes are documented in the Changes file as well as in Moose::Manual::Delta. The Moose developers will also make an effort to warn users of upcoming deprecations and breakage through the Moose blog (http://blog.moose.perl.org).</p>
<p>Deprecated APIs will be preserved for at least one year <i>after the major</i> <i>release which deprecates that API</i>. Deprecated APIs will only be removed in a major release.</p>
<p>Moose will also warn during installation if the version of Moose being installed will break an installed dependency. Unfortunately, due to the nature of the Perl install process these warnings may be easy to miss.</p> <h2>BACKWARDS COMPATIBILITY</h2>
<p>We try to ensure compatibility by having a extensive test suite (last count over 18000 tests), as well as testing a number of packages (currently just under 100 packages) that depend on Moose before any release.</p>
<p>The current list of downstream dependencies that are tested is in &quot;xt/author/test-my-dependents.t&quot;.</p> <h2>VERSION NUMBERS</h2> <h3>Current version numbering scheme</h3>
<p>Given the slowed pace of development, Moose version numbers have reverted to a simple monotonic increasing scheme. Larger changes may be indicated by a bump of a more significant digit, for example a move from version 2.5008 to 2.6000 would indicate a larger change than moving from 2.5008 to 2.5009.</p> <h3>Prior to version 2.4000</h3>
<p>Moose version numbers consist of three parts, in the form X.YYZZ. The X is the &quot;special magic number&quot; that only gets changed for really big changes. Think of this as being like the &quot;5&quot; in Perl 5.12.1.</p>
<p>The YY portion is the major version number. Moose uses even numbers for stable releases, and odd numbers for trial releases. The ZZ is the minor version, and it simply increases monotonically. It starts at &quot;00&quot; each time a new major version is released.</p>
<p>Semantically, this means that any two releases which share a major version should be API-compatible with each other. In other words, 2.0200, 2.0201, and 2.0274 are all API-compatible.</p> <h3>Prior to version 2.0</h3>
<p>Prior to version 2.0, Moose version numbers were monotonically incrementing two decimal values (0.01, 0.02, ... 1.11, 1.12, etc.).</p>
<p>Moose was declared production ready at version 0.18 (via &lt;http://www.perlmonks.org/?node_id=608144&gt;).</p> <h2>PERL VERSION COMPATIBILITY</h2>
<p>As of version 2.16, Moose will officially support being run on perl 5.10.1+. Our current policy is to support the earliest version of Perl shipped in the latest stable release of any major operating system (this tends to mean CentOS). We will provide at least six months notice (two major releases) when we decide to increase the officially supported Perl version.</p>
<p>&quot;Officially supported&quot; does not mean that these are the only versions of Perl that Moose will work with. Our declared perl dependency will remain at 5.8.3 as long as our test suite continues to pass on 5.8.3. What this does mean is that the core Moose dev team will not be spending any time fixing bugs on versions that aren't officially supported, and new contributions will not be rejected due to being incompatible with older versions of perl except in the most trivial of cases. We will, however, still welcome patches to make Moose compatible with earlier versions, if other people are still interested in maintaining compatibility. As such, the current minimum required version of 5.8.3 will remain for as long as downstream users are happy to assist with maintenance.</p>
<p>Note that although performance regressions are acceptable in order to maintain backwards compatibility (as long as they only affect the older versions), functionality changes and buggy behavior will not be. If it becomes impossible to provide identical functionality between modern Perl versions and unsupported Perl versions, we will increase our declared perl dependency instead.</p> <h2>CONTRIBUTING</h2>
<p>Moose has an open contribution policy. Anybody is welcome to submit a patch. Please see Moose::Manual::Contributing for more details.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

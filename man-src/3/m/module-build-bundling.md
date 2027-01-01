---
title: "Module::Build::Bundling(3)"
name: "module-build-bundling"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-build-bundling/"
description: "Module::Build::Bundling – How to bundle Module::Build with a distribution"
---

<p>Module::Build::Bundling – How to bundle Module::Build with a distribution</p> <h2>SYNOPSIS</h2>
<pre><code>  # Build.PL
  use inc::latest 'Module::Build';
  Module::Build-&gt;new(
    module_name =&gt; 'Foo::Bar',
    license =&gt; 'perl',
  )-&gt;create_build_script;</code></pre><h2>DESCRIPTION</h2>
<p><b>WARNING -- THIS IS AN EXPERIMENTAL FEATURE</b></p>
<p>In order to install a distribution using Module::Build, users must have Module::Build available on their systems. There are two ways to do this. The first way is to include Module::Build in the &quot;configure_requires&quot; metadata field. This field is supported by recent versions CPAN and CPANPLUS and is a standard feature in the Perl core as of Perl 5.10.1. Module::Build now adds itself to &quot;configure_requires&quot; by default.</p>
<p>The second way supports older Perls that have not upgraded CPAN or CPANPLUS and involves bundling an entire copy of Module::Build into the distribution's &quot;inc/&quot; directory. This is the same approach used by Module::Install, a modern wrapper around ExtUtils::MakeMaker for Makefile.PL based distributions.</p>
<p>The &quot;trick&quot; to making this work for Module::Build is making sure the highest version Module::Build is used, whether this is in &quot;inc/&quot; or already installed on the user's system. This ensures that all necessary features are available as well as any new bug fixes. This is done using the experimental inc::latest module, available on CPAN.</p>
<p>A &quot;normal&quot; Build.PL looks like this (with only the minimum required fields):</p>

<pre>  use Module::Build;
  Module::Build-&gt;new(
    module_name =&gt; 'Foo::Bar',
    license     =&gt; 'perl',
  )-&gt;create_build_script;
</pre>
<p>A &quot;bundling&quot; Build.PL replaces the initial &quot;use&quot; line with a nearly transparent replacement:</p>

<pre>  use inc::latest 'Module::Build';
  Module::Build-&gt;new(
    module_name =&gt; 'Foo::Bar',
    license =&gt; 'perl',
  )-&gt;create_build_script;
</pre>
<p>For <i>authors</i>, when &quot;Build dist&quot; is run, Module::Build will be automatically bundled into &quot;inc&quot; according to the rules for inc::latest.</p>
<p>For <i>users</i>, inc::latest will load the latest Module::Build, whether installed or bundled in &quot;inc/&quot;.</p> <h2>BUNDLING OTHER CONFIGURATION DEPENDENCIES</h2>
<p>The same approach works for other configuration dependencies -- modules that <i>must</i> be available for Build.PL to run. All other dependencies can be specified as usual in the Build.PL and CPAN or CPANPLUS will install them after Build.PL finishes.</p>
<p>For example, to bundle the Devel::AssertOS::Unix module (which ensures a &quot;Unix-like&quot; operating system), one could do this:</p>

<pre>  use inc::latest 'Devel::AssertOS::Unix';
  use inc::latest 'Module::Build';
  Module::Build-&gt;new(
    module_name =&gt; 'Foo::Bar',
    license =&gt; 'perl',
  )-&gt;create_build_script;
</pre>
<p>The &quot;inc::latest&quot; module creates bundled directories based on the packlist file of an installed distribution. Even though &quot;inc::latest&quot; takes module name arguments, it is better to think of it as bundling and making available entire <i>distributions</i>. When a module is loaded through &quot;inc::latest&quot;, it looks in all bundled distributions in &quot;inc/&quot; for a newer module than can be found in the existing @INC array.</p>
<p>Thus, the module-name provided should usually be the &quot;top-level&quot; module name of a distribution, though this is not strictly required. For example, Module::Build has a number of heuristics to map module names to packlists, allowing users to do things like this:</p>

<pre>  use inc::latest 'Devel::AssertOS::Unix';
</pre>
<p>even though Devel::AssertOS::Unix is contained within the Devel-CheckOS distribution.</p>
<p>At the current time, packlists are required. Thus, bundling dual-core modules, <i>including Module::Build</i>, may require a 'forced install' over versions in the latest version of perl in order to create the necessary packlist for bundling. This limitation will hopefully be addressed in a future version of Module::Build.</p> <h3>WARNING -- How to Manage Dependency Chains</h3>
<p>Before bundling a distribution you must ensure that all prerequisites are also bundled and load in the correct order. For Module::Build itself, this should not be necessary, but it is necessary for any other distribution. (A future release of Module::Build will hopefully address this deficiency.)</p>
<p>For example, if you need &quot;Wibble&quot;, but &quot;Wibble&quot; depends on &quot;Wobble&quot;, your Build.PL might look like this:</p>

<pre>  use inc::latest 'Wobble';
  use inc::latest 'Wibble';
  use inc::latest 'Module::Build';
  Module::Build-&gt;new(
    module_name =&gt; 'Foo::Bar',
    license =&gt; 'perl',
  )-&gt;create_build_script;
</pre>
<p>Authors are strongly suggested to limit the bundling of additional dependencies if at all possible and to carefully test their distribution tarballs on older versions of Perl before uploading to CPAN.</p> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p>
<p>Development questions, bug reports, and patches should be sent to the Module-Build mailing list at &lt;module-build@perl.org&gt;.</p>
<p>Bug reports are also welcome at &lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Module-Build&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), inc::latest, Module::Build(3), Module::Build::API(3), Module::Build::Cookbook(3),</p>

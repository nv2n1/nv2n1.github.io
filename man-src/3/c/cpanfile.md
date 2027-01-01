---
title: "cpanfile(3)"
name: "cpanfile"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanfile/"
description: "cpanfile – A format for describing CPAN dependencies for Perl applications"
---

<p>cpanfile – A format for describing CPAN dependencies for Perl applications</p> <h2>SYNOPSIS</h2>
<pre><code>  requires 'Plack', '1.0'; # 1.0 or newer
  requires 'JSON', '&gt;= 2.00, &lt; 2.80';
  recommends 'JSON::XS', '2.0';
  conflicts 'JSON', '&lt; 1.0';
  on 'test' =&gt; sub {
    requires 'Test::More', '&gt;= 0.96, &lt; 2.0';
    recommends 'Test::TCP', '1.12';
  };
  on 'develop' =&gt; sub {
    recommends 'Devel::NYTProf';
  };
  feature 'sqlite', 'SQLite support' =&gt; sub {
    recommends 'DBD::SQLite';
  };</code></pre><h2>VERSION</h2>
<p>This document describes cpanfile format version 1.0.</p> <h2>DESCRIPTION</h2>
<p>&quot;cpanfile&quot; describes CPAN dependencies required to execute associated Perl code.</p> <h2>SYNTAX</h2>
<dl> 
<dt>requires, recommends, suggests, conflicts</dt> 
<dd> <pre>  requires $module, $version_requirement;
    </pre> <p>Describes the requirement for a module. See CPAN::Meta::Spec for the meanings of each requirement type.</p> <p>When version requirement is omitted, it is assumed that 0 is passed, meaning any version of the module would satisfy the requirement.</p> <p>Version requirement can either be a version number or a string that satisfies &quot;Version Ranges&quot; in CPAN::Meta::Spec, such as &quot;&gt;= 1.0, != 1.1&quot;.</p> <p>Note that, per CPAN::Meta::Spec, when a plain version number is given, it means the version <i>or newer</i> is required. If you want a specific version for a module, use the specific range syntax, i.e. &quot; == 2.1 &quot;.</p> </dd> 
<dt>on</dt> 
<dd> <pre>  on $phase =&gt; sub { ... };
    </pre> <p>Describe requirements for a specific phase. Available phases are &quot;configure&quot;, &quot;build&quot;, &quot;test&quot;, &quot;runtime&quot; and &quot;develop&quot;.</p> </dd> 
<dt>feature</dt> 
<dd> <pre>  feature $identifier, $description =&gt; sub { ... };
    </pre> <p>Group requirements with features. Description can be omitted, when it is assumed to be the same as identifier. See &quot;optional_features&quot; in CPAN::Meta::Spec for more details.</p> </dd> 
<dt>configure_requires, build_requires, test_requires, author_requires</dt> 
<dd> <pre>  configure_requires $module, $version;
  # on 'configure' =&gt; sub { requires $module, $version }
  build_requires $module, $version;
  # on 'build' =&gt; sub { requires $module, $version };
  test_requires $module, $version;
  # on 'test' =&gt; sub { requires $module, $version };
  author_requires $module, $version;
  # on 'develop' =&gt; sub { requires $module, $version };
    </pre> <p>Shortcut for &quot;requires&quot; in specific phase. This is mainly provided for compatibilities with Module::Install DSL.</p> </dd>
</dl> <h2>USAGE</h2>
<p>&quot;cpanfile&quot; is a format to describe dependencies. How to use this file is dependent on the tools reading/writing it.</p>
<p>Usually, you're expected to place the &quot;cpanfile&quot; in the root of the directory containing the associated code.</p>
<p>Tools supporting &quot;cpanfile&quot; format (e.g. cpanm and carton) will automatically detect the file and install dependencies for the code to run.</p>
<p>There are also tools to support converting cpanfile to CPAN toolchain compatible formats, such as Module::CPANfile, Dist::Zilla::Plugin::Prereqs::FromCPANfile, Module::Install::CPANfile, so that &quot;cpanfile&quot; can be used to describe dependencies for a CPAN distribution as well.</p>
<p>The cpanfile-dump tool can be used to dump dependencies.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>The format (DSL syntax) is inspired by Module::Install and Module::Build::Functions.</p>
<p>&quot;cpanfile&quot; specification (this document) is based on Ruby's Gemfile &lt;http://bundler.io/v1.3/man/gemfile.5.html&gt; specification.</p> <h2>SEE ALSO</h2>
<p>CPAN::Meta::Spec Module::Install Carton</p>

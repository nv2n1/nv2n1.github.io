---
title: "Debian::Control::FromCPAN(3)"
name: "debian-control-fromcpan"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-control-fromcpan/"
description: "Debian::Control::FromCPAN – fill debian/control from unpacked CPAN distribution"
---

<p>Debian::Control::FromCPAN – fill debian/control from unpacked CPAN distribution</p> <h2>SYNOPSIS</h2>
<pre><code>    my $c = Debian::Control::FromCPAN-&gt;new();
    $c-&gt;discover_dependencies( { ... } );
    $c-&gt;prune_perl_deps;
    Debian::Control::FromCPAN inherits from L&lt;Debian::Control&gt;.</code></pre><h2>METHODS</h2>
<dl> 
<dt>discover_dependencies( [ { options hash } ] )</dt> 
<dd>Discovers module dependencies and fills the dependency fields in <i>debian/control</i> accordingly. <p>Options:</p> </dd>
</dl> <dl> 
<dt>apt_contents</dt> 
<dd>An instance of Debian::AptContents to be used when locating to which package a required module belongs.</dd> 
<dt>dpkg_available</dt> 
<dd>An instance of Dpkg::Index to be used when checking whether the locally available package is the required version. For example:  <pre>    my $available = Dpkg::Index-&gt;new(type =&gt; CTRL_INFO_PKG);
    $available-&gt;load(&quot;$Dpkg::ADMINDIR/available&quot;);
    </pre> </dd> 
<dt>dir</dt> 
<dd>The directory where the cpan distribution was unpacked.</dd> 
<dt>intrusive</dt> 
<dd>A flag indicating permission to use Module::Depends::Intrusive for discovering dependencies in case Module::Depends fails. Since this requires loading all Perl modules in the distribution (and running their BEGIN blocks (and the BEGIN blocks of their dependencies, recursively), it is recommended to use this only when dealing with trusted sources.</dd> 
<dt>require_deps</dt> 
<dd>If true, causes the method to die if some a package for some dependency cannot be found. Otherwise only a warning is issued.</dd> 
<dt>verbose</dt> 
 
<dt>wnpp_query</dt> 
<dd>An instance of Debian::WNPP::Query to be used when checking for WNPP bugs of depended upon packages.</dd>
</dl> <p>Returns a list of module names for which no suitable Debian packages were found.</p> <dl> 
<dt>find_debs_for_modules <i>dep hash</i>[, APT contents[, verbose[, DPKG available]]]</dt> 
<dd>Scans the given hash of dependencies ( module =&gt; version ) and returns matching Debian package dependency specification (as an instance of Debian::Dependencies class) and a list of missing modules. <p>Installed packages and perl core are searched first, then the APT contents.</p> <p>If a Dpkg::Index object is passed, also check the available package version.</p> </dd> 
<dt>prune_simple_perl_dep</dt> 
<dd>Input:</dd>
</dl> <dl> 
<dt>dependency object</dt> 
<dd>shall be a simple dependency (no alternatives)</dd> 
<dt>(optional) build dependency flag</dt> 
<dd>true value indicates the dependency is a build-time one</dd>
</dl> <p>The following checks are made</p>
<dl> 
<dt>dependencies on &quot;perl-modules*&quot; and &quot;libperl*&quot;</dt> 
<dd>These are replaced with &quot;perl&quot; as per Perl policy.</dd> 
<dt>dependencies on &quot;perl-base&quot; and build-dependencies on &quot;perl&quot; or &quot;perl-base&quot;</dt> 
<dd>These are removed, unless they specify a version greater than the one available in &quot;oldstable&quot; or the dependency relation is not &quot;&gt;=&quot; or &quot;&gt;&gt;&quot;.</dd>
</dl> <p>Return value:</p>
<dl> 
<dt>undef</dt> 
<dd>if the dependency is redundant.</dd> 
<dt>pruned dependency</dt> 
<dd>otherwise. &quot;perl-modules*&quot; and &quot;libperl*&quot; replaced with &quot;perl&quot;.</dd>
</dl> 
<dl> 
<dt>prune_perl_dep</dt> 
<dd>Similar to &quot;prune_simple_perl_dep&quot;, but supports alternative dependencies. If any of the alternatives is redundant, the whole dependency is considered redundant.</dd> 
<dt>prune_perl_deps</dt> 
<dd>Remove redundant (build-)dependencies on perl, libperl, perl-modules and perl-base.</dd>
</dl> <h2>CLASS METHODS</h2>
<dl> 
<dt>module_name_to_pkg_name</dt> 
<dd>Receives a perl module name like &quot;Foo::Bar&quot; and returns a suitable Debian package name for it, like &quot;libfoo-bar-perl&quot;.</dd>
</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2009, 2010, 2012 Damyan Ivanov dmn@debian.org</p>
<p>Copyright (C) 2019, 2020, 2024 gregor herrmann gregoa@debian.org</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

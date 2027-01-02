---
title: "DhMakePerl::Utils(3)"
name: "dhmakeperl-utils"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dhmakeperl-utils/"
description: "DhMakePerl::Utils – helper routines for dh-make-perl and alike"
---

<p>DhMakePerl::Utils – helper routines for dh-make-perl and alike</p> <h2>SYNOPSIS</h2>
<pre><code>    use DhMakePerl::Utils qw(is_core_module);
    my $v = is_core_module('Test::More', '1.002');
    my $v = nice_perl_ver('5.010001');</code></pre><h2>FUNCTIONS</h2>
<p>None of he following functions is exported by default.</p>
<dl> 
<dt>apt_cache</dt> 
<dd>Evaluate the creation of an AptPkg::Cache, and return it on success</dd> 
<dt>find_cpan_module</dt> 
<dd>Returns CPAN::Module object that corresponds to the supplied argument. Returns undef if no module is found by CPAN. <p>If the CPAN module needs to be configured in some way, that should be done before calling this function.</p> </dd> 
<dt>find_cpan_distribution</dt> 
<dd>Returns CPAN::Distribution object that corresponds to the supplied argument. Returns undef if no distribution is found by CPAN. <p>If the CPAN module needs to be configured in some way, that should be done before calling this function.</p> </dd> 
<dt>is_core_perl_package <i>package</i></dt> 
<dd>Returns true value if the given package is a core Perl package, i.e. one of &quot;perl&quot;, &quot;perl-base&quot;, &quot;perl-modules-X.Y&quot;, &quot;libperlX.Y&quot;, and &quot;perl-xs-dev&quot;. <p>Having this in a central routine makes it easier to add/remove packages in the list.</p> </dd> 
<dt>is_core_module <i>module</i>, <i>version</i></dt> 
<dd>Returns the version of the &quot;perl&quot; package containing the given <i>module</i> (at least version <i>version</i>). <p>Returns &quot;undef&quot; if <i>module</i> is not a core module (anymore) in the current &quot;perl&quot; release.</p> </dd> 
<dt>nice_perl_ver <i>version_string</i></dt> 
<dd>Re-formats perl version to match Debian's perl package versions. <p>For example 5.010 (and 5.01) is converted to 5.10.</p> </dd> 
<dt>core_module_perls <i>module</i>[, <i>min-version</i>]</dt> 
<dd>Returns a list of Perl versions that have <i>module</i>. If <i>min-version</i> is given, the list contains only Perl versions containing <i>module</i> at least version <i>min-version</i>.</dd> 
<dt>find_core_perl_dependency( $module[, $version] )</dt> 
<dd>return a dependency on perl containing the required module version. If the module is not available in any perl released by Debian, or if it is not in the current perl anymore, return undef.</dd> 
<dt>split_version_relation <i>string</i></dt> 
<dd>Splits the string, typically found in dependency fields' values in CPAN META into relation and version. If no relation is found in the string, &quot;&gt;=&quot; is assumed. <p>Returns a list of relation and version. The relation is suitable for using in Debian package dependency version requirements.</p> <p>For example</p> </dd>
</dl> <dl> 
<dt>split_version_relation('0.45') returns ( '&gt;=', '0.45' )</dt> 
 
<dt>split_version_relation('&lt; 0.56') returns ( '&lt;&lt;', '0.56' )</dt> 

</dl>  <h2>COPYRIGHT &amp; LICENSE</h2>
<dl> 
<dt>Copyright (C) 2008, 2009, 2010 Damyan Ivanov &lt;dmn@debian.org&gt;</dt> 

</dl>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p>

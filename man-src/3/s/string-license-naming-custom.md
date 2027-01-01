---
title: "String::License::Naming::Custom(3)"
name: "string-license-naming-custom"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-license-naming-custom/"
description: "String::License::Naming – names of licenses and license naming schemes"
---

<p>String::License::Naming – names of licenses and license naming schemes</p> <h2>VERSION</h2>
<p>Version v0.0.11</p> <h2>SYNOPSIS</h2>
<pre><code>    use String::License::Naming::Custom;
    my $obj = String::License::Naming::Custom-&gt;new( schemes =&gt; [qw(spdx internal)] );
    my $schemes = [ $obj-&gt;list_schemes ];  # =&gt; is_deeply [ 'spdx', 'internal' ]
    my $license = [ grep { /^(Expat|Perl)$/ } $obj-&gt;list_licenses ];  # =&gt; is_deeply ['Perl']
    # use and prefer Debian-specific identifiers
    $schemes = [ $obj-&gt;add_scheme('debian') ];  # =&gt; is_deeply [ 'debian', 'spdx', 'internal' ]
    $license = [ grep { /^(Expat|Perl)$/ } $obj-&gt;list_licenses ];  # =&gt; is_deeply [ 'Expat', 'Perl' ]</code></pre><h2>DESCRIPTION</h2>
<p>String::License::Naming enumerates supported licenses matching an ordered set of naming schemes, or enumerates the names of supported license naming schemes.</p>
<p>Some licenses are known by different names. E.g. the license &quot;MIT&quot; according to SPDX is named &quot;Expat&quot; in Debian.</p>
<p>Some licenses are not always represented. E.g. &quot;Perl&quot; is a (discouraged) license in Debian while it is a relationship of several licenses with SPDX (and that expression is recommended in Debian as well).</p>
<p>By default, licenses are matched using naming schemes &quot;[ 'spdx', 'internal' ]&quot;, which lists all supported licenses, preferrably by their SPDX name or as fallback by an internal name.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new</dt> 
<dd> <pre>    my $names = String::License::Naming-&gt;new;
    my $spdx_names = String::License::Naming-&gt;new( schemes =&gt; ['spdx'] );
    </pre> <p>Constructs and returns a String::License::Naming object.</p> <p>Takes an optional array as named argument <b>schemes</b>. both ordering by which name licenses should be presented, and limiting which licenses to cover.</p> <p>When omitted, the default schemes array &quot;[ 'spdx', 'internal' ]&quot; is used, which includes all supported licenses, and they are presented by their SPDX name when defined or otherwise by a semi-stable internal name.</p> <p>When passing an empty array reference, all supported licenses are included, presented by a semi-stable internal potentially multi-word description.</p> </dd>
</dl> <h2>FUNCTIONS</h2>
<dl> 
<dt>add_scheme</dt> 
<dd>Takes a string representing a license naming scheme to use, favored over existing schemes in use. <p>Returns array of schemes in use after addition.</p> </dd> 
<dt>list_schemes</dt> 
<dd>Returns a list of license naming schemes in use.</dd> 
<dt>list_available_schemes</dt> 
<dd>Returns a list of all license naming schemes available.</dd> 
<dt>list_licenses</dt> 
<dd>Returns a list of licensing patterns covered by this object instance, each labeled by shortname according to current set of schemes.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jonas Smedegaard &quot;&lt;dr@jones.dk&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<pre>  Copyright © 2023 Jonas Smedegaard
</pre>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU Affero General Public License as published by the Free Software Foundation, either version 3, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Affero General Public License for more details.</p>
<p>You should have received a copy of the GNU Affero General Public License along with this program. If not, see &lt;https://www.gnu.org/licenses/&gt;.</p>

---
title: "String::License::Naming::SPDX(3)"
name: "string-license-naming-spdx"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-license-naming-spdx/"
description: "String::License::Naming::SPDX – licenses as named by SPDX"
---

<p>String::License::Naming::SPDX – licenses as named by SPDX</p> <h2>VERSION</h2>
<p>Version v0.0.11</p> <h2>SYNOPSIS</h2>
<pre><code>    use String::License::Naming::SPDX;
    my $spdx = String::License::Naming::SPDX-&gt;new;
    my $license = [ grep { /^(Expat|Perl)$/ } $spdx-&gt;list_licenses ];  # =&gt; is_deeply ['Perl']</code></pre><h2>DESCRIPTION</h2>
<p>String::License::Naming enumerates supported licenses matching an ordered set of naming schemes, or enumerates the names of supported license naming schemes.</p>
<p>Some licenses are known by different names. E.g. the license &quot;MIT&quot; according to SPDX is named &quot;Expat&quot; in Debian.</p>
<p>Some licenses are not always represented. E.g. &quot;Perl&quot; is a (discouraged) license in Debian while it is a relationship of several licenses with SPDX (and that expression is recommended in Debian as well).</p>
<p>By default, licenses are matched using naming schemes &quot;[ 'spdx', 'internal' ]&quot;, which lists all supported licenses, preferrably by their SPDX name or as fallback by an internal name.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new</dt> 
<dd>Constructs and returns a String::License::Naming object. <p>Includes all licenses defined by SPDX, and presents them by their SPDX shortname.</p> </dd>
</dl> <h2>FUNCTIONS</h2>
<dl> 
<dt>list_schemes</dt> 
<dd>Returns a list of license naming schemes in use.</dd> 
<dt>list_licenses</dt> 
<dd>Returns a list of all licensing patterns covered by SPDX, each labeled by SPDX shortname.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jonas Smedegaard &quot;&lt;dr@jones.dk&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<pre>  Copyright © 2023 Jonas Smedegaard
</pre>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU Affero General Public License as published by the Free Software Foundation, either version 3, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Affero General Public License for more details.</p>
<p>You should have received a copy of the GNU Affero General Public License along with this program. If not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 103:</dt> 
<dd>'=item' outside of any '=over'</dd>
</dl>

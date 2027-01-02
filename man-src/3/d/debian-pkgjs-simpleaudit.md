---
title: "Debian::PkgJs::SimpleAudit(3)"
name: "debian-pkgjs-simpleaudit"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-pkgjs-simpleaudit/"
description: "Debian::PkgJS::SimpleAudit – Perl module to get security advisories from NPM registry"
---

<p>Debian::PkgJS::SimpleAudit – Perl module to get security advisories from NPM registry</p> <h2>SYNOPSIS</h2>
<pre><code>  use Debian::PkgJS::SimpleAudit;
  
  my $audit = advisories('/path/to/nodejs/module');
  # OR
  my $audit = advisories('@babel/runtime', '0.7.16');
  
  if($audit) {
      print STDERR $audit;
      exit 1;
  }</code></pre><h2>DESCRIPTION</h2>
<p>Debian::PkgJS::SimpleAudit provides a single function to get security advisories from NPM registry.</p> <h3>EXPORT</h3>
<dl> 
<dt><b>advisories()</b></dt> 
<dd>This function build a query to get all NPM security advisories for the given JS module. It returns a string in the same format than &quot;&quot;npm audit&quot;&quot; <i>(empty if no advisories are available)</i>. <p><b>advisories()</b> takes one or two arguments:</p> </dd>
</dl> <dl> 
<dt><b>advisories('/path/to/module')</b>: use name and version found in package.json <i>(or package.yaml)</i>.</dt> 
 
<dt><b>advisories($name,$version)</b>: use given module name and version</dt> 

</dl>  <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright Yadd &lt;yadd@debian.org&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>On Debian systems, the complete text of version 2 of the GNU General Public License can be found in `/usr/share/common-licenses/GPL-2'. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>

---
title: "dpt-packagecheck(1)"
name: "dpt-packagecheck"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpt-packagecheck/"
description: "dpt-packagecheck – check package source for group policy consistency"
---

<p>dpt-packagecheck – check package source for group policy consistency</p> <h2>SYNOPSIS</h2>
<p>dpt packagecheck -c check-option...</p><p>dpt packagecheck -p package top-directory check-option...</p><h2>DESCRIPTION</h2>
<p><b>dpt packagecheck</b> performs various checks of package sources and tries to correct them in accordance with the policies of the Debian Perl Group.</p> <h3>Package selection options</h3>
<p><b>dpt packagecheck</b> can operate either on a single package, or on all packages maintained by the group.</p>
<p>To run the checks on all group packages, use the <b>-c</b> option with working directory containing <i>packages/</i> directory.</p>
<p>To run the checks on individual package, use <b>-p</b> <i>package</i> <i>top-directory</i>, where <i>top-directory</i> is the directory containing the <i>packages/</i> directory.</p> <h3>Repository interaction</h3>
<p>If the <b>-a</b> option is given, changes are committed to the repository by calling &quot;mr commit&quot;.</p>
<p>If the <b>-n</b> option is given, no changes are committed.</p>
<p>If neither option is given, <b>dpt packagecheck</b> asks for confirmation before calling &quot;mr commit&quot;.</p>
<p>Note that &quot;mr commit&quot; also pushes the changes to the remote repository.</p> <h3>Check selection options</h3>
<dl> 
<dt><b>-A</b></dt> 
<dd>Run all the checks.</dd> 
<dt><b>-V</b></dt> 
<dd>Add/fix &quot;Vcs-Git&quot; and &quot;Vcs-Browser&quot; fields in <i>debian/control</i> and remove &quot;XS-Vcs-(Svn|Git|Browser)&quot; fields.</dd> 
<dt><b>-H</b></dt> 
<dd>Add &quot;Homepage&quot; field to <i>debian/control</i> and remove &quot;Homepage&quot; pseudo-field.</dd> 
<dt><b>-M</b></dt> 
<dd>Check the &quot;Maintainer&quot; field of <i>debian/control</i> and make sure it is &quot;Debian Perl Group &lt;pkg-perl-maintainers@lists.alioth.debian.org&gt;&quot;.</dd> 
<dt><b>-D</b></dt> 
<dd><i>debian/control</i>: add &quot;${misc:Depends}&quot; to &quot;Depends&quot;.</dd> 
<dt><b>-d</b></dt> 
<dd><i>debian/copyright</i>: Substitute &quot;Format-Specification&quot; URL for DEP-5 revisions to anonscm.debian.org URL.</dd> 
<dt><b>-P</b></dt> 
<dd><i>debian/control</i>: substitute occurrences of dependencies like &quot;perl (&gt;= 5.6.0-{12,16})&quot; with dependencies on &quot;perl&quot; without a version.</dd> 
<dt><b>-O</b></dt> 
<dd><i>debian/control</i>: replace &quot;perl-modules&quot; with &quot;perl&quot;</dd> 
<dt><b>-W</b></dt> 
<dd><i>debian/watch</i>: change CPAN URLs to &lt;https://metacpan.org/release/Mod-Ule&gt; and update to ignore developer releases</dd> 
<dt><b>-C</b></dt> 
<dd>If <b>-W</b> is given, create <i>debian/watch</i> if it does not exist</dd> 
<dt><b>-R</b></dt> 
<dd><i>debian/rules</i>: rmdir /usr/\{lib,share\}/perl5 only if they exist; switch &quot;dh --with foo \$@&quot; to &quot;dh \$@ --with foo&quot;</dd>
</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<dl> 
<dt>Copyright 2011-2013, Salvatore Bonaccorso carnil@debian.org</dt> 
 
<dt>Copyright 2007, 2008, 2009, 2011, 2025 gregor herrmann gregoa@debian.org</dt> 
 
<dt>Copyright 2007, 2008 Damyan Ivanov dmn@debian.org</dt> 
 
<dt>Copyright 2007 David Paleino d.paleino@gmail.com</dt> 

</dl>
<p>Released under the terms of the GNU GPL version 2</p>

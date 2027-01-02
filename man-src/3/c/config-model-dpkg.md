---
title: "Config::Model::Dpkg(3)"
name: "config-model-dpkg"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-dpkg/"
description: "Config::Model::Dpkg – Edit and validate Dpkg source files"
---

<p>Config::Model::Dpkg – Edit and validate Dpkg source files</p> <h2>SYNOPSIS</h2>
<h3>invoke editor</h3><p>The following command must be run in a package source directory. When run, cme will load most files from "debian" directory and launch a graphical editor:</p><pre><code> cme edit dpkg</code></pre><p>You can choose to edit only "debian/control" or "debian/copyright":</p><pre><code> cme edit dpkg-control
 cme edit dpkg-copyright</code></pre><p>Or edit debian patches headers, all at once:</p><pre><code> cme edit dpkg-patches # note patches with 'es'</code></pre><p>Or one patch at a time:</p><pre><code> cme edit dpkg-patch debian/patches/foo</code></pre><p>Patch can be specified using the patch name:</p><pre><code> cme edit dpkg-patch foo</code></pre><h3>Just check dpkg files</h3><p>You can also use cme to run sanity checks on the source files:</p><pre><code> cme check dpkg</code></pre><h3>Fix warnings</h3><p>When run, cme may issue several warnings regarding the content of your file. You can choose to fix (most of) these warnings with the command:</p><pre><code> cme fix dpkg</code></pre><h3>check and arbitrary file</h3><p>You can specify another file to check:</p><pre><code>  cme check dpkg-copyright foobar</code></pre><p>This applies only to "dpkg-control", "dpkg-copyright" or "dpkg-patch".</p><h3>programmatic</h3><p>This code snippet will change the maintainer address in control file:</p><pre><code> use Config::Model ;
 use Log::Log4perl qw(:easy) ;
 my $model = Config::Model -&gt; new ( ) ;
 my $inst = $model-&gt;instance (root_class_name =&gt; 'Dpkg');
 $inst -&gt; config_root -&gt;load("control source Maintainer=foo@bedian.arg") ;
 $inst-&gt;write_back() ;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a configuration editor (and models) for the files of a Debian source package. (i.e. most of the files contained in the &quot;debian&quot; directory of a source package).</p>
<p>This module can also be used to modify safely the content of these files from a Perl programs.</p> <h2>user interfaces</h2>
<p>As mentioned in cme, several user interfaces are available:</p>
<ul> <li>A graphical interface is proposed by default if Config::Model::TkUI is installed.</li> <li>A Fuse virtual file system with option &quot;cme fusefs dpkg -fuse_dir &lt;mountpoint&gt;&quot; if Fuse is installed (Linux only)</li>
</ul> <h3>package dependency checks</h3>
<p>Package dependencies are checked on several points:</p>
<ul> <li>Whether the package is available in Debian (from sid to old-stable)</li> <li>If the package is a known virtual package. Known means listed in Debian packaging manual or known by the author. Feel free to log a bug against libconfig-model-dpkg-perl if a virtual package is missing. But please don't log a bug if the virtual package is used only during a transition.</li> <li>If a package older that the required version are available in Debian (from sid to old-stable). If not, cme will offer you the possibility to clean up the versioned dependency with &quot;cme fix dpkg&quot; command.</li> <li>The syntax of the dependency (including version requirement and arch specification).</li> <li>Consistency of alternate dependency for Perl libraries</li>
</ul>
<p>These checks only generate warnings. Most of these checks can be fixed with &quot;cme fix dpkg&quot; command.</p> <h2>Examples</h2> <h3>Migrate old package file</h3>
<p>Most of old syntax can be automatically migrated to newer parameters with</p>

<pre>  cme migrate dpkg
</pre>
<p>This migration can be limited to &quot;control&quot; or &quot;copyright&quot; files:</p>

<pre>  cme migrate dpkg-control
  cme migrate dpkg-copyright
</pre>
<p>Restore GPL summary to default value:</p>

<pre>  cme modify dpkg-copyright ~~ 'License:GPL text~'
</pre>
<p>Dump copyright file content in a format usable with &quot;cme modify&quot;:</p>

<pre>  $ cme dump dpkg-copyright
  Comment=&quot;Native package. This package is a spin-off from
  libconfig-model-perl. Upstream (who is also the debian packager)
  decided to create a Debian native package for the Debian specific
  parts of Config::Model&quot;
  Files:&quot;*&quot;
    Copyright=&quot;2005-2013, Dominique Dumont &lt;dod@debian.org&gt;&quot;
    License
      short_name=LGPL-2.1+ - -
  License:LGPL-2.1+
    text=&quot;   This program is free software; you can redistribute it and/or modify
     it under the terms of the GNU Lesser General Public License as
     published by the Free Software Foundation; either version 2.1 of the
     License, or (at your option) any later version.
     On Debian GNU/Linux systems, the complete text of version 2.1 of the GNU
     Lesser General Public License can be found in `/usr/share/common-licenses/LGPL-2.1'&quot; - -
</pre> <h3>modify a value with the command line:</h3>
<pre> cme modify dpkg-copyright ~~ 'Comment=&quot;Modified with cme&quot;'
</pre>
<p>Or apply more systematic changes. This example updates copyright years for all &quot;Files&quot; entries in &quot;debian/copyright&quot;:</p>

<pre> cme modify dpkg-copyright ~~ 'Files:~/./ Copyright=~&quot;s/2013/2014/&quot;'
</pre> <h3>remove an uploader from control files</h3>
<pre> cme modify dpkg control source Uploaders:-~/johndoe/
</pre>
<p>or</p>

<pre> cme modify dpkg-control ~~ source Uploaders:-~/dod/
</pre>
<p>If you want to remove a guy named Ian, you'll have to be a little more specific to avoid removing all debian developers:</p>

<pre> cme modify dpkg-control ~~ source Uploaders:-=&quot;Ian Smith&lt;iansmith@debian.org&gt;&quot;
</pre> <h3>add a new uploader</h3>
<p>The quotes are required otherwise bash will complain. These 2 commands give the same results:</p>

<pre> cme modify dpkg-control ~~ 'source Uploaders:&lt;&quot;John Doe&lt;johndoe@foo.com&gt;&quot;'
 cme modify dpkg-control ~~ 'source Uploaders:.push(&quot;John Doe&lt;johndoe@foo.com&gt;&quot;)'
</pre>
<p>Add an uploader to a sorted list of Uploaders (yes, insort, with a 'o', not &quot;insert&quot; with a 'e'):</p>

<pre> cme modify dpkg-control ~~ 'source Uploaders:.insort(&quot;John Doe&lt;johndoe@foo.com&gt;&quot;)'
</pre>
<p>The above command make sense only if the list is sorted. Let's sort the list of uploaders:</p>

<pre> cme modify dpkg-control ~~ 'source Uploaders:@'
 cme modify dpkg-control ~~ 'source Uploaders:.sort'
</pre>
<p>The 2 commands can be combined:</p>

<pre> cme modify dpkg-control ~~ 'source Uploaders:.sort Uploaders:.insort(&quot;John Doe&lt;johndoe@foo.com&gt;&quot;)'
</pre>
<p>The &quot;modify&quot; command of cme uses the syntax defined by Config::Model::Loader. See &quot;load string syntax&quot; in Config::Model::Loader</p> <h2>BUGS</h2>
<p>Config::Model design does not really cope well with some details of Debian patch header specification &lt;http://dep.debian.net/deps/dep3/&gt; (aka DEP-3).</p>
<p>Description and subject are both authorized, but only <b>one</b> of them is required and using the 2 is forbidden. So, both fields are accepted, but subject is stored as description in the configuration tree. &quot;cme fix&quot; or &quot;cme edit&quot; will write back a description field.</p> <h2>CONTRIBUTORS</h2>
<p>In alphabetical order:</p>

<pre> Andrej Shadura
 Axel Beckert
 Bas Couwenberg
 Cyrille Bollu
 Gregor Herrmann
 Guillem Jover
 Josh Triplett
 Paul Wise
 Ross Vandegrift
 Salvatore Bonaccorso
 Victor Westerhuis
 Walter Lozano
 Xavier Guimard
</pre>
<p>Many thanks to all.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, (dod at debian dot org)</p> <h2>SEE ALSO</h2>
<ul> <li>cme</li> <li>Config::Model</li> <li>http://github.com/dod38fr/config-model/wiki/Using-config-model</li>
</ul>

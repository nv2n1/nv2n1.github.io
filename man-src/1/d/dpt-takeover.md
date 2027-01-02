---
title: "dpt-takeover(1)"
name: "dpt-takeover"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpt-takeover/"
description: "dpt-takeover – take over a package for the Debian Perl Group"
---

<p>dpt-takeover – take over a package for the Debian Perl Group</p> <h2>SYNOPSIS</h2>
<pre><code>dpt takeover -t top-directory [option...] package...</code></pre><h2>DESCRIPTION</h2>
<p><b>dpt takeover</b> helps taking over a package and adopting its control files for maintenance by the Debian Perl group.</p>
<p><b>dpt takeover</b> first creates a local Git repository either from existing Git repository specified with the <b>-g</b> option, or by importing all package versions available on snapshot.debian.org via <b>gbp-import-dscs</b>(1).</p>
<p>Next <b>dpt takeover</b> adds suitable entries to <i>debian/changelog</i>, using information given by the <b>-m</b> or the <b>-a</b> options.</p>
<p>Next <b>dpt takeover</b> runs &quot;dpt-packagecheck -a -A -C -c&quot; to adjust the control fields.</p>
<p>Finally, the resulting Git repository is pushed to the Debian collaborative server, salsa.debian.org, unless the <b>-n</b> option is used.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b> <i>top-directory</i> <b>(mandatory)</b></dt> 
<dd>The location of the top level directory, containing <i>packages/</i>.</dd> 
<dt><b>-m</b> <i>URL</i></dt> 
<dd>The address of the message with which the previous maintainer requests adoption. It is included in the commit message and <i>debian/changelog</i>. <p>Conflicts with <b>-a</b>.</p> </dd> 
<dt><b>-a</b> <i>number</i></dt> 
<dd>RFA/ITA bug number. Suitable &quot;Closes: #nnnnnn&quot; is added to <i>debian/changelog</i>. <p>Conflicts with <b>-m</b>.</p> </dd> 
<dt><b>-g</b> <i>URL</i></dt> 
<dd>URL of an existing Git repository to clone. If not present gbp-import-dscs is used to prime the local Git repository from the package versions available on snapshot.debian.org.</dd> 
<dt><b>-n</b></dt> 
<dd>Local operation. The resulting Git repository is not pushed to salsa.debian.org.</dd>
</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008, 2009, 2013, 2014 Damyan Ivanov &lt;dmn@debian.org&gt;</p>
<p>Copyright 2008, 2011, 2018 gregor herrmann &lt;gregoa@debian.org&gt;</p>
<p>Copyright 2008, 2009, Ryan Niebur &lt;ryan@debian.org&gt;</p>
<p>This program is free software and can be distributed under the same terms as Perl.</p>

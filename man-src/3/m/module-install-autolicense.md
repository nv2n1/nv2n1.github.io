---
title: "Module::Install::AutoLicense(3)"
name: "module-install-autolicense"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install-autolicense/"
description: "Module::Install::AutoLicense – A Module::Install extension to automagically generate LICENSE files"
---

<p>Module::Install::AutoLicense – A Module::Install extension to automagically generate LICENSE files</p> <h2>SYNOPSIS</h2>
<pre><code>  # In Makefile.PL
  use inc::Module::Install;
  author 'Vestan Pants';
  license 'perl';
  auto_license;</code></pre><p>An appropriate "LICENSE" file will be generated for your distribution.</p><h2>DESCRIPTION</h2>
<p>Module::Install::AutoLicense is a Module::Install extension that generates a &quot;LICENSE&quot; file automatically whenever the author runs &quot;Makefile.PL&quot;. On the user side it does nothing.</p>
<p>When &quot;make distclean&quot; is invoked by the author, the &quot;LICENSE&quot; is removed.</p>
<p>The appropriate license to determined from the meta provided with the &quot;license&quot; command and the holder of the license from the &quot;author&quot; command.</p>
<p>Software::License is used to generate the &quot;LICENSE&quot; file.</p> <h2>COMMANDS</h2>
<p>This plugin adds the following Module::Install command:</p>
<dl> 
<dt>&quot;auto_license&quot;</dt> 
<dd>Does nothing on the user-side. On the author-side it will generate a &quot;LICENSE&quot; file according to the previously supplied &quot;license&quot; command. The &quot;holder&quot; of the license is determined from the &quot;author&quot; meta or may be specified using the &quot;holder&quot; parameter.  <pre>  auto_license( holder =&gt; 'Vestan Pants and Ivor Biggun' );
    </pre> <p>It is important to note that the &quot;auto_license&quot; must follow &quot;author&quot; and &quot;license&quot; commands in the &quot;Makefile.PL&quot; ( as demonstrated in the SYNOPSIS above ), otherwise the meta these commands provide will be unavailable to &quot;auto_license&quot;. Call it a feature.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Chris &quot;BinGOs&quot; Williams</p> <h2>LICENSE</h2>
<p>Copyright © Chris Williams</p>
<p>This module may be used, modified, and distributed under the same terms as Perl itself. Please see the license that came with your Perl distribution for details.</p> <h2>SEE ALSO</h2>
<p>Module::Install</p>
<p>Software::License</p>

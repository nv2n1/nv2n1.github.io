---
title: "Config::Model::models::Dpkg::Patches(3)"
name: "config-model-models-dpkg-patches"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-models-dpkg-patches/"
description: "Config::Model::models::Dpkg::Patches – Configuration class Dpkg::Patches"
---

<p>Config::Model::models::Dpkg::Patches – Configuration class Dpkg::Patches</p> <h2>DESCRIPTION</h2>
<p>Configuration classes used by Config::Model</p>
<p>Model of Debian package patch files of type quilt (3.0). I.e. patch files located in debian/patches</p> <h2>Elements</h2> <h3>patches - Debian patches applied to original sources</h3>
<p>Series of patches applied by Debian. Note that you cannot change the order of patches in the series. Use quilt for this task. Comments in series file are skipped and not shown in annotation. <i> Optional. Type hash of node of class Dpkg::Patch . </i></p> <h2>SEE ALSO</h2>
<ul> <li>cme</li> <li>Config::Model::models::Dpkg::Patch</li>
</ul> <h2>AUTHOR</h2>
<dl> 
<dt>Dominique Dumont</dt> 

</dl> <h2>COPYRIGHT</h2>
<dl> 
<dt>2010,2011 Dominique Dumont</dt> 

</dl> <h2>LICENSE</h2>
<dl> 
<dt>LGPL2</dt> 

</dl>

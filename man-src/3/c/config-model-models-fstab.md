---
title: "Config::Model::models::Fstab(3)"
name: "config-model-models-fstab"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-models-fstab/"
description: "Config::Model::models::Fstab – Configuration class Fstab"
---

<p>Config::Model::models::Fstab – Configuration class Fstab</p> <h2>DESCRIPTION</h2>
<p>Configuration classes used by Config::Model</p>
<p>static information about the filesystems. fstab contains descriptive information about the various file systems.</p> <h2>Elements</h2> <h3>fs - specification of one file system</h3>
<p>Each &quot;fs&quot; element contain the information about one filesystem. Each filesystem is referred in this model by a label constructed by the fstab parser. This label cannot be stored in the fstab file, so if you create a new file system, the label you will choose may not be stored and will be re-created by the fstab parser. <i> Optional. Type hash of node of class Fstab::FsLine . </i></p> <h2>SEE ALSO</h2>
<ul> <li>cme</li> <li>Config::Model::models::Fstab::FsLine</li>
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

---
title: "Config::Model::Dpkg::Lintian::Overrides(3)"
name: "config-model-dpkg-lintian-overrides"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-dpkg-lintian-overrides/"
description: "Config::Model::Dpkg::Lintian::Overrides – Checks lintian-overrides file"
---

<p>Config::Model::Dpkg::Lintian::Overrides – Checks lintian-overrides file</p> <h2>SYNOPSIS</h2>
<p>No synopsis. This class is to be used by Dpkg model.</p><h2>DESCRIPTION</h2>
<p>This class is derived from Config::Model::Value. Its purpose is to check the content of &quot;debian/*lintian-overrides&quot; and &quot;debian/source/lintian-overrides&quot; files.</p>
<p>Only the validity of the tags are checked. They are compared to the list of tags shipped in lintian package.</p>
<p>Unknown or obsolete tags trigger a warning.</p>
<p>Obsolete tags can be replaced with their new name with &quot;cme fix dpkg&quot;.</p> <h2>Limitations</h2>
<dl> 
<dt>•</dt> 
<dd>Syntax of lintian-overrides is not checked.</dd>
</dl> <h2>AUTHOR</h2>
<p>Dominique Dumont, ddumont [AT] cpan [DOT] org</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::Value, lintian</p>

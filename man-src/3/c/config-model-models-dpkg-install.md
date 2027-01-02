---
title: "Config::Model::models::Dpkg::Install(3)"
name: "config-model-models-dpkg-install"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-models-dpkg-install/"
description: "Config::Model::models::Dpkg::Install – Configuration class Dpkg::Install"
---

<p>Config::Model::models::Dpkg::Install – Configuration class Dpkg::Install</p> <h2>DESCRIPTION</h2>
<p>Configuration classes used by Config::Model</p>
<p>Contains the list of files to be installed by dh_install</p> <h2>Elements</h2> <h3>content</h3>
<p>a file or files to install. The end of the line tells the directory it should be installed in. The name of the files (or directories) to install should be given relative to the current directory, while the installation directory is given relative to the package build directory. You may use wildcards in the names of the files to install (in v3 mode and above).</p>
<p>Note that if you list exactly one filename or wildcard-pattern, with no explicit destination, then dh_install will automatically guess the destination to use, the same as if the --autodest option were used.</p>
<p>See <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7) and dh_install for more details. <i> Optional. Type list of uniline. </i></p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>cme</dd>
</dl>

---
title: "vim-registry(5)"
name: "vim-registry"
section: "5"
letter: "v"
url: "/docs/linux/man/5-vim-registry/"
description: "vim-registry – syntax for vim-addons registry files"
---

<p>vim-registry – syntax for vim-addons registry files</p> <h2>SYNOPSIS</h2>
<pre><code>PACKAGE-NAME.yaml</code></pre><h2>DESCRIPTION</h2>
<p>A registry file is a multi-document YAML file (i.e. it can be composed by several different YAML documents separated by “---” lines). Each YAML document represents a registry entry, that is the information describing a single addon.</p>
<p>Ideally, the registry directory contains one file per package shipping addons; with a filename obeying to the convention <i>PACKAGE-NAME.yaml</i>. Hence a single package can contribute to the registry with multiple entries described in a single YAML file.</p>
<p>For example, the “vim-scripts” package should ship a single <i>/usr/share/vim/registry/vim-scripts.yaml</i> file, containing one YAML document per shipped addon. The first lines of such file can look like the following:</p>
 <pre>addon: alternate
description: &quot;alternate pairing files (e.g. .c/.h) with short ex-commands&quot;
basedir: <i>/usr/share/vim-scripts/</i>
disabledby: &quot;let loaded_alternateFile = 1&quot;
files:
  - <i>plugin/a.vim</i>
  - <i>doc/alternate.txt</i>
---
addon: whatdomain
description: &quot;query the meaning of a Top Level Domain&quot;
basedir: <i>/usr/share/vim-scripts/</i>
disabledby: &quot;let loaded_whatdomain = 1&quot;
files:
  - <i>plugin/whatdomain.vim</i>
---
</pre> <p>Each registry entry may contain the following fields, to be typeset according to the YAML specification:</p>
<dl> 
<dt>addon (Required)</dt> 
<dd>Name of the addon.</dd> 
<dt>description (Required)</dt> 
<dd>Human understandable textual description of the addon.</dd> 
<dt>files (Required)</dt> 
<dd>List of the files which compose the addon and are required to be present in a component of the Vim runtime path for the addon to be enabled. Each file is specified relative to a component of the Vim runtime path.</dd> 
<dt>basedir (Optional)</dt> 
<dd>Directory where the files shipped by the addon (i.e., where the symlinks of the user/sysadm should point to) reside on the filesystem. Default is <i>/usr/share/vim/addons</i>.</dd> 
<dt>disabledby (Optional)</dt> 
<dd>Vim script command that can be used (usually by adding it to <i>~/.vimrc</i>) to prevent the addon from being used even when it is installed. The intended usage of this field is to “blacklist” an undesired addon whose files are available, and hence automatically loaded by Vim, in a component of the Vim runtime path.</dd>
</dl> <h2>AUTHOR</h2>
<p>James Vega &lt;jamessan@debian.org&gt;</p> <h2>SEE ALSO</h2>
<p><b>vim-addons</b>(1), <a href="http://www.yaml.org/">YAML specification</a></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010 James Vega</p>
<p>This program is free software, you can redistribute it and/or modify it under the terms of the GNU General Public License version 3 as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>

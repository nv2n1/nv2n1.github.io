---
title: "Module::Install::RTx::Remove(3)"
name: "module-install-rtx-remove"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install-rtx-remove/"
description: "Module::Install::RTx::Remove – RT extension installer (remove files)"
---

<p>Module::Install::RTx::Remove – RT extension installer (remove files)</p> <h2>DESCRIPTION</h2>
<p>Remove specified files. Intended to remove files from previously installed versions when upgrading code in place.</p> <h2>USAGE</h2>
<pre>    perl -MModule::Install::RTx::Remove -e &quot;RTxRemove([q(/full/dir/path/file_to_remove)])&quot;
</pre> <h2>METHODS</h2> <h3>RTxRemove</h3>
<p>Removes specified files.</p>
<p>Accepts: Arrayref of files to remove. Files should have a full directory path.</p>

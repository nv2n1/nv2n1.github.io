---
title: "git-annex-reinject(1)"
name: "git-annex-reinject"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-reinject/"
description: "git-annex-reinject – inject content of file back into annex"
---

<p>git-annex-reinject – inject content of file back into annex</p> <h2>SYNOPSIS</h2>
<p>git annex reinject [src dest]</p><p>git annex reinject --known [src]</p><h2>DESCRIPTION</h2>
<p>Moves the content of the src file or files into the annex. Only known file contents will be reinjected. Any unknown src files will be left unchanged.</p>
<p>This can be useful if you have obtained the content of a file from elsewhere and want to put it in the local annex. For example, if a file's content has been lost and you have a backup, you can restore the backup and reinject it into your local repository.</p>
<p>There are two ways to use this command. Specifying a src file and the name of a dest file (located inside the repository's working tree) injects the src file as the content of the dest file.</p>
<p> <br/> git annex reinject /tmp/foo.iso foo.iso</p>
<p>Or the <b>--known</b> option can be used to reinject all known src files, without needing to specify the dest file.</p>
<p> <br/> git annex reinject --known /tmp/*.iso</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--known</b></dt> 
 
 
<dd>With this option, each specified src file is hashed using the default key-value backend (or the one specified with <b>--backend</b>), and if git-annex has a record of the resulting key having been in the annex before, the content is reinjected.</dd> 
 
<dd>Note that, when using a key-value backend that includes the filename extension in the key, this will only work if the src files have the same extensions as the files with the same content that was originally added to git-annex.</dd> 
 
<dd>Note that this will reinject old versions of files that have been modified or deleted from the current git branch. Use git-annex-unused(1) to detect when such old and potentially unused files have been reinjected.</dd> 
<dt><b>--backend</b></dt> 
<dd>Specify the key-value backend to use when checking if a file is known with the <b>--known</b> option.</dd> 
<dt><b>--guesskeys</b></dt> 
<dd>With this option, each specified source file is checked to see if it has the name of a git-annex key, and if so it is imported as the content of that key.</dd> 
 
<dd>This can be used to pluck git-annex objects out of <b>lost+found</b>, as long as the original filename has not been lost, and is particularly useful when using key-value backends that don't hash to the content of a file.</dd> 
 
<dd>When the key-value backend does support hashing, the content of the file is verified before importing it.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-add(1)</p>
<p>git-annex-unused(1)</p>
<p>git-annex-fsck(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>

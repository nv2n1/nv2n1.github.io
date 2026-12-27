---
title: "git-lfs-merge-driver(1)"
name: "git-lfs-merge-driver"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-lfs-merge-driver/"
description: "git-lfs-merge-driver – Merge text-based LFS files"
---

<p>git-lfs-merge-driver – Merge text-based LFS files</p> <h2>SYNOPSIS</h2>
<pre><code>git lfs merge-driver [options]</code></pre><h2>DESCRIPTION</h2>
<p>Merge text files stored in Git LFS using the default Git merge machinery, or a custom merge driver if specified. Note that this, in general, does not support partial renames or copies because Git does not support them in this case.</p>
<p>This program is intended to be invoked automatically by Git and not by users manually. See CONFIGURATION for details on the configuration required for that.</p> <h2>OPTIONS</h2>
<p>--ancestor &lt;path&gt;</p>
<p>Specify the file containing the ancestor revision.</p>
<p>--current &lt;path&gt;</p>
<p>Specify the file containing the current revision.</p>
<p>--marker-size &lt;num&gt;</p>
<p>Specify the conflict marker size as an integer.</p>
<p>--other &lt;path&gt;</p>
<p>Specify the file containing the other revision.</p>
<p>--output</p>
<p>Specify the file into which the merged output will be written.</p>
<p>--program &lt;program&gt;</p>
<p>Specify a command, which is passed to the shell after substitution, that performs the actual merge. If this is not specified, git merge-file is invoked with appropriate arguments to perform the merge of the file.</p><p>See CONFIGURATION for the sequences which are substituted here.</p> <h2>CONFIGURATION</h2>
<p>Git allows the use of a custom merge driver for files based on the merge attribute set in .gitattributes. By default, when using git lfs track, this value is set to lfs.</p>
<p>Because Git LFS can be used to store both text and binary files and it isn’t always clear which behavior should be used, Git LFS does not enable this merge driver by default. However, if you know that some or all of your files are text files, then you can set the merge attribute for those files to lfs-text and use git config to set the merge driver like so:</p>
 <pre>$ git config merge.lfs-text.driver 'git lfs merge-driver --ancestor %O --current %A --other %B --marker-size %L --output %A'</pre> <p>This tells Git to invoke the custom Git LFS merge driver, which in turn uses Git’s merge machinery, to merge files where the merge attribute is set to lfs-text. Note that lfs-text here is an example and any syntactically valid value can be used.</p>
<p>If you are using a special type of file that needs rules different from Git’s standard merge machinery, you can also specify the --program option, which is passed to sh after substituting its own percent-encoded escapes:</p>

<p>•%A: the current version</p>

<p>•%B: the other version</p>

<p>•%D: the destination (i.e., output) version</p>

<p>•%O: the ancestor version</p>

<p>•%L: the conflict marker size</p>
<p>Note that the percent sign must typically be doubled to prevent Git from substituting its own values here. Therefore, specifying the default behavior explicitly looks like this:</p>
 <pre>$ git config merge.lfs-text.driver \
  'git lfs merge-driver --ancestor %O --current %A --other %B --marker-size %L --output %A --program '\''git merge-file --stdout --marker-size=%%L %%A %%O %%B &gt;%%D'\'''</pre> <p>The exit status from the custom command should be zero on success or non-zero on conflicts or other failure.</p>
<p>Note that if no merge driver is specified for the value of the merge attribute (as is the case by default with merge=lfs), then the default Git merge strategy is used. For LFS files, this means that Git will try to merge the pointer files, which usually is not useful.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-merge/">git-merge</a>(1), <a href="/docs/linux/man/1-git-merge-file/">git-merge-file</a>(1), <a href="/docs/linux/man/5-gitattributes/">gitattributes</a>(5)</p>
<p>Part of the git-lfs(1) suite.</p>

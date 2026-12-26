---

title: "git-feature(1)"
name: "git-feature"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-feature/"
description: "git-feature – Create/Merge feature branch"
---

<p><b>git-feature</b> - Create/Merge feature branch</p> 
<h2>DESCRIPTION</h2>
<p>Create or merge the given feature branch. The feature branch name is made from the <i>PREFIX</i>, the <i>SEPARATOR</i>, and the <i>NAME</i> joined together.</p>
<p>The default <i>PREFIX</i> is <b>feature</b> and <i>SEPARATOR</i> is <b>/</b>, which can be changed (see OPTIONS and GIT CONFIG for details).</p>
<p>The branch <i>NAME</i> may be specified as multiple words which will be joined with <b>-</b>. If the branch name contains the word <b>finish</b> or is another OPTION, <b>--</b> should be passed to stop OPTION parsing. See the EXAMPLES for details.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b> <i>PREFIX</i>, <b>--alias</b> <i>PREFIX</i>:</dt> 
 
<dt><b>-s</b> <i>SEPARATOR</i>, <b>--separator</b> <i>SEPARATOR</i>:</dt> 
 
<dt><b>-r</b> [REMOTE_NAME], <b>--remote</b> [REMOTE_NAME]:</dt> 
 
<dt><b>--from</b> START_POINT:</dt> 
 
<dt><b>finish</b>:</dt> 
 
<dt><b>--squash</b>:</dt> 
 
<dt><i>NAME</i>:</dt> 

</dl> <h2>GIT CONFIG</h2>
<p>You can configure the default branch prefix and separator via git config options.</p>
<dl> 
<dt><b>git-extras.feature.prefix</b>:</dt> 
 
<dt><b>git-extras.feature.separator</b>:</dt> 

</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Start a new feature:</dt> 
 
<dt>Finish a feature with --no-ff merge:</dt> 
 
<dt>Finish a feature with --squash merge:</dt> 
 
<dt>Publish a feature upstream:</dt> 
 
<dt>Use custom branch prefix:</dt> 
 
<dt>Use custom branch separator:</dt> 
 
<dt>Use custom branch prefix and separator from git config with multiple words:</dt> 
 
<dt>Use a <b>git-feature</b> option or the <b>finish</b> command as part of a branch name:</dt> 

</dl> <h2>AUTHOR</h2>
<p>Written by Jesús Espino &lt;<i>jespinog@gmail.com</i>&gt; <br/> Modified by Mark Pitman &lt;<i>mark.pitman@gmail.com</i>&gt; <br/> Modified by Carlos Prado &lt;<i>carlos.prado@cpradog.com</i>&gt; <br/> Modified by Austin Ziegler &lt;<i>halostatue@gmail.com</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;, <a href="/docs/linux/man/1-git-create-branch/">git-create-branch</a>(1), <a href="/docs/linux/man/1-git-delete-branch/">git-delete-branch</a>(1)</p>

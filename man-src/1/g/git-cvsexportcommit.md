---

title: "git-cvsexportcommit(1)"
name: "git-cvsexportcommit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-cvsexportcommit/"
description: "git-cvsexportcommit – Export a single commit to a CVS checkout"
---

<p>git-cvsexportcommit – Export a single commit to a CVS checkout</p> <h2>SYNOPSIS</h2>
<pre><code>git cvsexportcommit [-h] [-u] [-v] [-c] [-P] [-p] [-a] [-d &lt;cvsroot&gt;]
        [-w &lt;cvs-workdir&gt;] [-W] [-f] [-m &lt;msgprefix&gt;] [&lt;parent-commit&gt;] &lt;commit-id&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Exports a commit from Git to a CVS checkout, making it easier to merge patches from a Git repository into a CVS repository.</p>
<p>Specify the name of a CVS checkout using the -w switch or execute it from the root of the CVS working copy. In the latter case GIT_DIR must be defined. See examples below.</p>
<p>It does its best to do the safe thing, it will check that the files are unchanged and up to date in the CVS checkout, and it will not autocommit by default.</p>
<p>Supports file additions, removals, and commits that affect binary files.</p>
<p>If the commit is a merge commit, you must tell <i>git cvsexportcommit</i> what parent the changeset should be done against.</p> <h2>OPTIONS</h2>
<p>-c</p>
<p>Commit automatically if the patch applied cleanly. It will not commit if any hunks fail to apply or there were other problems.</p>
<p>-p</p>
<p>Be pedantic (paranoid) when applying patches. Invokes patch with --fuzz=0</p>
<p>-a</p>
<p>Add authorship information. Adds Author line, and Committer (if different from Author) to the message.</p>
<p>-d</p>
<p>Set an alternative CVSROOT to use. This corresponds to the CVS -d parameter. Usually users will not want to set this, except if using CVS in an asymmetric fashion.</p>
<p>-f</p>
<p>Force the merge even if the files are not up to date.</p>
<p>-P</p>
<p>Force the parent commit, even if it is not a direct parent.</p>
<p>-m</p>
<p>Prepend the commit message with the provided prefix. Useful for patch series and the like.</p>
<p>-u</p>
<p>Update affected files from CVS repository before attempting export.</p>
<p>-k</p>
<p>Reverse CVS keyword expansion (e.g. $Revision: 1.2.3.4$ becomes $Revision$) in working CVS checkout before applying patch.</p>
<p>-w</p>
<p>Specify the location of the CVS checkout to use for the export. This option does not require GIT_DIR to be set before execution if the current directory is within a Git repository. The default is the value of <i>cvsexportcommit.cvsdir</i>.</p>
<p>-W</p>
<p>Tell cvsexportcommit that the current working directory is not only a Git checkout, but also the CVS checkout. Therefore, Git will reset the working directory to the parent commit before proceeding.</p>
<p>-v</p>
<p>Verbose.</p> <h2>CONFIGURATION</h2>
<p>cvsexportcommit.cvsdir</p>
<p>The default location of the CVS checkout to use for the export.</p> <h2>EXAMPLES</h2>
<p>Merge one patch into CVS</p>  <pre>$ export GIT_DIR=~/project/.git
$ cd ~/project_cvs_checkout
$ git cvsexportcommit -v &lt;commit-sha1&gt;
$ cvs commit -F .msg &lt;files&gt;</pre>  <p>Merge one patch into CVS (-c and -w options). The working directory is within the Git Repo</p>  <pre>        $ git cvsexportcommit -v -c -w ~/project_cvs_checkout &lt;commit-sha1&gt;</pre>  <p>Merge pending patches into CVS automatically — only if you really know what you are doing</p>  <pre>$ export GIT_DIR=~/project/.git
$ cd ~/project_cvs_checkout
$ git cherry cvshead myhead | sed -n 's/^+ //p' | xargs -l1 git cvsexportcommit -c -p -v</pre>  <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>

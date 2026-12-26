---
title: "gitcvs-migration(7)"
name: "gitcvs-migration"
section: "7"
letter: "g"
url: "/docs/linux/man/7-gitcvs-migration/"
description: "gitcvs-migration – Git for CVS users"
---

<p>gitcvs-migration – Git for CVS users</p> <h2>SYNOPSIS</h2>
<pre><code>git cvsimport *</code></pre><h2>DESCRIPTION</h2>
<p>Git differs from CVS in that every working tree contains a repository with a full copy of the project history, and no repository is inherently more important than any other. However, you can emulate the CVS model by designating a single shared repository which people can synchronize with; this document explains how to do that.</p>
<p>Some basic familiarity with Git is required. Having gone through <b><a href="/docs/linux/man/7-gittutorial/">gittutorial</a></b>(7) and <b><a href="/docs/linux/man/7-gitglossary/">gitglossary</a></b>(7) should be sufficient.</p> <h2>DEVELOPING AGAINST A SHARED REPOSITORY</h2>
<p>Suppose a shared repository is set up in /pub/repo.git on the host foo.com. Then as an individual committer you can clone the shared repository over ssh with:</p>
 <pre>$ git clone foo.com:/pub/repo.git/ my-project
$ cd my-project</pre> 
<p>and hack away. The equivalent of <i>cvs update</i> is</p>
 <pre>$ git pull origin</pre> 
<p>which merges in any work that others might have done since the clone operation. If there are uncommitted changes in your working tree, commit them first before running git pull.</p>

<p><br/>
<b>Note</b></p><p>The <i>pull</i> command knows where to get updates from because of certain configuration variables that were set by the first <i>git clone</i> command; see the subcommand <b>list</b> in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) for details.</p>
 <p>You can update the shared repository with your changes by first committing your changes, and then using the <i>git push</i> command:</p>
 <pre>$ git push origin master</pre> 
<p>to &quot;push&quot; those commits to the shared repository. If someone else has updated the repository more recently, <i>git push</i>, like <i>cvs commit</i>, will complain, in which case you must pull any changes before attempting the push again.</p>
<p>In the <i>git push</i> command above we specify the name of the remote branch to update (<b>master</b>). If we leave that out, <i>git push</i> tries to update any branches in the remote repository that have the same name as a branch in the local repository. So the last <i>push</i> can be done with either of:</p>
 <pre>$ git push origin
$ git push foo.com:/pub/project.git/</pre> 
<p>as long as the shared repository does not have any branches other than <b>master</b>.</p> <h2>SETTING UP A SHARED REPOSITORY</h2>
<p>We assume you have already created a Git repository for your project, possibly created from scratch or from a tarball (see <b><a href="/docs/linux/man/7-gittutorial/">gittutorial</a></b>(7)), or imported from an already existing CVS repository (see the next section).</p>
<p>Assume your existing repo is at /home/alice/myproject. Create a new &quot;bare&quot; repository (a repository without a working tree) and fetch your project into it:</p>
 <pre>$ mkdir /pub/my-repo.git
$ cd /pub/my-repo.git
$ git --bare init --shared
$ git --bare fetch /home/alice/myproject master:master</pre> 
<p>Next, give every team member read/write access to this repository. One easy way to do this is to give all the team members ssh access to the machine where the repository is hosted. If you don’t want to give them a full shell on the machine, there is a restricted shell which only allows users to do Git pushes and pulls; see <b><a href="/docs/linux/man/1-git-shell/">git-shell</a></b>(1).</p>
<p>Put all the committers in the same group, and make the repository writable by that group:</p>
 <pre>$ chgrp -R $group /pub/my-repo.git</pre> 
<p>Make sure committers have a umask of at most 027, so that the directories they create are writable and searchable by other group members.</p> <h2>IMPORTING A CVS ARCHIVE</h2>
<p><br/>
<b>Note</b></p><p>These instructions use the <b>git-cvsimport</b> script which ships with git, but other importers may provide better results. See the note in <b><a href="/docs/linux/man/1-git-cvsimport/">git-cvsimport</a></b>(1) for other options.</p>
 <p>First, install version 2.1 or higher of cvsps from <b>https://github.com/andreyvit/cvsps</b> and make sure it is in your path. Then cd to a checked out CVS working directory of the project you are interested in and run <b><a href="/docs/linux/man/1-git-cvsimport/">git-cvsimport</a></b>(1):</p>
 <pre>$ git cvsimport -C &lt;destination&gt; &lt;module&gt;</pre> 
<p>This puts a Git archive of the named CVS module in the directory &lt;destination&gt;, which will be created if necessary.</p>
<p>The import checks out from CVS every revision of every file. Reportedly cvsimport can average some twenty revisions per second, so for a medium-sized project this should not take more than a couple of minutes. Larger projects or remote repositories may take longer.</p>
<p>The main trunk is stored in the Git branch named <b>origin</b>, and additional CVS branches are stored in Git branches with the same names. The most recent version of the main trunk is also left checked out on the <b>master</b> branch, so you can start adding your own changes right away.</p>
<p>The import is incremental, so if you call it again next month it will fetch any CVS updates that have been made in the meantime. For this to work, you must not modify the imported branches; instead, create new branches for your own changes, and merge in the imported branches as necessary.</p>
<p>If you want a shared repository, you will need to make a bare clone of the imported directory, as described above. Then treat the imported directory as another development clone for purposes of merging incremental imports.</p> <h2>ADVANCED SHARED REPOSITORY MANAGEMENT</h2>
<p>Git allows you to specify scripts called &quot;hooks&quot; to be run at certain points. You can use these, for example, to send all commits to the shared repository to a mailing list. See <b><a href="/docs/linux/man/5-githooks/">githooks</a></b>(5).</p>
<p>You can enforce finer grained permissions using update hooks. See <b>Controlling access to branches using update hooks</b>[1].</p> <h2>PROVIDING CVS ACCESS TO A GIT REPOSITORY</h2>
<p>It is also possible to provide true CVS access to a Git repository, so that developers can still use CVS; see <b><a href="/docs/linux/man/1-git-cvsserver/">git-cvsserver</a></b>(1) for details.</p> <h2>ALTERNATIVE DEVELOPMENT MODELS</h2>
<p>CVS users are accustomed to giving a group of developers commit access to a common repository. As we’ve seen, this is also possible with Git. However, the distributed nature of Git allows other development models, and you may want to first consider whether one of them might be a better fit for your project.</p>
<p>For example, you can choose a single person to maintain the project’s primary public repository. Other developers then clone this repository and each work in their own clone. When they have a series of changes that they’re happy with, they ask the maintainer to pull from the branch containing the changes. The maintainer reviews their changes and pulls them into the primary repository, which other developers pull from as necessary to stay coordinated. The Linux kernel and other projects use variants of this model.</p>
<p>With a small group, developers may just pull changes from each other’s repositories without the need for a central maintainer.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-gittutorial/">gittutorial</a></b>(7), <b><a href="/docs/linux/man/7-gittutorial-2/">gittutorial-2</a></b>(7), <b><a href="/docs/linux/man/7-gitcore-tutorial/">gitcore-tutorial</a></b>(7), <b><a href="/docs/linux/man/7-gitglossary/">gitglossary</a></b>(7), <b><a href="/docs/linux/man/7-giteveryday/">giteveryday</a></b>(7), <b>The Git User’s Manual</b>[2]</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Controlling access to branches using update hooks</dd>
</dl>
<p>file:///usr/share/doc/git/html/howto/update-hook-example.html</p>
<dl> 
<dt> 2.</dt> 
<dd>The Git User’s Manual</dd>
</dl>
<p>file:///usr/share/doc/git/html/user-manual.html</p>

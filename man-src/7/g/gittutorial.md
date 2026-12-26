---
title: "gittutorial(7)"
name: "gittutorial"
section: "7"
letter: "g"
url: "/docs/linux/man/7-gittutorial/"
description: "gittutorial – A tutorial introduction to Git"
---

<p>gittutorial – A tutorial introduction to Git</p> <h2>SYNOPSIS</h2>
<pre><code>git *</code></pre><h2>DESCRIPTION</h2>
<p>This tutorial explains how to import a new project into Git, make changes to it, and share changes with other developers.</p>
<p>If you are instead primarily interested in using Git to fetch a project, for example, to test the latest version, you may prefer to start with the first two chapters of <b>The Git User’s Manual</b>[1].</p>
<p>First, note that you can get documentation for a command such as <b>git</b> <b>log</b> <b>--graph</b> with:</p>
 <pre>$ man git-log</pre> 
<p>or:</p>
 <pre>$ git help log</pre> 
<p>With the latter, you can use the manual viewer of your choice; see <b><a href="/docs/linux/man/1-git-help/">git-help</a></b>(1) for more information.</p>
<p>It is a good idea to introduce yourself to Git with your name and public email address before doing any operation. The easiest way to do so is:</p>
 <pre>$ git config --global user.name &quot;Your Name Comes Here&quot;
$ git config --global user.email you@yourdomain.example.com</pre>  <h2>IMPORTING A NEW PROJECT</h2>
<p>Assume you have a tarball <b>project.tar.gz</b> with your initial work. You can place it under Git revision control as follows.</p>
 <pre>$ tar xzf project.tar.gz
$ cd project
$ git init</pre> 
<p>Git will reply</p>
 <pre>Initialized empty Git repository in .git/</pre> 
<p>You’ve now initialized the working directory—you may notice a new directory created, named <b>.git</b>.</p>
<p>Next, tell Git to take a snapshot of the contents of all files under the current directory (note the .), with <b>git</b> <b>add</b>:</p>
 <pre>$ git add .</pre> 
<p>This snapshot is now stored in a temporary staging area which Git calls the &quot;index&quot;. You can permanently store the contents of the index in the repository with <b>git</b> <b>commit</b>:</p>
 <pre>$ git commit</pre> 
<p>This will prompt you for a commit message. You’ve now stored the first version of your project in Git.</p> <h2>MAKING CHANGES</h2>
<p>Modify some files, then add their updated contents to the index:</p>
 <pre>$ git add file1 file2 file3</pre> 
<p>You are now ready to commit. You can see what is about to be committed using <b>git</b> <b>diff</b> with the <b>--cached</b> option:</p>
 <pre>$ git diff --cached</pre> 
<p>(Without <b>--cached</b>, <b>git</b> <b>diff</b> will show you any changes that you’ve made but not yet added to the index.) You can also get a brief summary of the situation with <b>git</b> <b>status</b>:</p>
 <pre>$ git status
On branch master
Changes to be committed:
  (use &quot;git restore --staged &lt;file&gt;...&quot; to unstage)
        modified:   file1
        modified:   file2
        modified:   file3</pre> 
<p>If you need to make any further adjustments, do so now, and then add any newly modified content to the index. Finally, commit your changes with:</p>
 <pre>$ git commit</pre> 
<p>This will again prompt you for a message describing the change, and then record a new version of the project.</p>
<p>Alternatively, instead of running <b>git</b> <b>add</b> beforehand, you can use</p>
 <pre>$ git commit -a</pre> 
<p>which will automatically notice any modified (but not new) files, add them to the index, and commit, all in one step.</p>
<p>A note on commit messages: Though not required, it’s a good idea to begin the commit message with a single short (no more than 50 characters) line summarizing the change, followed by a blank line and then a more thorough description. The text up to the first blank line in a commit message is treated as the commit title, and that title is used throughout Git. For example, <b><a href="/docs/linux/man/1-git-format-patch/">git-format-patch</a></b>(1) turns a commit into email, and it uses the title on the Subject line and the rest of the commit in the body.</p> <h2>GIT TRACKS CONTENT NOT FILES</h2>
<p>Many revision control systems provide an <b>add</b> command that tells the system to start tracking changes to a new file. Git’s <b>add</b> command does something simpler and more powerful: <b>git</b> <b>add</b> is used both for new and newly modified files, and in both cases it takes a snapshot of the given files and stages that content in the index, ready for inclusion in the next commit.</p> <h2>VIEWING PROJECT HISTORY</h2>
<p>At any point you can view the history of your changes using</p>
 <pre>$ git log</pre> 
<p>If you also want to see complete diffs at each step, use</p>
 <pre>$ git log -p</pre> 
<p>Often the overview of the change is useful to get a feel of each step</p>
 <pre>$ git log --stat --summary</pre>  <h2>MANAGING BRANCHES</h2>
<p>A single Git repository can maintain multiple branches of development. To create a new branch named <b>experimental</b>, use</p>
 <pre>$ git branch experimental</pre> 
<p>If you now run</p>
 <pre>$ git branch</pre> 
<p>you’ll get a list of all existing branches:</p>
 <pre>  experimental
* master</pre> 
<p>The <b>experimental</b> branch is the one you just created, and the <b>master</b> branch is a default branch that was created for you automatically. The asterisk marks the branch you are currently on; type</p>
 <pre>$ git switch experimental</pre> 
<p>to switch to the <b>experimental</b> branch. Now edit a file, commit the change, and switch back to the <b>master</b> branch:</p>
 <pre>(edit file)
$ git commit -a
$ git switch master</pre> 
<p>Check that the change you made is no longer visible, since it was made on the <b>experimental</b> branch and you’re back on the <b>master</b> branch.</p>
<p>You can make a different change on the <b>master</b> branch:</p>
 <pre>(edit file)
$ git commit -a</pre> 
<p>at this point the two branches have diverged, with different changes made in each. To merge the changes made in <b>experimental</b> into <b>master</b>, run</p>
 <pre>$ git merge experimental</pre> 
<p>If the changes don’t conflict, you’re done. If there are conflicts, markers will be left in the problematic files showing the conflict;</p>
 <pre>$ git diff</pre> 
<p>will show this. Once you’ve edited the files to resolve the conflicts,</p>
 <pre>$ git commit -a</pre> 
<p>will commit the result of the merge. Finally,</p>
 <pre>$ gitk</pre> 
<p>will show a nice graphical representation of the resulting history.</p>
<p>At this point you could delete the <b>experimental</b> branch with</p>
 <pre>$ git branch -d experimental</pre> 
<p>This command ensures that the changes in the <b>experimental</b> branch are already in the current branch.</p>
<p>If you develop on a branch <b>crazy-idea</b>, then regret it, you can always delete the branch with</p>
 <pre>$ git branch -D crazy-idea</pre> 
<p>Branches are cheap and easy, so this is a good way to try something out.</p> <h2>USING GIT FOR COLLABORATION</h2>
<p>Suppose that Alice has started a new project with a Git repository in <b>/home/alice/project</b>, and that Bob, who has a home directory on the same machine, wants to contribute.</p>
<p>Bob begins with:</p>
 <pre>bob$ git clone /home/alice/project myrepo</pre> 
<p>This creates a new directory <b>myrepo</b> containing a clone of Alice’s repository. The clone is on an equal footing with the original project, possessing its own copy of the original project’s history.</p>
<p>Bob then makes some changes and commits them:</p>
 <pre>(edit files)
bob$ git commit -a
(repeat as necessary)</pre> 
<p>When he’s ready, he tells Alice to pull changes from the repository at <b>/home/bob/myrepo</b>. She does this with:</p>
 <pre>alice$ cd /home/alice/project
alice$ git pull /home/bob/myrepo master</pre> 
<p>This merges the changes from Bob’s <b>master</b> branch into Alice’s current branch. If Alice has made her own changes in the meantime, then she may need to manually fix any conflicts.</p>
<p>The <b>pull</b> command thus performs two operations: it fetches changes from a remote branch, then merges them into the current branch.</p>
<p>Note that in general, Alice would want her local changes committed before initiating this <b>pull</b>. If Bob’s work conflicts with what Alice did since their histories forked, Alice will use her working tree and the index to resolve conflicts, and existing local changes will interfere with the conflict resolution process (Git will still perform the fetch but will refuse to merge — Alice will have to get rid of her local changes in some way and pull again when this happens).</p>
<p>Alice can peek at what Bob did without merging first, using the <b>fetch</b> command; this allows Alice to inspect what Bob did, using a special symbol <b>FETCH_HEAD</b>, in order to determine if he has anything worth pulling, like this:</p>
 <pre>alice$ git fetch /home/bob/myrepo master
alice$ git log -p HEAD..FETCH_HEAD</pre> 
<p>This operation is safe even if Alice has uncommitted local changes. The range notation <b>HEAD</b><b>..</b><b>FETCH_HEAD</b> means &quot;show everything that is reachable from the <b>FETCH_HEAD</b> but exclude anything that is reachable from <b>HEAD</b>&quot;. Alice already knows everything that leads to her current state (<b>HEAD</b>), and reviews what Bob has in his state (<b>FETCH_HEAD</b>) that she has not seen with this command.</p>
<p>If Alice wants to visualize what Bob did since their histories forked she can issue the following command:</p>
 <pre>$ gitk HEAD..FETCH_HEAD</pre> 
<p>This uses the same two-dot range notation we saw earlier with <b>git</b> <b>log</b>.</p>
<p>Alice may want to view what both of them did since they forked. She can use three-dot form instead of the two-dot form:</p>
 <pre>$ gitk HEAD...FETCH_HEAD</pre> 
<p>This means &quot;show everything that is reachable from either one, but exclude anything that is reachable from both of them&quot;.</p>
<p>Please note that these range notations can be used with both <b>gitk</b> and <b>git</b> <b>log</b>.</p>
<p>After inspecting what Bob did, if there is nothing urgent, Alice may decide to continue working without pulling from Bob. If Bob’s history does have something Alice would immediately need, Alice may choose to stash her work-in-progress first, do a <b>pull</b>, and then finally unstash her work-in-progress on top of the resulting history.</p>
<p>When you are working in a small closely knit group, it is not unusual to interact with the same repository over and over again. By defining <i>remote</i> repository shorthand, you can make it easier:</p>
 <pre>alice$ git remote add bob /home/bob/myrepo</pre> 
<p>With this, Alice can perform the first part of the <b>pull</b> operation alone using the <b>git</b> <b>fetch</b> command without merging them with her own branch, using:</p>
 <pre>alice$ git fetch bob</pre> 
<p>Unlike the longhand form, when Alice fetches from Bob using a remote repository shorthand set up with <b>git</b> <b>remote</b>, what was fetched is stored in a remote-tracking branch, in this case <b>bob/master</b>. So after this:</p>
 <pre>alice$ git log -p master..bob/master</pre> 
<p>shows a list of all the changes that Bob made since he branched from Alice’s <b>master</b> branch.</p>
<p>After examining those changes, Alice could merge the changes into her <b>master</b> branch:</p>
 <pre>alice$ git merge bob/master</pre> 
<p>This <b>merge</b> can also be done by <i>pulling from her own remote-tracking branch</i>, like this:</p>
 <pre>alice$ git pull . remotes/bob/master</pre> 
<p>Note that git pull always merges into the current branch, regardless of what else is given on the command line.</p>
<p>Later, Bob can update his repo with Alice’s latest changes using</p>
 <pre>bob$ git pull</pre> 
<p>Note that he doesn’t need to give the path to Alice’s repository; when Bob cloned Alice’s repository, Git stored the location of her repository in the repository configuration, and that location is used for pulls:</p>
 <pre>bob$ git config --get remote.origin.url
/home/alice/project</pre> 
<p>(The complete configuration created by <b>git</b> <b>clone</b> is visible using <b>git</b> <b>config</b> <b>list</b>, and the <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) man page explains the meaning of each option.)</p>
<p>Git also keeps a pristine copy of Alice’s <b>master</b> branch under the name <b>origin/master</b>:</p>
 <pre>bob$ git branch -r
  origin/master</pre> 
<p>If Bob later decides to work from a different host, he can still perform clones and pulls using the ssh protocol:</p>
 <pre>bob$ git clone alice.org:/home/alice/project myrepo</pre> 
<p>Alternatively, Git has a native protocol, or can use http; see <b><a href="/docs/linux/man/1-git-pull/">git-pull</a></b>(1) for details.</p>
<p>Git can also be used in a CVS-like mode, with a central repository that various users push changes to; see <b><a href="/docs/linux/man/1-git-push/">git-push</a></b>(1) and <b><a href="/docs/linux/man/7-gitcvs-migration/">gitcvs-migration</a></b>(7).</p> <h2>EXPLORING HISTORY</h2>
<p>Git history is represented as a series of interrelated commits. We have already seen that the <b>git</b> <b>log</b> command can list those commits. Note that first line of each <b>git</b> <b>log</b> entry also gives a name for the commit:</p>
 <pre>$ git log
commit c82a22c39cbc32576f64f5c6b3f24b99ea8149c7
Author: Junio C Hamano &lt;junkio@cox.net&gt;
Date:   Tue May 16 17:18:22 2006 -0700
    merge-base: Clarify the comments on post processing.</pre> 
<p>We can give this name to <b>git</b> <b>show</b> to see the details about this commit.</p>
 <pre>$ git show c82a22c39cbc32576f64f5c6b3f24b99ea8149c7</pre> 
<p>But there are other ways to refer to commits. You can use any initial part of the name that is long enough to uniquely identify the commit:</p>
 <pre>$ git show c82a22c39c   # the first few characters of the name are
                        # usually enough
$ git show HEAD         # the tip of the current branch
$ git show experimental # the tip of the &quot;experimental&quot; branch</pre> 
<p>Every commit usually has one &quot;parent&quot; commit which points to the previous state of the project:</p>
 <pre>$ git show HEAD^  # to see the parent of HEAD
$ git show HEAD^^ # to see the grandparent of HEAD
$ git show HEAD~4 # to see the great-great grandparent of HEAD</pre> 
<p>Note that merge commits may have more than one parent:</p>
 <pre>$ git show HEAD^1 # show the first parent of HEAD (same as HEAD^)
$ git show HEAD^2 # show the second parent of HEAD</pre> 
<p>You can also give commits names of your own; after running</p>
 <pre>$ git tag v2.5 1b2e1d63ff</pre> 
<p>you can refer to <b>1b2e1d63ff</b> by the name <b>v2.5</b>. If you intend to share this name with other people (for example, to identify a release version), you should create a &quot;tag&quot; object, and perhaps sign it; see <b><a href="/docs/linux/man/1-git-tag/">git-tag</a></b>(1) for details.</p>
<p>Any Git command that needs to know a commit can take any of these names. For example:</p>
 <pre>$ git diff v2.5 HEAD     # compare the current HEAD to v2.5
$ git branch stable v2.5 # start a new branch named &quot;stable&quot; based
                         # at v2.5
$ git reset --hard HEAD^ # reset your current branch and working
                         # directory to its state at HEAD^</pre> 
<p>Be careful with that last command: in addition to losing any changes in the working directory, it will also remove all later commits from this branch. If this branch is the only branch containing those commits, they will be lost. Also, don’t use <b>git</b> <b>reset</b> on a publicly-visible branch that other developers pull from, as it will force needless merges on other developers to clean up the history. If you need to undo changes that you have pushed, use <b>git</b> <b>revert</b> instead.</p>
<p>The <b>git</b> <b>grep</b> command can search for strings in any version of your project, so</p>
 <pre>$ git grep &quot;hello&quot; v2.5</pre> 
<p>searches for all occurrences of &quot;hello&quot; in <b>v2.5</b>.</p>
<p>If you leave out the commit name, <b>git</b> <b>grep</b> will search any of the files it manages in your current directory. So</p>
 <pre>$ git grep &quot;hello&quot;</pre> 
<p>is a quick way to search just the files that are tracked by Git.</p>
<p>Many Git commands also take sets of commits, which can be specified in a number of ways. Here are some examples with <b>git</b> <b>log</b>:</p>
 <pre>$ git log v2.5..v2.6            # commits between v2.5 and v2.6
$ git log v2.5..                # commits since v2.5
$ git log --since=&quot;2 weeks ago&quot; # commits from the last 2 weeks
$ git log v2.5.. Makefile       # commits since v2.5 which modify
                                # Makefile</pre> 
<p>You can also give <b>git</b> <b>log</b> a &quot;range&quot; of commits where the first is not necessarily an ancestor of the second; for example, if the tips of the branches <b>stable</b> and <b>master</b> diverged from a common commit some time ago, then</p>
 <pre>$ git log stable..master</pre> 
<p>will list commits made in the <b>master</b> branch but not in the stable branch, while</p>
 <pre>$ git log master..stable</pre> 
<p>will show the list of commits made on the stable branch but not the <b>master</b> branch.</p>
<p>The <b>git</b> <b>log</b> command has a weakness: it must present commits in a list. When the history has lines of development that diverged and then merged back together, the order in which <b>git</b> <b>log</b> presents those commits is meaningless.</p>
<p>Most projects with multiple contributors (such as the Linux kernel, or Git itself) have frequent merges, and <b>gitk</b> does a better job of visualizing their history. For example,</p>
 <pre>$ gitk --since=&quot;2 weeks ago&quot; drivers/</pre> 
<p>allows you to browse any commits from the last 2 weeks of commits that modified files under the <b>drivers</b> directory. (Note: you can adjust gitk’s fonts by holding down the control key while pressing &quot;-&quot; or &quot;+&quot;.)</p>
<p>Finally, most commands that take filenames will optionally allow you to precede any filename by a commit, to specify a particular version of the file:</p>
 <pre>$ git diff v2.5:Makefile HEAD:Makefile.in</pre> 
<p>You can also use <b>git</b> <b>show</b> to see any such file:</p>
 <pre>$ git show v2.5:Makefile</pre>  <h2>NEXT STEPS</h2>
<p>This tutorial should be enough to perform basic distributed revision control for your projects. However, to fully understand the depth and power of Git you need to understand two simple ideas on which it is based:</p>

<p>•The object database is the rather elegant system used to store the history of your project—files, directories, and commits.</p>

<p>•The index file is a cache of the state of a directory tree, used to create commits, check out working directories, and hold the various trees involved in a merge.</p>
<p>Part two of this tutorial explains the object database, the index file, and a few other odds and ends that you’ll need to make the most of Git. You can find it at <b><a href="/docs/linux/man/7-gittutorial-2/">gittutorial-2</a></b>(7).</p>
<p>If you don’t want to continue with that right away, a few other digressions that may be interesting at this point are:</p>

<p>•<b><a href="/docs/linux/man/1-git-format-patch/">git-format-patch</a></b>(1), <b><a href="/docs/linux/man/1-git-am/">git-am</a></b>(1): These convert series of git commits into emailed patches, and vice versa, useful for projects such as the Linux kernel which rely heavily on emailed patches.</p>

<p>•<b><a href="/docs/linux/man/1-git-bisect/">git-bisect</a></b>(1): When there is a regression in your project, one way to track down the bug is by searching through the history to find the exact commit that’s to blame. <b>git</b> <b>bisect</b> can help you perform a binary search for that commit. It is smart enough to perform a close-to-optimal search even in the case of complex non-linear history with lots of merged branches.</p>

<p>•<b><a href="/docs/linux/man/7-gitworkflows/">gitworkflows</a></b>(7): Gives an overview of recommended workflows.</p>

<p>•<b><a href="/docs/linux/man/7-giteveryday/">giteveryday</a></b>(7): Everyday Git with 20 Commands Or So.</p>

<p>•<b><a href="/docs/linux/man/7-gitcvs-migration/">gitcvs-migration</a></b>(7): Git for CVS users.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-gittutorial-2/">gittutorial-2</a></b>(7), <b><a href="/docs/linux/man/7-gitcvs-migration/">gitcvs-migration</a></b>(7), <b><a href="/docs/linux/man/7-gitcore-tutorial/">gitcore-tutorial</a></b>(7), <b><a href="/docs/linux/man/7-gitglossary/">gitglossary</a></b>(7), <b><a href="/docs/linux/man/1-git-help/">git-help</a></b>(1), <b><a href="/docs/linux/man/7-gitworkflows/">gitworkflows</a></b>(7), <b><a href="/docs/linux/man/7-giteveryday/">giteveryday</a></b>(7), <b>The Git User’s Manual</b>[1]</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>The Git User’s Manual</dd>
</dl>
<p>file:///usr/share/doc/git/html/user-manual.html</p>

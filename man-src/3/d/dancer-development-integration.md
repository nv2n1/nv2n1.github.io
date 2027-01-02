---
title: "Dancer::Development::Integration(3)"
name: "dancer-development-integration"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-development-integration/"
description: "Dancer::Development::Integration – guide for Dancer's core-team members"
---

<p>Dancer::Development::Integration – guide for Dancer's core-team members</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>DESCRIPTION</h2>
<p>This documentation describes the procedure used for integrators to review and merge contributions sent via pull-requests.</p>
<p>Every core-team member should read and apply the procedures described here. This will allow for a better history and more consistency in our ways of handling the (increasing number!) of pull requests.</p> <h2>TERMS</h2>
<p>We will first define the most important terms used in this documentation:</p>
<ul> <li><b>PR</b> <p>Acronym for <b>P</b>ull <b>R</b>equest</p> </li> <li>Contributor <p>A GitHub user who had forked and cloned the official Dancer's repo, and who has sent a PR.</p> </li> <li>Integration branch <p>This branch is the branch used to merge all contributions. This is a git-flow convention. In Dancer, our integration branch is &quot;devel&quot;.</p> <p>As explained in Dancer::Development, every PR should be based on the integration branch. If not, this is enough to refuse the PR (it makes the life of the integrator much harder if this is not the case).</p> </li> <li>Integrator <p>A member of Dancer's core-team who is responsible for reviewing and either rejecting the PR, or merging it into the integration branch.</p> </li>
</ul> <h2>PROCEDURES</h2> <h3>Processing a Pull Request</h3>
<p>This procedure describes how an integrator should process a PR.</p>
<p>Let's say the user <i>$user</i><i></i> has sent a PR, he has followed the instructions described in Dancer::Development so his work is based on the integration branch (&quot;devel&quot;).</p>
<p>All the procedure described here is designed to avoid unnecessary recursive-merge, in order to keep a clean and flat history in the integration branch.</p>
<p>Of course, we could just pull from <i>$user</i><i></i> into our &quot;devel&quot; branch, but this would shift the history because of recursive merge, most of the time.</p>
<p>To avoid that, we're going to pull the commits of <i>$user</i><i></i> into a temporary branch, and then cherry-pick the commits we want.</p>
<p>In order to have a clean history, like the one we got with git-flow when working on a feature, we're going to do that in a topic branch, named &quot;review/$user&quot;. Then, this branch will be merged into &quot;devel&quot; and we will just have to drop it.</p>
<p>First, we make sure we are in sync with &quot;origin/devel&quot;</p>

<pre>    git checkout devel
    git pull origin devel
</pre>
<p>Then, from that branch we create a <i>temp</i> sandbox</p>

<pre>    git checkout -b temp
</pre>
<p>We pull here from <i>$user</i><i></i></p>

<pre>    git pull &lt;user repo&gt; &lt;pr/branch&gt;
</pre>
<p>Here, either the pull was run as a fast-forward or as a recursive merge. If we have a FF, we can forget about the <i>temp</i> branch and do the pull directly in &quot;devel&quot;. If not, we'll have to cherry-pick the commits by hand.</p>
<p>From devel, we first create the final &quot;review&quot; branch:</p>

<pre>    git checkout devel
    git checkout -b review/$user
</pre>
<p>Then we cherry-pick all the commits we want. To know them, we just have to go into <i>temp</i> and inspect the history (with &quot;git log&quot;).</p>
<p>When we have the list of commits we want:</p>

<pre>    for commit in C1 C2 C3 ... CN
    do
        git cherry-pick $commit
    done
</pre>
<p>(Another option is to use &quot;git rebase -i&quot; to manually select the list of commits to cherry-pick/rebase.)</p>
<p>Then we can review the code, do whatever we want, maybe add some commits to change something.</p>
<p>When we're happy with the change set, we can merge into devel:</p>

<pre>    git checkout devel
    git merge --no-ff review/$user
</pre>
<p>Note the &quot;--no-ff&quot; switch is used to make sure we'll see a nice commit named &quot;Merge branch 'review/$user' into devel&quot;. This is on purpose and mimic the behaviour of git-flow.</p>
<p>Your local &quot;devel&quot; branch is now merged, and can be pushed to the remote.</p>

<pre>    $ git push origin devel
</pre> <h2>RELEASE CYCLES</h2>
<p>We have one main release cycle. This is the release cycle based on the <i>devel</i> branch. We use this branch to build new releases, with new stuff all the new shiny commits we want.</p>
<p>Those release are built with git-flow (with &quot;git-flow release&quot;) and are then uploaded to CPAN.</p>
<p>Since Dancer 1.2, we also have another parallel release cycle which is what we call the <i>frozen</i> branch. It's a maintenance-only release cycle. That branch is created from the tag of the first release of a <i>stable</i> version (namely a release series with an even minor number).</p>
<p>This branch must be used only for bug-fixing the stable releases. Nothing new should occur in that branch.</p>
<p>Let's take an example with Dancer 1.2003 and Dancer 1.3002.</p>
<ul> <li>Dancer 1.2003 is the last stable release of Dancer. Its codebase is handled in the <i>frozen</i> branch, that has been created from the tag 1.2000.</li> <li>Dancer 1.3002 is the last release of Dancer. As it belongs to a development series, it can provide new features, code refactoring and deprecations. Its codebase is handled by the integration branch, &quot;devel&quot;.</li> <li>When a bug is found in 1.2xxx, it's fixed in the &quot;frozen&quot; branch, and a new release is built from here and then uploaded to CPAN.</li> <li>Whenever the team wants to, they can release new versions of 1.3xxx from the devel branch, using &quot;git-flow release start&quot;.</li> <li>When the team finds that the current state of devel (namely, the last version of 1.3xxx) is stable and mature enough. They can decide it will be the new stable version. <p>Then, a release 1.4000_01 is built from devel, an upload is done to CPAN, and when ready, the 1.40001 can be uploaded the same way.</p> <p>From that moment, the master branch is merged into frozen in order to be able to hotfix the frozen branch in the future.</p> <p>It's now possible for the team to continue working on new stuff in devel, bumping the version number to 1.5000_01</p> </li>
</ul> <h2>AUTHOR</h2>
<p>This documentation has been written by Alexis Sukrieh &quot;&lt;sukria@sukria.net&gt;&quot;.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

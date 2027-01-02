---
title: "dgit-user(7)"
name: "dgit-user"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dgit-user/"
description: "dgit-user – making and sharing changes to Debian packages, with git"
---

<p>dgit-user – making and sharing changes to Debian packages, with git</p> <h2>INTRODUCTION</h2>
<p>dgit lets you fetch the source code to every package on your system as if your distro used git to maintain all of it.</p>
<p>You can then edit it, build updated binary packages (.debs) and install and run them. You can also share your work with others.</p>
<p>This tutorial gives some recipes and hints for this. It assumes you have basic familiarity with git. It does not assume any initial familiarity with Debian's packaging processes.</p>
<p>If you are a package maintainer within Debian; a DM or DD; and/or a sponsee: this tutorial is not for you. Try <b>dgit-nmu-simple</b>(7), <b>dgit-maint-*</b>(7), or <b>dgit</b>(1) and <b>dgit</b>(7).</p> <h2>SUMMARY</h2>
<p>(These runes will be discussed later.)</p>

<pre>    % dgit clone glibc bookworm,-security
    % cd glibc
    % curl 'https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=28250;mbox=yes;msg=89' | patch -p1 -u
    % git commit -a -m 'Fix libc lost output bug'
    % gbp dch -S --since=dgit/dgit/sid --ignore-branch --commit
    % sudo apt-get build-dep .
    % dpkg-buildpackage -uc -b
    % sudo dpkg -i ../libc6_*.deb
</pre>
<p>Occasionally:</p>

<pre>    % git clean -xdf
    % git reset --hard
</pre>
<p>Later:</p>

<pre>    % cd glibc
    % dgit pull bookworm,-security
    % gbp dch -S --since=dgit/dgit/sid --ignore-branch --commit
    % dpkg-buildpackage -uc -b
    % sudo dpkg -i ../libc6_*.deb
</pre> <h2>FINDING THE RIGHT SOURCE CODE - DGIT CLONE</h2>
<pre>    % dgit clone glibc bookworm,-security
    % cd glibc
</pre>
<p>dgit clone needs to be told the source package name (which might be different to the binary package name, which was the name you passed to &quot;apt-get install&quot;) and the codename or alias of the Debian release (this is called the &quot;suite&quot;).</p> <h3>Finding the source package name</h3>
<p>For many packages, the source package name is obvious. Otherwise, if you know a file that's in the package, you can look it up with dpkg:</p>

<pre>    % dpkg -S /lib/i386-linux-gnu/libc.so.6 
    libc6:i386: /lib/i386-linux-gnu/libc.so.6
    % dpkg -s libc6:i386
    Package: libc6
    Status: install ok installed
    ...
    Source: glibc
</pre>
<p>(In this example, libc6 is a &quot;multi-arch: allowed&quot; package, which means that it exists in several different builds for different architectures. That's where &quot;:i386&quot; comes from.)</p> <h3>Finding the Debian release (the &quot;suite&quot;)</h3>
<p>Internally, Debian (and derived) distros normally refer to their releases by codenames. Debian also has aliases which refer to the current stable release etc. So for example, at the time of writing Debian &quot;bookworm&quot; (Debian 12) is Debian &quot;stable&quot;; and the current version of Ubuntu is &quot;plucky&quot; (Plucky Puffin, 25.04). You can specify either the codename &quot;bookworm&quot; or the alias &quot;stable&quot;. If you don't say, you get &quot;sid&quot;, which is Debian &quot;unstable&quot; - the main work-in progress branch.</p>
<p>If you don't know what you're running, please refer to your apt configuration in /etc/apt/sources* or in /etc/debian_version</p>
<p>For Debian, you should add &quot;,-security&quot; to the end of the suite name, unless you're on unstable or testing. Hence, in our example &quot;bookworm&quot; becomes &quot;bookworm,-security&quot;. (Yes, with a comma.)</p> <h2>WHAT DGIT CLONE PRODUCES</h2> <h3>What branches are there</h3>
<p>dgit clone will give you a new working tree, and arrange for you to be on a branch named like &quot;dgit/bookworm,-security&quot; (yes, with a comma in the branch name).</p>
<p>For each release (like &quot;bookworm&quot;) there is a tracking branch for the contents of the archive, called &quot;remotes/dgit/dgit/bookworm&quot; (and similarly for other suites). This can be updated with &quot;dgit fetch bookworm&quot;. This, the <i>remote suite branch</i>, is synthesized by your local copy of dgit. It is fast forwarding.</p>
<p>Debian separates out the security updates, into &quot;*-security&quot;. Telling dgit &quot;bookworm,-security&quot; means that it should include any updates available in &quot;bookworm-security&quot;. The comma notation is a request to dgit to track bookworm, or bookworm-security if there is an update for the package there.</p>
<p>(You can also dgit fetch in a tree that wasn't made by dgit clone. If there's no &quot;debian/changelog&quot; you'll have to supply a &quot;-p&quot;<i>package</i> option to dgit fetch.)</p> <h3>What kind of source tree do you get</h3>
<p>If the Debian package is based on some upstream release, the code layout should be like the upstream version. You should find &quot;git grep&quot; helpful to find where to edit.</p>
<p>The package's Debian metadata and the scripts for building binary packages are under &quot;debian/&quot;. &quot;debian/control&quot;, &quot;debian/changelog&quot; and &quot;debian/rules&quot; are the starting points. The Debian Policy Manual has most of the in-depth technical details.</p>
<p>For many Debian packages, there will also be some things in &quot;debian/patches/&quot;. It is best to ignore these. Insofar as they are relevant the changes there will have been applied to the actual files, probably by means of actual commits in the git history. The contents of debian/patches are ignored when building binaries from dgitish git branches.</p>
<p>(For Debian afficionados: the git trees that come out of dgit are &quot;patches-applied packaging branches without a .pc directory&quot;.)</p> <h3>What kind of history you get</h3>
<p>If you're lucky, the history will be a version of, or based on, the Debian maintainer's own git history, or upstream's git history.</p>
<p>But for many packages the real git history does not exist, or has not been published in a dgitish form. So you may find that the history is a rather short history invented by dgit.</p>
<p>dgit histories often contain automatically-generated commits, including commits which make no changes but just serve to make a rebasing branch fast-forward. This is particularly true of combining branches like &quot;bookworm,-security&quot;.</p>
<p>If the package maintainer is using git then after dgit clone you may find that there is a useful &quot;vcs-git&quot; remote referring to the Debian package maintainer's repository for the package. You can see what's there with &quot;git fetch vcs-git&quot;. But use what you find there with care: Debian maintainers' git repositories often have contents which are very confusing and idiosyncratic. In particular, you may need to manually apply the patches that are in debian/patches before you do anything else!</p> <h2>BUILDING</h2> <h3>Always commit before building</h3>
<pre>    % wget 'https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=28250;mbox=yes;msg=89' | patch -p1 -u
    % git commit -a -m 'Fix libc lost output bug'
</pre>
<p>Debian package builds are often quite messy: they may modify files which are also committed to git, or leave outputs and temporary files not covered by &quot;.gitignore&quot;.</p>
<p>If you always commit, you can use</p>

<pre>    % git clean -xdf
    % git reset --hard
</pre>
<p>to tidy up after a build. (If you forgot to commit, don't use those commands; instead, you may find that you can use &quot;git add -p&quot; to help commit what you actually wanted to keep.)</p>
<p>These are destructive commands which delete all new files (so you <b>must</b> remember to say &quot;git add&quot;) and throw away edits to every file (so you <b>must</b> remember to commit).</p> <h3>Update the changelog (at least once) before building</h3>
<pre>    % gbp dch -S --since=dgit/dgit/sid --ignore-branch --commit
</pre>
<p>The binaries you build will have a version number which ultimately comes from the &quot;debian/changelog&quot;. You want to be able to tell your binaries apart from your distro's.</p>
<p>So you should update &quot;debian/changelog&quot; to add a new stanza at the top, for your build.</p>
<p>This rune provides an easy way to do this. It adds a new changelog entry with an uninformative message and a plausible version number (containing a bit of your git commit id).</p>
<p>If you want to be more sophisticated, the package &quot;dpkg-dev-el&quot; has a good Emacs mode for editing changelogs. Alternatively, you could edit the changelog with another text editor, or run &quot;dch&quot; or &quot;gbp dch&quot; with different options. Choosing a good version number is slightly tricky and a complete treatment is beyond the scope of this tutorial.</p> <h3>Actually building</h3>
<pre>    % sudo apt-get build-dep .
    % dpkg-buildpackage -uc -b
</pre>
<p>dpkg-buildpackage is the primary tool for building a Debian source package. &quot;-uc&quot; means not to pgp-sign the results. &quot;-b&quot; means build all binary packages, but not to build a source package.</p> <h3>Using sbuild</h3>
<p>You can build in an schroot chroot, with sbuild, instead of in your main environment. (sbuild is used by the Debian build daemons.)</p>

<pre>    % git clean -xdf
    % sbuild -d trixie -A --no-clean-source \
             --dpkg-source-opts='-Zgzip -z1 --format=1.0 -sn'
</pre>
<p>Note that this will seem to leave a &quot;source package&quot; (.dsc and .tar.gz) in the parent directory, but that source package should not be used. It is likely to be broken. For more information see Debian bug #868527.</p> <h2>INSTALLING</h2>
<pre>    % sudo apt install ../libc6_*.deb
</pre>
<p>You can use &quot;dpkg -i&quot; to install the .debs that came out of your package.</p>
<p>If the dependencies aren't installed, you will get an error, which can usually be fixed with &quot;apt-get -f install&quot;.</p> <h2>Multiarch</h2>
<p>If you're working on a library package and your system has multiple architectures enabled, you may see something like this:</p>

<pre>    dpkg: error processing package libpcre3-dev:amd64 (--configure):
     package libpcre3-dev:amd64 2:8.39-3~3.gbp8f25f5 cannot be configured because libpcre3-dev:i386 is at a different version (2:8.39-2)
</pre>
<p>The multiarch system used by Debian requires each package which is present for multiple architectures to be exactly the same across all the architectures for which it is installed.</p>
<p>The proper solution is to build the package for all the architectures you have enabled. You'll need a chroot for each of the secondary architectures. This is somewhat tiresome, even though Debian has excellent tools for managing chroots. &quot;sbuild-debian-developer-setup&quot; from the package of the same name and &quot;sbuild-createchroot&quot; from the &quot;sbuild&quot; package are good starting points.</p>
<p>Otherwise you could deinstall the packages of interest for those other architectures with something like &quot;dpkg --remove libpcre3:i386&quot;.</p>
<p>If neither of those are an option, your desperate last resort is to try using the same version number as the official package for your own package. (The version is controlled by &quot;debian/changelog&quot; - see above.) This is not ideal because it makes it hard to tell what is installed, and because it will mislead and confuse apt.</p>
<p>With the &quot;same number&quot; approach you may still get errors like</p>

<p>trying to overwrite shared '/usr/include/pcreposix.h', which is different from other instances of package libpcre3-dev</p>
<p>but passing &quot;--force-overwrite&quot; to dpkg will help - assuming you know what you're doing.</p> <h2>SHARING YOUR WORK</h2>
<p>The &quot;dgit/bookworm,-security&quot; branch (or whatever) is a normal git branch. You can use &quot;git push&quot; to publish it on any suitable git server.</p>
<p>Anyone who gets that git branch from you will be able to build binary packages (.deb) just as you did.</p>
<p>If you want to contribute your changes back to Debian, you should probably send them as attachments to an email to the Debian Bug System &lt;https://bugs.debian.org/&gt; (either a followup to an existing bug, or a new bug). Patches in &quot;git-format-patch&quot; format are usually very welcome.</p> <h3>Source packages</h3>
<p>The git branch is not sufficient to build a source package the way Debian does. Source packages are somewhat awkward to work with. Indeed many plausible git histories or git trees cannot be converted into a suitable source package. So I recommend you share your git branch instead.</p>
<p>If a git branch is not enough, and you need to provide a source package but don't care about its format/layout (for example because some software you have consumes source packages, not git histories) you can use this recipe to generate a &quot;3.0 (native)&quot; source package, which is just a tarball with accompanying .dsc metadata file:</p>

<pre>    % echo '3.0 (native)' &gt;debian/source/format
    % git commit -m 'switch to native source format' debian/source/format
    % dgit -wgf build-source
</pre>
<p>If you need to provide a good-looking source package, be prepared for a lot more work. You will need to read much more, perhaps starting with <b>dgit-nmu-simple</b>(7), <b>dgit-sponsorship</b>(7) or <b>dgit-maint-*</b>(7)</p> <h2>INSTALLING NEWER DGIT ON OLDER DISTROS</h2>
<p>If dgit breaks with the source package you are working with, this might be due to a bug which would be fixed by upgrading.</p>
<p>You can probably directly &quot;apt install&quot; the latest version of dgit.deb from Debian stable, or Debian testing.</p>
<p>Versions of dgit from Debian 13 (trixie) onwards document their installability on old releases in the manpage. For example, for current Debian testing, see &lt;https://manpages.debian.org/testing/dgit/dgit.1.en.html&gt;, and look in the section SUPPORT ON OLD DISTRIBUTIONS.</p> <h2>SEE ALSO</h2>
<p><b>dgit</b>(1), <b>dgit</b>(7)</p>

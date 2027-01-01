---
title: "pkgkde-git(1)"
name: "pkgkde-git"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkgkde-git/"
description: "pkgkde-vcs – a helper tool for Debian pkg-kde VCS repositories."
---

<p><b>pkgkde-vcs</b> - a helper tool for Debian pkg-kde VCS repositories.</p> <h2>SYNOPSIS</h2>
<p>pkgkde-vcs [-vy] subcommand [ SUBCOMMAND OPTIONS ] [ -- EXTERNAL TOOL OPTIONS ]</p><p>pkgkde-git [-vy] subcommand [ SUBCOMMAND OPTIONS ] [ -- EXTERNAL TOOL OPTIONS ]</p><h2>DESCRIPTION</h2>
<p><b>pkgkde-vcs</b> is a helper tool which aims to simplify a couple of routine tasks associated with packaging management in version control system (VCS) repositories. <b>pkgkde-vcs</b> transparently supports VCSes used by Debian Qt/KDE maintainer groups wrapping various VCS related command sequences into a convenient CLI interface. Please note that this helper enforces the best practises and packaging conventions adopted by Debian Qt/KDE maintainer groups and therefore it should not be considered as a general purpose packaging helper.</p>
<p><b>pkgkde-vcs</b> should be run from the fully checked out packaging repository of the package it is supposed to act upon. Firstly, it attempts to detect a VCS in use for the particular packaging in the working directory. Please note, that the detection might fail if underlying VCS utilities are not installed. If you want or have to force a specific VCS type, run the command as <i>pkgkde-$vcs</i>, for example <b>pkgkde-git</b>.</p>
<p>If detection is successful, <b>pkgkde-vcs</b> will perform tasks as defined for the specified <i>subcommand</i> (e.g. tag). Different set of subcommands might be defined for each VCS and each of them might accept a different set of <i>SUBCOMMAND</i> <i>OPTIONS</i> (see below). All locally unrecognized subcommand options (or the ones specified as <i>EXTERNAL TOOL OPTIONS</i> after --) will be passed to the external VCS tool(s) which <b>pkgkde-vcs</b> executes to do the job.</p>
<p><b>pkgkde-vcs</b> accepts a couple of <i>common options</i> which apply to the helper as whole or are common for all VCSes it supports. They should be passed before <i>subcommand</i> in order to be recognized.</p>
<p>Even if <b>pkgkde-vcs</b> does extensive sanity checks before doing anything, an underlying command it executes might still fail. Then <b>pkgkde-vcs</b> will terminate immediately possibly leaving repository in an inconsistent state. It is up to a user to recover from such a failure.</p>
<p>At the moment, <b>pkgkde-vcs</b> supports only <i>Git</i> VCS.</p>
 <h2>OPTIONS</h2> <h3>Common options</h3>
<dl> 
<dt><b>-y</b></dt> 
<dd>By default, execution of the first external command that makes changes to the repository has to be explicitly confirmed by user. However, if this option is specified, the first command will be run without confirmation.</dd> 
<dt><b>-n</b></dt> 
<dd>Do not run any external commands that make changes to the repository. Useful with <b>-v</b> to see what commands with what options would be run.</dd> 
<dt><b>-v</b></dt> 
<dd>Be more verbose (e.g. show external commands as they are executed).</dd> 
<dt><b>-- </b><i><i>EXTERNAL TOOL OPTIONS</i></i></dt> 
<dd>Pass additional <i>EXTERNAL TOOL OPTIONS</i> to the external commands <b>pkgkde-vcs</b> executes to accomplish the task. See documentations of the specific <i>subcommand</i> for more details.  </dd>
</dl> <h2>SUPPORTED VERSION CONTROL SYSTEMS AND SUBCOMMANDS</h2> <h3>Git</h3>
<p>In order to use <b>pkgkde-vcs</b> with Git, <i><a href="/docs/linux/man/1-git/">git</a>(1)</i> must be available in <i>PATH</i>. Bare Git repositories are not supported and Git repository should be in the fully checked out state (except <b>clone</b>). The following subcommands for Git repositories are supported at the moment:</p>

<dl> 
<dt><b>clone</b></dt> 
<dd>Clone the specified pkg-kde git repository. This subcommand should be specified by forcing VCS to git, i.e. by running <i>pkgkde-git</i> command rather than <i>pkgkde-vcs</i>. <p>Repository should be specified relatively to the root of the official pkg-kde repository tree. Once operation is complete, the cloned repository will be put at the same relative location on the local filesystem and <b>update-config</b> (see below) will be executed on it.</p> <p>For example, in order to clone kde4libs repository from <i>kde-sc</i>, akonadi repository from <i>kde-req</i> and pkg-kde-tools repository from the root tree, execute:</p> </dd>
</dl>

<p>$ pkgkde-git clone kde-sc/kde4libs</p><p>$ pkgkde-git clone kde-req/akonadi</p>
<p>$ pkgkde-git clone pkg-kde-tools</p> 
<dl> 
<dt><b>tag</b></dt> 
<dd>Tag current packaging state (HEAD) as upload to Debian archive. Repository working tree must be clean before executing this subcommand. Current package version and target distribution are automatically determined from <i>debian/changelog</i>. Distribution must be a valid Debian suite in order to avoid tagging of unfinished (aka UNRELEASED) revisions. <p>The subcommand will create an annotated Git tag under &quot;debian/&quot; namespace. The subcommand itself does not accept any additional options. All <i>EXTERNAL TOOL</i> <i>OPTIONS</i> (if specified) and will be passed to <b>git tag</b> invocation. It is recommended to sign tags by specifying <b>-s</b> option.</p> <p>The tag created by <b>pkgkde-vcs tag</b> will meet the following requirements:</p> </dd>
</dl> <ul> <li>The tag will named as &quot;debian/&lt;version&gt;&quot; where &lt;version&gt; is a full debian package version without epoch. All occurrences of the ~ character in &lt;version&gt; will be replaced with the - character because Git does not support ~ character in tag names.</li> <li>The tag will be assigned the message with content like &lt;version&gt;/&lt;distribution&gt;&quot; where &lt;version&gt; is a full debian version of the package (without any modifications including epoch) and &lt;distribution&gt; is the distribution this package is uploaded.</li>
</ul>
<p>For example, a standard <b>pkgkde-vcs tag</b> will execute the following under the hood (assuming version is 1:2.3.4-5 and distribution is experimental):</p>

<p>$ git tag debian/2.3.4-5 -m &quot;1:2.3.4-5/experimental&quot;</p> 
<dl> 
<dt><b>update-config</b></dt> 
<dd>Do some common configuration on the checked out packaging repository. At the moment, the subcommand performs the following:</dd>
</dl> <ul> <li>Set up master branch and debian tags for pushing. <b>-f</b> option may be specified to force update of the pushing configuration even if some pushing configuration already exists.</li> <li>Set repository user name and email address to the values of the <b>DEBFULLNAME</b> and <b>DEBEMAIL</b> environment variables respectively. <b>-f</b> option may be specified to override the values even if the repository has some specified already.</li>
</ul>  <h2>LICENSE</h2>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>AUTHORS</h2>
<p>Modestas Vainius &lt;modax@debian.org&gt;</p>

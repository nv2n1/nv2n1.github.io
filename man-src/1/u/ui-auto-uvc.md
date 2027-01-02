---
title: "ui-auto-uvc(1)"
name: "ui-auto-uvc"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ui-auto-uvc/"
description: "ui-auto-uvc – a tool from the ui-auto tool box."
---

<p>ui-auto-uvc – a tool from the ui-auto tool box.</p> <h2>DESCRIPTION</h2>
<p>Documentation is fully in the usage output via &quot;ui-auto-uvc -H&quot;. This is just a copy for convenience: Unified version control tool for ui-auto tasks.</p>
<p> <br/> This tool autodetects the used versioning control system and <br/> unifies a selection of common tasks needed by ui-auto <br/> tools. This is not a full featured version control tool.</p>
<p> <br/> VC paths have the common syntax 'LOCATION/TAG' (i.e., TAG is <br/> after the last literal '/' and must not contain '/' itself). <br/> This string is interpreted differently for the different VC <br/> systems:</p>
<p> <br/> LOCAL(meta): 'LOCALPATH': Will just 'cp -a' locally. <br/> Example: '/home/user/src/myproject/'. <br/> CVS: 'CVSROOT;MODULE/TAG': TAG is an CVS tag. Empty or <br/> TAG=HEAD is the same. ';' is separator and must not be <br/> used elsewhere. <br/> Example: 'cvs.myhost.org:/my/repo/path/repo;myproject/MYPROJECT_1_2_3'. <br/> SVN: 'SVNURL/TAG': TAG just adds to the svn path (a svnpath alone is unique). <br/> Example: 'svn://svn.myhost.org/my/repo/path/tags/myproject/MYPROJECT_1_2_3' <br/> GIT: 'GITURL/TAG': TAG is a git branch. If empty, we stay on repo's default branch. <br/> Example: 'ssh://git.myhost.org/my/git/path/myprojec.git/MYPROJECT_1_2_3'</p>
<p>Usage: ui-auto-uvc [-h|-H] -s -S arg -m arg CMD OPT1 OPT2</p>
<p> <br/> -h|-H : Get usage help; short (-h) or complete (-H).</p>
<p>Options: <br/> -s : Only print the autodetected vc system id. <br/> -S arg: Set VC System id arbitrarily. Supported: cvs svn git local. ['local'] <br/> -m arg: Message for this action. ['ui-auto-uvc: No user message.'] <br/> Note that it depends on the used UVC command and the VC used how and if this is used.</p>
<p>Positionals: <br/> CMD : UVC command: check_installation path version update check_sync diff add commit tag branch changelog news checkout push_all. <br/> * check_installation : Check whether version control tools are installed. <br/> * path : Print current working directory's VC path. <br/> * version : Print a VC version string (suitable for snapshots). <br/> * update : Update working directory w/ server. <br/> * check_sync : Check that working directory has no uncommitted changes and is up-to-date w/ server (where applicable). <br/> * diff FILE : Display diff for file. <br/> * add FILES : Add files to version control. <br/> * commit FILES : Check-in FILES (-m may be used). <br/> * tag NAME [DEST] : Tag repository using NAME (use DEST for VCSes that copy for tags). <br/> * branch NAME [DEST] : Branch repository using NAME (use DEST for VCSes that copy for branches). <br/> * changelog : Generate ChangeLog from the VCSes logs. <br/> * news SINCE : Generate NEWS text (first line of VC checkins). <br/> * checkout VCPATH DIR : Checkout a from VC path to DIR (you need to explicitly set VCS via -S). <br/> See above for the syntax of VCPATH. <br/> * push_all : Try to push any local changes and tags found in any branches (noop for non git). <br/> OPT1 : Option 1 for command. <br/> OPT2 : Option 2 for command.</p> <h2>AUTHOR</h2>
<p>Produced automatically by ui-auto on Wed, 17 Sep 2025 12:11:56 +0000.</p>

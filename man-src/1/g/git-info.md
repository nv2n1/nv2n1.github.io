---

title: "git-info(1)"
name: "git-info"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-info/"
description: "git-info – Returns information on current repository"
---

<p><b>git-info</b> - Returns information on current repository</p>  <h2>DESCRIPTION</h2>
<p>Shows the following information about a repository:</p>
<dl> 
<dt>1.</dt> 
<dd>Remote Url(s)</dd> 
<dt>2.</dt> 
<dd>Remote Branches</dd> 
<dt>3.</dt> 
<dd>Local Branches</dd> 
<dt>4.</dt> 
<dd>Submodule(s) (if present)</dd> 
<dt>5.</dt> 
<dd>Most recent commit</dd> 
<dt>6.</dt> 
<dd>Configuration Info</dd> 
 

</dl> <h2>OPTIONS</h2>
<p>-c, --color</p>
<p>Use color for information titles.</p>
<p>--no-config</p>
<p>Don't show list all variables set in config file, along with their values.</p> <h2>GIT CONFIGS</h2>
<p>You could customize the Most recent commit and Configuration Info format via git config options</p>
<dl> 
 
<dd> <pre>$ git config --global --add git-extras.info.log &quot;&lt;log-command&gt;&quot;</pre> </dd> 
 

</dl>
<p>the default <i>log-command</i> is &quot;git log --max-count=1 --pretty=short&quot;</p>
<dl> 
 
<dd> <pre>$ git config --global --add git-extras.info.config-grep &quot;&lt;config-grep-command&gt;&quot;</pre> </dd> 
 

</dl>
<p>the default <i>config-grep-command</i> is &quot;git config --list&quot;</p>
<p>For example,</p>
<p>to set global configuration to show last commit subject, without sha1</p>
<dl> 
 
<dd> <pre> $ git config --global --add git-extras.info.log &quot;git log --max-count=1 --format=\&quot;Author: %an%nDate:   %ad (%ar)%n%n    %s\&quot; --date=format:\&quot;%Y-%m-%d %a %H:%M\&quot;&quot;</pre> </dd> 
 

</dl>
<p>to set global configuration to show user's name and email</p>
<dl> 
 
<dd> <pre> $ git config --global --add git-extras.info.config-grep &quot;git config --list | grep --color=never -E \&quot;^user.name|^user.email\&quot;&quot;</pre> </dd> 
 

</dl> <h2>EXAMPLES</h2>
<p>Outputs info about a repo:</p>
<dl> 
 
<dd> <pre>$ git info
## Remote URLs:
origin		git@github.com:sampleAuthor/git-extras.git (fetch)
origin		git@github.com:sampleAuthor/git-extras.git (push)
## Remote Branches:
origin/HEAD -&gt; origin/master
origin/myBranch
## Local Branches:
myBranch
* master
## Submodule(s):
  a234567 path2submodule1/submodule1 (branch/tag)
+ b234567 path2submodule2/submodule2 (branch/tag)
- c234567 path2submodule3/submodule3 (branch/tag)
  e234567 path2submodule4/submodule4 (branch/tag)
## Most Recent Commit:
commit e3952df2c172c6f3eb533d8d0b1a6c77250769a7
Author: Sample Author &lt;sampleAuthor@gmail.com&gt;
Added git-info command.
## Configuration (.git/config):
color.diff=auto
color.status=auto
color.branch=auto
user.name=Sample Author
user.email=sampleAuthor@gmail.com
core.repositoryformatversion=0
core.filemode=true
core.bare=false
core.logallrefupdates=true
core.ignorecase=true
remote.origin.fetch=+refs/heads/*:refs/remotes/origin/*
remote.origin.url=git@github.com:mub/git-extras.git
branch.master.remote=origin
branch.master.merge=refs/heads/master</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Written by Leila Muhtasib &lt;<i>muhtasib@gmail.com</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>

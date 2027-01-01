---
title: "git-annex-preferred-content(1)"
name: "git-annex-preferred-content"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-preferred-content/"
description: "git-annex-preferred-content – which files are wanted in a repository"
---

<p>git-annex-preferred-content – which files are wanted in a repository</p> <h2>DESCRIPTION</h2>
<p>Each repository has a preferred content setting, which specifies content that the repository wants to have present. These settings can be configured using <b>git annex vicfg</b> or <b>git annex wanted</b>. They are used by the <b>--auto</b> option, by <b>git annex sync --content</b>, by clusters, and by the git-annex assistant.</p>
<p>While preferred content expresses a preference, it can be overridden by simply using <b>git annex drop</b>. On the other hand, required content settings are enforced; <b>git annex drop</b> will refuse to drop a file if doing so would violate its required content settings. A repository's required content can be configured using <b>git annex vicfg</b> or <b>git annex required</b>.</p> <h2>SYNTAX</h2>
<p>Preferred content expressions use a similar syntax to the git-annex-matching-options(1), without the dashes. For example:</p>
<p> <br/> exclude=archive/* and (include=*.mp3 or smallerthan=1mb)</p>
<p>The idea is that you write an expression that files are matched against. If a file matches, the repository wants to store its content. If it doesn't, the repository wants to drop its content (if there are enough copies elsewhere to allow removing it).</p>
<p>An empty preferred content expression is treated the same as preferred content not being configured.</p> <h2>EXPRESSIONS</h2>
<dl> 
<dt><b>include=glob</b> / <b>exclude=glob</b></dt> 
 
 
<dd>Match files to include, or exclude.</dd> 
 
<dd>While the command-line options --include=glob and --exclude=glob match files relative to the current directory, preferred content expressions match files relative to the top of the git repository.</dd> 
 
<dd>A glob is something like <b>foo.*</b> or <b>b?r</b>. Globs can also contain character classes, like <b>foo[Bb]ar</b>, as well as additional POSIX character classes like <b>[[:space:]]</b>. Which is useful, since a glob in a preferred content expression cannot contain spaces. See the <b><a href="/docs/linux/man/7-glob/">glob</a>(7)</b> man page for more about globs.</dd> 
 
<dd>For example, suppose you put files into <b>archive</b> directories when you're done with them. Then you could configure your laptop to prefer to not retain those files, like this: <b>exclude=*/archive/*</b></dd> 
 
<dd>When a subdirectory is being exported or imported to a special remote (see git-annex-export(1)) and git-annex-import(1), these match relative to the top of the subdirectory.</dd> 
 
<dd>Note that, when a command is run with the <b>--all</b> option, or in a bare repository, there is no filename associated with an annexed object, and so &quot;include=&quot; and &quot;exclude=&quot; will not match.</dd> 
<dt><b>copies=number</b></dt> 
<dd>Matches only files that git-annex believes to have the specified number of copies, or more. Note that it does not check remotes to verify that the copies still exist.</dd> 
 
<dd>To decide if content should be dropped, git-annex evaluates the preferred content expression under the assumption that the content has *already* been dropped. If the content would not be wanted then, the drop can be done. So, for example, <b>copies=2</b> in a preferred content expression lets content be dropped only when there are currently 3 copies of it, including the repo it's being dropped from. This is different than running git annex drop --copies=2, which will drop files that currently have 2 copies.</dd> 
<dt><b>copies=trustlevel:number</b></dt> 
<dd>Matches only files that git-annex believes have the specified number copies, on remotes with the specified trust level. For example, <b>copies=trusted:2</b></dd> 
 
<dd>To match any trust level at or higher than a given level, use <b>trustlevel+</b>. For example, <b>copies=semitrusted+:2</b></dd> 
<dt><b>copies=groupname:number</b></dt> 
<dd>Matches only files that git-annex believes have the specified number of copies, on remotes in the specified group. For example, <b>copies=archive:2</b></dd> 
 
<dd>Preferred content expressions have no equivalent to the <b>--in</b> option, but groups can accomplish similar things. You can add repositories to groups, and match against the groups in a preferred content expression. So rather than <b>--in=usbdrive</b>, put all the USB drives into a &quot;transfer&quot; group, and use <b>copies=transfer:1</b></dd> 
<dt><b>lackingcopies=number</b></dt> 
<dd>Matches only files that git-annex believes need the specified number or more additional copies to be made in order to satisfy their numcopies settings.</dd> 
<dt><b>approxlackingcopies=number</b></dt> 
<dd>Like lackingcopies, but does not look at .gitattributes annex.numcopies settings. This makes it significantly faster.</dd> 
<dt><b>inbackend=backendname</b></dt> 
<dd>Matches only files whose content is stored using the specified key-value backend.</dd> 
 
<dd>See git-annex-backends(1) for information about available backends.</dd> 
<dt><b>securehash</b></dt> 
<dd>Matches only files whose content is hashed using a cryptographically secure function.</dd> 
<dt><b>inallgroup=groupname</b></dt> 
<dd>Matches only files that git-annex believes are present in all repositories in the specified group.</dd> 
<dt><b>onlyingroup=groupname</b></dt> 
<dd>Matches files that git-annex believes are present in at least one repository that is in the specified group, and are not present in any repositories that are not in the specified group.</dd> 
<dt><b>smallerthan=size</b> / <b>largerthan=size</b></dt> 
<dd>Matches only files whose content is smaller than, or larger than the specified size.</dd> 
 
<dd>The size can be specified with any commonly used units, for example, &quot;0.5 gb&quot; or &quot;100 KiloBytes&quot;</dd> 
<dt><b>metadata=field=glob</b></dt> 
<dd>Matches only files that have a metadata field attached with a value that matches the glob. The values of metadata fields are matched case insensitively.</dd> 
 
<dd>A glob is something like <b>foo.*</b> or <b>b?r</b>. Globs can also contain character classes, like <b>foo[Bb]ar</b>, as well as additional POSIX character classes like <b>[[:space:]]</b>. Which is useful, since a glob in a preferred content expression cannot contain spaces. See the <b><a href="/docs/linux/man/7-glob/">glob</a>(7)</b> man page for more about globs.</dd> 
 
<dd>To match a tag &quot;done&quot;, use <b>metadata=tag=done</b></dd> 
 
<dd>To match author metadata, use <b>metadata=author=*Smith</b></dd> 
<dt><b>metadata=field&lt;number</b> / <b>metadata=field&gt;number</b> </dt> 
 
<dt><b>metadata=field&lt;=number</b> / <b>metadata=field&gt;=number</b></dt> 
<dd>Matches only files that have a metadata field attached with a value that is a number and is less than or greater than the specified number.</dd> 
 
<dd>To match PDFs with between 100 and 200 pages (assuming something has set that metadata), use <b>metadata=pagecount&gt;=100 and metadata=pagecount&lt;=200</b></dd> 
<dt><b>url=glob</b></dt> 
<dd>Matches when the content is recorded as being present in an url that matches the glob.</dd> 
<dt><b>present</b></dt> 
<dd>Makes content be wanted if it's present, but not otherwise.</dd> 
 
<dd>This leaves it up to you to use git-annex manually to move content around. You can use this to avoid preferred content settings from affecting a subdirectory. For example: <b>auto/* or (include=ad-hoc/* and present)</b></dd> 
 
<dd>Note that <b>not present</b> is not a reasonable thing to put in a preferred content expression. It says to get content that's not present, but then drop it! If that somehow gets into a preferred content expression, git-annex will recognize that the preferred content expression is not stable, and make it never match.</dd> 
<dt><b>inpreferreddir</b></dt> 
<dd>Makes content be preferred if it's in a directory (located anywhere in the tree) with a particular name.</dd> 
 
<dd>The name of the directory can be configured using <b>git annex enableremote $remote preferreddir=$dirname</b></dd> 
 
<dd>(If no directory name is configured, it uses &quot;public&quot; by default.)</dd> 
 
<dd>Note that, when a command is run with the <b>--all</b> option, or in a bare repository, there is no filename associated with an annexed object, and so &quot;inpreferreddir&quot; will not match.</dd> 
<dt><b>standard</b></dt> 
<dd>git-annex comes with some built-in preferred content expressions, that can be used with repositories that are in some standard groups such as &quot;client&quot; and &quot;transfer&quot;.</dd> 
 
<dd>When a repository is in exactly one such group, you can use the &quot;standard&quot; keyword in its preferred content expression, to match whatever content the group's expression matches.</dd> 
 
<dd>Most often, the whole preferred content expression is simply &quot;standard&quot;. But, you can do more complicated things, for example: <b>standard or include=otherdir/*</b></dd> 
<dt><b>groupwanted</b></dt> 
<dd>The &quot;groupwanted&quot; keyword can be used to refer to a preferred content expression that is associated with a group, as long as there is exactly one such expression amoung the groups a repository is in. This is like the &quot;standard&quot; keyword, but you can configure the preferred content expressions using <b>git annex groupwanted</b>.</dd> 
 
<dd>When writing a groupwanted preferred content expression, you can use all the keywords documented here, including &quot;standard&quot;. (But not &quot;groupwanted&quot;.)</dd> 
 
<dd>For example, to make a variant of the standard client preferred content expression that does not want files in the &quot;out&quot; directory, you could run: <b>git annex groupwanted client &quot;standard and exclude=out/*&quot;</b></dd> 
 
<dd>Then repositories that are in the client group and have their preferred content expression set to &quot;groupwanted&quot; will use that, while other client repositories that have their preferred content expression set to &quot;standard&quot; will use the standard expression.</dd> 
 
<dd>Or, you could make a new group, with your own custom preferred content expression tuned for your needs, and every repository you put in this group and make its preferred content be &quot;groupwanted&quot; will use it.</dd> 
 
<dd>For example, the archive group only wants to archive 1 copy of each file, spread among every repository in the group. Here's how to configure a group named redundantarchive, that instead wants to contain 3 copies of each file:</dd> 
 
<dd>git annex groupwanted redundantarchive &quot;not (copies=redundantarchive:3)&quot; <br/> for repo in foo bar baz; do <br/> git annex group $repo redundantarchive <br/> git annex wanted $repo groupwanted <br/> done</dd> 
<dt><b>unused</b></dt> 
<dd>Matches only keys that <b>git annex unused</b> has determined to be unused.</dd> 
 
<dd>This is related the the --unused option. However, putting <b>unused</b> in a preferred content expression doesn't make git-annex consider those unused keys. So when git-annex is only checking preferred content expressions against files in the repository (which are obviously used), <b>unused</b> in a preferred content expression won't match anything.</dd> 
 
<dd>So when is <b>unused</b> useful in a preferred content expression?</dd> 
 
<dd>Using <b>git annex sync --content --all</b> will operate on all files, including unused ones, and take <b>unused</b> in preferred content expressions into account.</dd> 
 
<dd>The git-annex assistant periodically scans for unused files, and moves them to some repository whose preferred content expression says it wants them. (Or, if annex.expireunused is set, it may just delete them.)</dd> 
<dt><b>balanced=groupname[:number|:lackingcopies]</b></dt> 
<dd>Makes content be evenly balanced amoung repositories in the group.</dd> 
 
<dd>The number is the number of repositories in the group that will want each file. When not specified, the default is 1.</dd> 
 
<dd>For example, &quot;balanced=backup:2&quot;, when there are 3 members of the backup group, will make each backup repository want 2/3rds of the files.</dd> 
 
<dd>Using &quot;lackingcopies&quot; rather than a number makes each file be balanced amoung as many repositories in the group as are needed to satisfy its numcopies configuration. Eg, &quot;balanced=backup:lackingcopies&quot;, when numcopies is 3 and there is 1 other copy will behave the same as &quot;balanced=backup:2&quot;.</dd> 
 
<dd>For balancing to work, each repository in the group should have its preferred content set to the same expression. Using <b>groupwanted</b> is a good way to do that.</dd> 
 
<dd>The sizes of files are not taken into account, so it's possible for one repository to get larger than usual files and so fill up before the other repositories. But files are only wanted by repositories that have enough free space to hold them. So once a repository is full, the remaining repositories will have any additional files balanced amoung them. For git-annex to know when a repository is full, you must use git-annex-maxsize(1) to specify the size of each repository in the group.</dd> 
 
<dd>This usually avoids moving files between repositories, even if that means that things are not optimally balanced. Some of the ways that it can get out of balance include adding a new repository to the group, or a file getting copied into more repositories in the group than the specified number, or some of the repositories filling up.</dd> 
 
<dd>Running git-annex commands with the <b>--rebalance</b> option will make this expression instead behave like the <b>fullybalanced</b> expression, which will make repositories want to move files around as necessary in order to get fully balanced.</dd> 
 
<dd>Using this in a preferred content expression makes git-annex need to do some additional work to keep track of how full repositories are. Usually that won't affect performance much. However, the first time git-annex processes this expression in a given git repository, it will need to calculate the sizes of all repositories, which can be slow when there are a lot of files. When this causes git-annex to do a lot of work, it will display &quot;(calculating repository sizes)&quot;.</dd> 
 
<dd>Note that <b>not balanced</b> not a reasonable thing to use in a preferred content expression for the same reasons as <b>not present</b>.</dd> 
<dt><b>fullybalanced=groupname[:number|:lackingcopies]</b></dt> 
<dd>This is like <b>balanced</b>, but allows moving content between repositories in the group at any time to keep it fully balanced.</dd> 
 
<dd>Normally &quot;balanced=groupname:number&quot; is the same as &quot;(fullybalanced=groupname:number and not copies=groupname:number) or present&quot;</dd> 
 
<dd>When the <b>--rebalance</b> option is used, <b>balanced</b> is the same as <b>fullybalanced</b>.</dd> 
 
<dd>When the specified number is greater than 1, and too many repositories in the group are more than 90% full (as configured by annex.fullybalancedthreshhold), this behaves like <b>fullysizebalanced</b>.</dd> 
 
<dd>For example, <b>fullybalanced=foo:3</b>, when group foo has 5 repositories, two 50% full and three 99% full, will make some content move from the full repositories to the others. Moving content like that is expensive, but it allows new files to continue to be stored on the specified number of repositories.</dd> 
<dt><b>sizebalanced=groupname[:number|:lackingcopies]</b></dt> 
<dd>Distributes content amoung repositories in the group, keeping repositories proportionally full.</dd> 
 
<dd>The number is the number of repositories in the group that will want each file. When not specified, the default is 1.</dd> 
 
<dd>For this to work, you must use git-annex-maxsize(1) to specify the size of each repository in the group. When a repository's maxsize has not been specified, it will not want any files.</dd> 
 
<dd>For example, if one repository in the group has a maximum size of 100 gb with 60 gb used, and another has a maximum size of 50 gb with 25 gb used, the smaller one will want files (that fit in it), and the larger one won't want any files (that would fit in the smaller one) until the smaller one gets equally full.</dd> 
 
<dd>Note that, once a repository contains a file, it will continue to want it, even if it's more full than other repositories. This is to avoid churn in moving files around.</dd> 
 
<dd>This is more likely to get out of balance than the <b>balanced=</b> expression is, because git-annex does not always have a consistent knowledge of how full repositories are. Consider for example if a laptop and a desktop are each sending a new file to the group. They will both pick whichever repository was least full, but that means both files go to the same repository, when a better solution might have been to send the smaller file to a different repository. When using <b>balanced=</b> in the same situation, it's less likely that a repository will want both files.</dd> 
 
<dd>Running git-annex commands with the <b>--rebalance</b> option will make this expression instead behave like the <b>fullysizebalanced</b> expression, which will make repositories want to move files around as necessary in order to get fully balanced.</dd> 
 
<dd>Note that <b>not sizebalanced</b> not a reasonable thing to use in a preferred content expression for the same reasons as <b>not present</b>.</dd> 
<dt><b>fullysizebalanced=groupname[:number|:lackingcopies]</b></dt> 
<dd>This is like <b>sizebalanced</b>, but allows moving content between repositories in the group at any time to keep it fully balanced.</dd> 
 
<dd>Normally &quot;sizebalanced=groupname:number&quot; is the same as &quot;(fullysizebalanced=groupname:number and not copies=groupname:number) or present&quot;</dd> 
 
<dd>When the <b>--rebalance</b> option is used, <b>sizebalanced</b> is the same as <b>fullysizebalanced</b>.</dd> 
<dt><b>anything</b></dt> 
<dd>Always matches.</dd> 
<dt><b>nothing</b></dt> 
<dd>Never matches. (Same as &quot;not anything&quot;)</dd> 
<dt><b>not expression</b></dt> 
<dd>Inverts what the expression matches. For example, <b>not include=archive/*</b> is the same as <b>exclude=archive/*</b></dd> 
<dt><b>and</b> / <b>or</b> / <b>( expression )</b></dt> 
<dd>These can be used to build up more complicated expressions.</dd>
</dl> <h2>TESTING</h2>
<p>To check at the command line which files are matched by a repository's preferred content settings, you can use the --want-get and --want-drop options.</p>
<p>For example, git annex find --want-get --not --in . will find all the files that git annex get --auto will want to get, and git annex find --want-drop --in . will find all the files that git annex drop --auto will want to drop.</p>
<p>The --explain option can be used to understand why a complex preferred content expression matches or fails to match. The expression will be displayed, with each term followed by &quot;[TRUE]&quot; or &quot;[FALSE]&quot; to indicate the value. Irrelevant terms will be ommitted from the explanation, for example <b>&quot;exclude=* and copies=1&quot;</b> will be displayed as <b>&quot;exclude=*[FALSE]&quot;</b></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-vicfg(1)</p>
<p>git-annex-wanted(1)</p>
<p>git-annex-maxsize(1)</p>
<p>&lt;https://git-annex.branchable.com/preferred_content/&gt;</p>
<p>&lt;https://git-annex.branchable.com/preferred_content/standard_groups/&gt;</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
<p>&lt;http://git-annex.branchable.com/&gt;</p>

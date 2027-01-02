---
title: "dgit-downstream-dsc(7)"
name: "dgit-downstream-dsc"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dgit-downstream-dsc/"
description: "dgit-downstream-dsc – setting up dgit push for a new distro"
---

<p>dgit-downstream-dsc – setting up dgit push for a new distro</p> <h2>INTRODUCTION</h2>
<p>This document is aimed at downstreams of Debian. It explains how you can publish your packages' source code both as traditional Debian source packages, and as git branches, using <b>dgit push</b>. Your users will be able to get the source with <b>dgit clone</b>, or with traditional tools such as <b>apt-get source</b>.</p>
<p>Note that often it is unnecessary to publish traditional source packages. Debian-format source packages can be complex, idiosyncratic and difficult to work with. You should avoid them if you can. If you do not need to publish source packages, you can work as a Debian downstream purely using git branches, (using dgit to get the source from Debian in git form). You can build binaries directly from git, and push package source code as a git branch to an ordinary git server. See <b>dgit-user</b>(7).</p>
<p>Not every option is covered here. <b>dgit</b>(1) has a mostly-complete list of config options, although not always with useful descriptions.</p> <h2>NAMES</h2>
<p>You need to choose some names.</p>
<dl> 
<dt><i>distro</i> name</dt> 
<dd>dgit understands each thing it interacts with as a <b>distro</b>. So in dgit terms, you are setting up a distro. <p>You need a name for yourself (ie for your distro). The name will appear in the git tags made by your tools, and in configuration settings. It must be globally unique across all people and institutions who use dgit.</p> <p>You could choose your organisation's domain name, or a part of it if you think that is going to be very unique.</p> <p>The distro name may contain ascii alphanumerics and <b>. + -</b>, although <b>-</b> may be confusing and is probably best avoided. Try to avoid uppercase letters (and underscore): you will be typing this name a lot.</p> <p>For example, if you were the Free Software Foundation Europe (fsfe.org) you might call your distro fsfe or fsfe.org. In the rest of this document we will write <i>distro</i> for your distro name.</p> </dd> 
<dt><i>suite</i> names</dt> 
<dd>In dgit and Debian archive terminology, a <b>suite</b> is a line of development, and/or a Debian release. For example, at the time of writing, Debian has suites like <b>sid</b> aka <b>unstable</b>, <b>trixie</b> aka <b>testing</b>, and <b>bookworm</b> aka <b>stable</b>. There are also ancillary suites like <b>bookworm-security</b>. <p>If your releases align with Debian's releases, then your suites should contain the Debian suite names. <b>Do not</b> use just the Debian names. That will cause confusion. Instead, prepend your organisation's name and a hyphen. For example, FSFE might end up with suites like fsfe-trixie.</p> <p>Suite names end up in git ref and branch names, and on dgit command lines. Suite names can contain alphanumerics and &quot;-&quot;. Other characters may work but are not recommended.</p> </dd>
</dl> <h2>SERVICES</h2>
<p>You will need to run two parallel services:</p>
<dl> 
<dt>git server</dt> 
<dd>This will hold the git branches accessed by dgit. <p>Everyone who will use dgit push needs to be able to update <b>refs/dgit/</b><i>suite</i> (note, not <b>refs/heads/dgit/</b><i>suite</i>) on that server, and to make tags <i>distro</i><b>/</b><i>version</i> and <b>archive/</b><i>distro</i><b>/</b><i>version</i>. Normally this would be done over ssh.</p> <p>The server may host other branches and tags too. So this might be your ordinary git server, or an instance of a git hosting system.</p> <p>Everyone who obtains one of your source packages, or who will run <b>dgit clone</b> and <b>dgit fetch</b>, needs to have at least read access to the git server. Ideally everything would be published via the git smart https protocol.</p> <p>The git server name, and public git url structure, should be chosen so they will not need to change in the future. Best is to give the git server a DNS name of its own.</p> <p>Debian's dgit git server has special access control rules, implemented in <b>dgit-repos-server</b> and <b>dgit-repos-policy-debian</b> in the package <b>dgit-infrastructure</b>. but in most installations this is not needed. If there is no or little distinction between (i) developers who are entitled to upload (push) and (ii) repository administrators, then it is sufficient to provide a git server with a unix account for each user who will be pushing, perhaps using ssh restricted commands.</p> </dd> 
<dt>Debian-format archive (repository)</dt> 
<dd>This holds the source packages. You will probably use the same archive to host your binaries, and point your <b>apt</b> at it. <p>dgit uses the term <b>archive</b> for this.</p> <p>There are a variety of tools for creating and managing a Debian-format archive. In this document we will assume you are using <b>reprepro</b>.</p> <p>Setting up reprepro is not covered in this tutorial. Instead, we assume you already have reprepro working.</p> <p>You should also write appropriate dput configuration, since dgit uses dput to upload packages to the archive. This will involve choosing a dput host name. That's probably your distro name, <i>distro</i>.</p> </dd>
</dl> <h2>CONFIGURATION</h2>
<p>When you have all of the above set up, you are ready to explain to dgit how to access your systems.</p>
<p>dgit is configured via git's configuration system, so this is done with git configuration. See <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p>
<p>Below, each heading is one or more git config keys. <b>bold</b> is literal text and <i>italics</i> is things that vary. In the descriptions of the effects of config settings, we refer to the config values &quot;like this&quot;.</p>
<dl> 
<dt><b>dgit-distro.</b><i>distro</i><b>.git-url</b>, <b>.git-url-suffix</b></dt> 
<dd>Specify the publicly accessible git URLs for your dgit git server. The urls generated are &quot;git-url&quot;<b>/</b><i>package</i>&quot;git-url-suffix&quot; <p>The url should be stable, and publicly accessible, because its name is published in .dsc files. (Note that if you make modified versions of packages from Debian, the copyleft licences used for Free Software often require you to permit your users, employees, and downstreams to further distribute your modified source code.)</p> </dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>/push.git-host</b></dt> 
<dd>The domain name of your git server's ssh interface.</dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>/push.git-user-force</b> <b>dgit-distro.</b><i>distro</i><b>/push.username</b></dt> 
<dd>Some git hosting systems expect everyone to connect over ssh as the same user, often <b>git</b>. If this is the case, set &quot;git-user-force&quot; to that user. <p>If you have a normal git over ssh arrangement, where people ssh as themselves, leave &quot;git-user-force&quot; unset. If a user wishes to override the username (for example, if their local username is not the same as on the server) they can set &quot;username&quot;.</p> </dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>/push.git-url</b></dt> 
<dd>Set this to the empty string. This will arrange that push accesses to the ssh server will use &quot;/push.git-host&quot;, etc.</dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>/push.git-proto</b> <b>git+ssh://</b></dt> 
 
<dt>&quot;dgit-distro.&quot;<i>distro</i><b>/push.git-path</b></dt> 
<dd>The path to your repositories. dgit push will try to push to &quot;git-proto&quot;[&quot;git-user-force&quot;|&quot;username&quot;<b>@</b>]&quot;git-path&quot;<b>/</b><i>package</i><b>.git</b></dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>.git-check</b>, <b>.git-check-suffix</b></dt> 
<dd>dgit clone needs to be able to tell whether there is yet a git repository for a particular package. <p>If you always have a git repository for every package in your archive, perhaps because you never use dput/dupload, and always dgit push, set &quot;git-check&quot; to <b>true</b>.</p> <p>Otherwise, set &quot;git-check&quot; to a url prefix - ideally, https. dgit clone will try to fetch &quot;git-check&quot;<b>/</b><i>package</i>&quot;git-check-suffix&quot; and expect to get either some successful fetch (it doesn't matter what) or a file not found error (http 404 status code). Other outcomes are fatal errors.</p> <p>If your git server runs cgit, then you can set &quot;git-check&quot; to the same as &quot;git-url&quot;, and &quot;git-check-suffix&quot; to <b>/info/refs</b>.</p> </dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>/push.git-check</b>, <b>/push.git-create</b></dt> 
<dd>dgit push also needs to be able to check whether the repo exists. <p>You can set both of these to <b>ssh-cmd</b>, which will use an ssh shell command to test repository existence. Or leave them unset, and dgit push will use the readonly details. If repositories are created automatically on push, somehow, you can set &quot;git-create&quot; to <b>true</b>.</p> </dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>.upload-host</b></dt> 
<dd>What <i>host</i> value to pass to dput, to upload. <p>This is a nickname, not the real host name. You need to provide everyone who will push with an appropriate dput configuration. See <b>dput.cf</b>(5).</p> <p>A good nickname for your upload host is your distro name <i>distro</i>.</p> </dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>.mirror</b></dt> 
<dd>Set this to the url of your source package archive. This is the same string as appears in the 2nd field of each <b>sources.list</b> entry.</dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>.archive-query</b>, <b>.archive-query-url</b></dt> 
<dd>If you have a smallish distro, set &quot;archive-query&quot; to <b>aptget:</b> (with a colon). <p>If your distro is large (eg, if it contains a substantial fraction of Debian) then this will not be very efficient: with this setting, dgit often needs to download and update Sources files.</p> <p>For large distros, it is better to implement the Debian archive ftpmaster API. See &lt;https://api.ftp-master.debian.org/&gt;, and set &quot;archive-query&quot; to <b>ftpmasterapi:</b> (with a colon) and &quot;archive-query-url&quot; to your API base URL. dgit uses these queries: <b>suites</b>, <b>dsc_in_suite/</b><i>isuite</i><b>/</b><i>package</i> and <b>file_in_archive/</b><i>pat</i> (so you need not implement anything else).</p> <p>Alternatively, if your system supports the rmadison protocol, you can set &quot;archive-query&quot; to <b>madison:</b>[<i>madison-distro</i>]. dgit will invoke <b>rmadison</b> -u<i>madison-distro</i>.</p> </dd> 
<dt><b>dgit-suite.</b><i>suite</i><b>.distro</b> <i>distro</i></dt> 
<dd>Set this for every one of your suites. You will have to update this when new suites are created. If you forget, your users can explicitly specify <b>-d</b> <i>distro</i> to dgit.</dd>
</dl> <h2>TEMPLATE GIT REPOSITORY</h2>
<p>When dgit push is used for <i>package</i> for the first time, it must create a git repository on the git server.</p>
<p>If &quot;git-create&quot; is set to <b>ssh-cmd</b>, dgit will use the user's shell access to the server to <b>cp -a _template.git</b> <i>package</i><b>.git</b>. So you should create <b>_template.git</b> with suitable contents.</p>
<p>Note that the ssh rune invoked by dgit does not do any locking. So if two people dgit push the same package at the same time, there will be lossage. Either don't do that, or set up <b>dgit-repos-server</b>.</p> <h2>SSH COMMANDS</h2>
<p>When a user who can push runs dgit, dgit uses ssh to access the git server.</p>
<p>To make use of ssh restricted command easier, and for the benefit of dgit-repos-server, dgit's ssh commands each start with a parseable commentish rune.</p>
<p>The ssh commands used by dgit are these:</p>
<dl> 
<dt><b>: dgit</b> <i>distro</i> <b>git-check</b> <i>package</i> <b>;</b>...</dt> 
<dd>Test whether <i>package</i> has a git repo on the server already. Should print <b>0</b> or <b>1</b> and a newline, and exit status zero in either case. The rest of the command, after <b>;</b>, is a shell implementation of this test. Used when &quot;git-check&quot; is set to <b>ssh-cmd</b>.</dd> 
<dt><b>: dgit</b> <i>distro</i> <b>git-create</b> <i>package</i> <b>;</b>...</dt> 
<dd>Create the git repository for <i>package</i> on the server. See &quot;TEMPLATE GIT REPOSITORY&quot;, above. The rest of the command is an appropriate invocation of cd and cp. Used when &quot;git-create&quot; is set to <b>ssh-cmd</b>.</dd> 
<dt><b>git-receive-pack</b>..., <b>git-upload-pack</b>...</dt> 
<dd>dgit invokes git to access the repository; git then runs these commands. Note that dgit push will first do a git fetch over ssh, so you must provide upload-pack as well as receive-pack.</dd>
</dl>
<p>(There are also other ssh commands which are historical or obscure.)</p> <h2>SEE ALSO</h2>
<p><b>dgit</b>(1)</p>

---
title: "git-annex-enableremote(1)"
name: "git-annex-enableremote"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-enableremote/"
description: "git-annex-enableremote – enables git-annex to use a remote"
---

<p>git-annex-enableremote – enables git-annex to use a remote</p> <h2>SYNOPSIS</h2>
<pre><code>git annex enableremote name|uuid|desc [param=value ...]</code></pre><h2>DESCRIPTION</h2>
<p>Enables use of an existing remote in the current repository, that was set up earlier by <b>git annex initremote</b> run in another clone of the repository.</p>
<p>When enabling a remote, specify the same name used when originally setting up that remote with <b>git annex initremote</b>. Run <b>git annex enableremote</b> without any name to get a list of remote names. Or you can specify the uuid or description of the remote.</p>
<p>Some types of special remotes need parameters to be specified every time they are enabled. For example, the directory special remote requires a directory= parameter every time. The command will prompt for any required parameters you leave out.</p>
<p>This command can also be used to modify the configuration of an existing special remote, by specifying new values for parameters that are usually set when using initremote. (However, some settings such as the as the encryption scheme cannot be changed once a special remote has been created.)</p>
<p>The GPG keys that an encrypted special remote is encrypted with can be changed using the keyid+= and keyid-= parameters. These respectively add and remove keys from the list. However, note that removing a key does NOT necessarily prevent the key's owner from accessing data in the encrypted special remote (which is by design impossible, short of deleting the remote).</p>
<p>One use-case of keyid-= is to replace a revoked key with a new key:</p>
<p> <br/> git annex enableremote mys3 keyid-=revokedkey keyid+=newkey</p>
<p>Also, note that for encrypted special remotes using plain public-key encryption (encryption=pubkey), adding or removing a key has NO effect on files that have already been copied to the remote. Hence using keyid+= and keyid-= with such remotes should be used with care, and make little sense except in cases like the revoked key example above.</p>
<p>If you get tired of manually enabling a special remote in each new clone, you can pass &quot;autoenable=true&quot;. Then when git-annex-init(1) is run in a new clone, it will will attempt to enable the special remote. Of course, this works best when the special remote does not need anything special to be done to get it enabled.</p>
<p>(This command also can be used to enable a git remote that git-annex has found didn't work before and gave up on using, setting <b>remote.&lt;name&gt;.annex-ignore</b>.)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--with-url</b></dt> 
 
 
<dd>This configures the remote with an &quot;annex::&quot; url, which allows git to push to and pull from it, using git-remote-annex.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also, the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-initremote(1)</p>
<p>git-annex-configremote(1)</p>
<p>git-annex-renameremote(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>

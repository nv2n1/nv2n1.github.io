---
title: "git-annex-initremote(1)"
name: "git-annex-initremote"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-initremote/"
description: "git-annex-initremote – creates a special (non-git) remote"
---

<p>git-annex-initremote – creates a special (non-git) remote</p> <h2>SYNOPSIS</h2>
<pre><code>git annex initremote name type=value [param=value ...]</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new special remote, and adds it to <b>.git/config</b>.</p>
<p>Example Amazon S3 remote:</p>
<p> <br/> git annex initremote mys3 type=S3 encryption=hybrid keyid=me@example.com datacenter=EU</p>
<p>Many different types of special remotes are supported by git-annex. For a list and details, see &lt;https://git-annex.branchable.com/special_remotes/&gt;</p>
<p>The remote's configuration is specified by the parameters passed to this command. Different types of special remotes need different configuration values, so consult the documentation of a special remote for details. The command will prompt for any required parameters you leave out; you can also pass --whatelse to see additional parameters.</p>
<p>A few parameters that are supported by all special remotes are documented in the next section below.</p>
<p>Once a special remote has been initialized once with this command, other clones of the repository can also be set up to access it using <b>git annex enableremote</b>.</p>
<p>The name you provide for the remote can't be one that's been used for any other special remote before, because <b>git-annex enableremote</b> uses the name to identify which special remote to enable. If some old special remote that's no longer used has taken the name you want to reuse, you might want to use <b>git annex renameremote</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--with-url</b></dt> 
 
 
<dd>This configures the remote with an &quot;annex::&quot; url, which allows git to push to and pull from it, using git-remote-annex.</dd> 
<dt><b>--whatelse</b> / <b>-w</b></dt> 
<dd>Describe additional configuration parameters that you could specify.</dd> 
 
<dd>For example, if you know you want a S3 remote, but forget how to configure it:</dd> 
 
<dd>git annex initremote mys3 type=S3 --whatelse</dd> 
 
<dd>For a machine-readable list of the parameters, use this with <b>--json</b>.</dd> 
<dt><b>--fast</b></dt> 
<dd>When initializing a remote that uses encryption, a cryptographic key is created. This requires sufficient entropy. If initremote seems to hang or take a long time while generating the key, you may want to Ctrl-c it and re-run with <b>--fast</b>, which causes it to use a lower-quality source of randomness. (Ie, /dev/urandom instead of /dev/random)</dd> 
<dt><b>--sameas=remote</b></dt> 
<dd>Use this when the new special remote uses the same underlying storage as some other remote. This will result in the new special remote having the same uuid as the specified remote, and either can be used to access the same content.</dd> 
 
<dd>The <b>remote</b> can be the name of a git remote, or the description or uuid of any git-annex repository.</dd> 
 
<dd>When using this option, the new remote inherits the encryption settings of the existing remote, so you should not specify any encryption parameters. No other configuration is inherited from the existing remote.</dd> 
 
<dd>This will only work if both remotes use the underlying storage in compatible ways. See this page for information about known compatabilities. &lt;http://git-annex.branchable.com/tips/multiple_remotes_accessing_the_same_data_store/&gt;</dd> 
<dt><b>--private</b></dt> 
<dd>Avoid recording information about the special remote in the git-annex branch. The special remote will only be usable from the repository where it was created.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>COMMON CONFIGURATION PARAMETERS</h2>
<dl> 
<dt><b>encryption</b></dt> 
 
 
<dd>Almost all special remotes support encryption. You will need to specify what encryption, if any, to use.</dd> 
 
<dd>If you do not want any encryption, use <b>encryption=none</b></dd> 
 
<dd>To encrypt to a GPG key, use <b>encryption=hybrid keyid=$keyid ...</b> and fill in the GPG key id (or an email address associated with a GPG key).</dd> 
 
<dd>For details about this and other encrpytion settings, see &lt;https://git-annex.branchable.com/encryption/&gt; or --whatelse</dd> 
<dt><b>autoenable</b></dt> 
<dd>To avoid <b>git annex enableremote</b> needing to be run, you can pass &quot;autoenable=true&quot;. Then when git-annex is run in a new clone, it will attempt to enable the special remote. Of course, this works best when the special remote does not need anything special to be done to get it enabled.</dd> 
<dt><b>cost</b></dt> 
<dd>Specify this to override the default cost of the special remote. This configuration can be overridden by the local git config, eg remote.name.annex-cost.</dd> 
<dt><b>uuid</b></dt> 
<dd>Normally, git-annex initremote generates a new UUID for the new special remote. If you want to, you can specify a UUID for it to use, by passing a uuid=whatever parameter. This can be useful in some unusual situations. But if in doubt, don't do this.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-enableremote(1)</p>
<p>git-annex-configremote(1)</p>
<p>git-annex-renameremote(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>

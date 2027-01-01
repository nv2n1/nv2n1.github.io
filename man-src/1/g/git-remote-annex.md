---
title: "git-remote-annex(1)"
name: "git-remote-annex"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-remote-annex/"
description: "git-remote-annex – remote helper program to store a git repository in a git-annex special remote"
---

<p>git-remote-annex – remote helper program to store a git repository in a git-annex special remote</p> <h2>SYNOPSIS</h2>
<pre><code>git fetch annex::uuid?param=value&amp;param=value...</code></pre><h2>DESCRIPTION</h2>
<p>This is a git remote helper program that allows git to clone, pull and push from a git repository that is stored in a git-annex special remote with an URL that starts with &quot;annex::&quot;</p>
<p>The special remote needs to have a <b>remote.&lt;name&gt;.url</b> configured to use this. That is set up automatically when git cloning from a special remote.</p>
<p>To make git-annex-initremote(1) and git-annex-enableremote(1) configure the url, pass them the <b>--with-url</b> option.</p>
<p>Or, to configure an existing special remote with a shorthand URL, run:</p>
<p>git config remote.name.url annex::</p>
<p>Once the URL is configured, you can use <b>git pull</b>, <b>git push</b>, etc with the special remote much like with any other git remote. But see CONFLICTING PUSHES below for some situations where it behaves slightly differently.</p> <h2>URL FORMAT</h2>
<p>This uses an URL that starts with &quot;annex::&quot;. There are three forms of such URLs:</p>
<dl> 
<dt>Complete URL</dt> 
<dd>This contains the UUID and all configuration parameters of the special remote that were passed when using <b>git-annex initremote</b>.</dd> 
 
<dd>For example, to clone from a directory special remote:</dd> 
 
<dd>git clone annex::358ff77e-0bc3-11ef-bc49-872e6695c0e3?type=directory&amp;encryption=none&amp;directory=/mnt/foo/</dd> 
<dt>Shorthand URL</dt> 
<dd>This makes it easy to configure an existing special remote with an URL without having to come up with the complete URL.</dd> 
 
<dd>annex::</dd> 
 
<dd>When using this shorthand URL, the full URL will be displayed each time you git pull or push, when it's possible for git-annex to determine it. (Although in some cases, like the directory special remote, some parameters may be left off of the displayed URL.)</dd> 
<dt>Web URL</dt> 
<dd>This URL points at a file on the web, which contains the complete annex:: URL.</dd> 
 
<dd>annex::https://example.com/foo-repo</dd> 
 
<dd>Not all special remotes can be accessed by such an URL, for security reasons. Currently, this is limited to httpalso special remotes.</dd>
</dl> <h2>CONFLICTING PUSHES</h2>
<p>Like any git repository, a git repository stored on a special remote can have conflicting things pushed to it from different places. This mostly works the same as any other git repository, eg a push that overwrites other work will be prevented unless forced.</p>
<p>However, it is possible, when conflicting pushes are being done at the same time, for one of the pushes to be overwritten by the other one. In this situation, the overwritten push will appear to have succeeded, but pulling later will show the true situation.</p> <h2>REPOSITORY FORMAT</h2>
<p>The git repository is stored in the special remote using special annex objects with names starting with &quot;GITMANIFEST&quot; and &quot;GITBUNDLE&quot;. For details, see: &lt;https://git-annex.branchable.com/internals/git-remote-annex/&gt;</p>
<p>Pushes to a special remote are usually done incrementally. However, sometimes the whole git repository is re-uploaded. That is done when force pushing a ref, or deleting a ref from the remote. It's also done when too many git bundles accumulate in the special remote, as configured by the <b>remote.&lt;name&gt;.annex-max-git-bundles</b> git config.</p>
<p>Note that a re-upload of the repository does not delete old GITBUNDLE objects from it. This means that refs pushed to the special remote can still be accessed even after deleting or overwriting them.</p>
<p>A push that deletes every ref from the special remote will delete all the accumulated GITBUNDLE objects. But of course, making such a push means that someone who clones from the special remote at that point in time will see an empty remote.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gitremote-helpers/">gitremote-helpers</a>(1)</p>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-initremote(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>

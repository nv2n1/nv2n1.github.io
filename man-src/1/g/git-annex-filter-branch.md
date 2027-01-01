---
title: "git-annex-filter-branch(1)"
name: "git-annex-filter-branch"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-filter-branch/"
description: "git-annex-filter-branch – filter information from the git-annex branch"
---

<p>git-annex-filter-branch – filter information from the git-annex branch</p> <h2>SYNOPSIS</h2>
<pre><code>git annex filter-branch [...]</code></pre><h2>DESCRIPTION</h2>
<p>This copies selected information from the git-annex branch into a git commit object, and outputs its hash. The git commit can be transported to another git repository, and given a branch name such as &quot;foo/git-annex&quot;, and git-annex there will automatically merge that into its git-annex branch. This allows publishing some information from your git-annex branch, without publishing the whole thing.</p>
<p>Other ways to avoid publishing information from a git-annex branch, or remove information from it include git-annex-forget(1), the <b>annex.private</b> git config, and the <b>--private</b> option to git-annex-initremote(1). Those are much easier to use, but this provides full control for those who need it.</p>
<p>With no options, no information at all will be included from the git-annex branch. Use options to specify what to include. All options can be specified multiple times.</p>
<p>When the repository contains information about a private repository (due to <b>annex.private</b> being set, or git-annex initremote --private being used), that private information will be included when allowed by the options, even though it is not recorded on the git-annex branch.</p>
<p>When a repository was created with <b>git annex initremote --sameas=foo</b>, its information will be included when the information for foo is, and excluded when foo is excluded.</p>
<p>When a special remote is configured with importtree=yes or exporttree=yes, normally the git tree corresponding to the repository is included in the git-annex branch, to make sure it does not get garbage collected by <b>git gc</b>. Those trees are *not* included when filtering the git-annex branch. Usually this will not cause any problems, but if such a tree does get garbage collected, it will prevent accessing files on the special remote, until the next time a tree is imported or exported to it.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>path</b></dt> 
 
 
<dd>Include information about all keys of annexed files in the path.</dd> 
<dt>file matching options</dt> 
<dd>The git-annex-matching-options(1) can be used to specify which files in a path to include.</dd> 
<dt><b>--branch=ref</b></dt> 
<dd>Include information about keys referred of annexed files in the branch or treeish.</dd> 
<dt><b>--key=key</b></dt> 
<dd>Include information about a specific key.</dd> 
<dt><b>--all</b></dt> 
<dd>Include information about all keys.</dd> 
<dt><b>--include-key-information-for=repo</b></dt> 
<dd>When including information about a key, include information specific to this repository. The repository can be specified with a uuid or the name of a remote. This option can be used repeatedly to include several repositories.</dd> 
<dt><b>--include-all-key-information</b></dt> 
<dd>Include key information for all repositories, except any excluded with the <b>--exclude-key-information-for</b> option.</dd> 
<dt><b>--exclude-key-information-for=repo</b></dt> 
<dd>When including information about a key, exclude information specific to this repository. The repository can be specified with a uuid or the name of a remote. This option can be used repeatedly to exclude several repositories.</dd> 
<dt><b>--include-repo-config-for=repo</b></dt> 
<dd>Include configuration specific to this repository. The repository can be specified with a uuid or the name of a remote.</dd> 
 
<dd>This includes the configuration of special remotes, which may include embedded credentials, or encryption parameters. It also includes trust settings, preferred content, etc. It does not include information about any git-annex keys. This option can be used repeatedly to include several repositories.</dd> 
<dt><b>--include-all-repo-config</b></dt> 
<dd>Include the configuration of all repositories, except for any excluded with the <b>--exclude-repo-config-for</b> option.</dd> 
<dt><b>--exclude-repo-config-for=repo</b></dt> 
<dd>Exclude configuration specific to this repository. The repository can be specified with a uuid or the name of a remote. This option can be used repeatedly to exclude several repositories.</dd> 
<dt><b>--include-global-config</b></dt> 
<dd>Include global configuration, that is not specific to any repository.</dd> 
 
<dd>This includes configs stored by git-annex-numcopies(1), git-annex-config(1), etc.</dd>
</dl> <h2>EXAMPLES</h2>
<p>You have a big git-annex repository and are splitting the directory &quot;foo&quot; out, to make a smaller repository. You want the smaller repo's git-annex branch to contain all the information about remotes and other configuration, but only information about keys in that directory.</p>
<p> <br/> git-annex filter-branch foo --include-all-key-information \ <br/> --include-all-repo-config --include-global-config</p>
<p>That only includes information about the keys that are currently in the directory &quot;foo&quot;, not keys used by old versions of files. To also include information about the version of the subdir in tag &quot;1.0&quot;, add the option <b>--branch=1.0:foo</b></p>
<p>Your repository has a special remote &quot;bar&quot;, and you want to share information about which annexed files are stored in it, but without sharing anything about the configuration of the remote.</p>
<p> <br/> git-annex filter-branch --all --include-all-key-information \ <br/> --include-all-repo-config --exclude-repo-config-for=bar \ <br/> --include-global-config</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-forget(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>

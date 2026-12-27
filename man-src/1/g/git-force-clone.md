---
title: "git-force-clone(1)"
name: "git-force-clone"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-force-clone/"
description: "git-force-clone – overwrite local repositories with clone"
---

<p><b>git-force-clone</b> - overwrite local repositories with clone</p> <h2>SYNOPSIS</h2>
<pre><code>git-force-clone --help git-force-clone {remote_url} {destination_path} git-force-clone --branch {branch_name} {remote_url} {destination_path}</code></pre><h2>DESCRIPTION</h2>
<p>Provides the basic functionality of <b>git clone</b>, but if the destination git repository already exists it will force-reset it to resemble a clone of the remote.</p>
<p>Because it doesn't actually delete the directory, it is usually significantly faster than the alternative of deleting the directory and cloning the repository from scratch.</p>
<p><b>CAUTION</b>: If the repository exists, this will destroy <i>all</i> local work: changed files will be reset, local branches and other remotes will be removed.</p> <h2>PROCESS</h2>
<p>If <b>target-directory</b> doesn't exist or isn't a git repository then the arguments will simply be passed through to <b>git clone</b>.</p>
<p>If <b>target-directory</b> exists and is a git repository then this will:</p>
<ul> <li>Remove all remotes</li> <li>Set the origin remote to <b>{remote_url}</b> and fetch the remote</li> <li>Discover the default branch, if no branch was specified</li> <li>Check out the selected branch</li> <li>Delete all other local branches</li>
</ul>
<dl> 
 

</dl> <h2>OPTIONS</h2>
<p><b>{remote_url}</b> - The URL for a git remote repository of which to make a clone. <b>{destination_path}</b> - A path to the local git repository location to clone into. <b>--branch {branch_name}</b> - After cloning, checkout this branch.</p> <h2>EXAMPLES</h2>
<p><b>git-force-clone -b master git@github.com:me/repo.git ./repo_dir</b></p> <h2>AUTHOR</h2>
<p>Written by Robin Winslow <i>robin@robinwinslow.co.uk</i>.</p> <h2>REPORTING BUGS</h2>
<p><i>https://github.com/tj/git-extras/issues</i></p> <h2>SEE ALSO</h2>
<p><i>https://github.com/tj/git-extras</i></p>

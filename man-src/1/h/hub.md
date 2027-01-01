---

title: "hub(1)"
name: "hub"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hub/"
description: "hub – make git easier with GitHub"
---

<p>hub – make git easier with GitHub</p> <h2>SYNOPSIS</h2>
<pre><code>hub [--noop] COMMAND [OPTIONS]
hub alias [-s] [SHELL]
hub help hub-COMMAND</code></pre><h2>DESCRIPTION</h2>
<p>Hub is a tool that wraps git in order to extend it with extra functionality that makes it better when working with GitHub.</p> <h2>COMMANDS</h2>
<p>Available commands are split into two groups: those that are already present in git but that are extended through hub, and custom ones that hub provides.</p> <h3>Extended git commands</h3>
<p>hub-am(1)</p>
<p>Replicate commits from a GitHub pull request locally.</p>
<p>hub-apply(1)</p>
<p>Download a patch from GitHub and apply it locally.</p>
<p>hub-checkout(1)</p>
<p>Check out the head of a pull request as a local branch.</p>
<p>hub-cherry-pick(1)</p>
<p>Cherry-pick a commit from a fork on GitHub.</p>
<p>hub-clone(1)</p>
<p>Clone a repository from GitHub.</p>
<p>hub-fetch(1)</p>
<p>Add missing remotes prior to performing git fetch.</p>
<p>hub-init(1)</p>
<p>Initialize a git repository and add a remote pointing to GitHub.</p>
<p>hub-merge(1)</p>
<p>Merge a pull request locally with a message like the GitHub Merge Button.</p>
<p>hub-push(1)</p>
<p>Push a git branch to each of the listed remotes.</p>
<p>hub-remote(1)</p>
<p>Add a git remote for a GitHub repository.</p>
<p>hub-submodule(1)</p>
<p>Add a git submodule for a GitHub repository.</p> <h3>New commands provided by hub</h3>
<p>hub-alias(1)</p>
<p>Show shell instructions for wrapping git.</p>
<p>hub-api(1)</p>
<p>Low-level GitHub API request interface.</p>
<p>hub-browse(1)</p>
<p>Open a GitHub repository in a web browser.</p>
<p>hub-ci-status(1)</p>
<p>Display status of GitHub checks for a commit.</p>
<p>hub-compare(1)</p>
<p>Open a GitHub compare page in a web browser.</p>
<p>hub-create(1)</p>
<p>Create a new repository on GitHub and add a git remote for it.</p>
<p>hub-delete(1)</p>
<p>Delete a repository on GitHub.</p>
<p>hub-fork(1)</p>
<p>Fork the current repository on GitHub and add a git remote for it.</p>
<p>hub-gist(1)</p>
<p>Create and print GitHub Gists.</p>
<p>hub-pull-request(1)</p>
<p>Create a GitHub Pull Request.</p>
<p>hub-pr(1)</p>
<p>Manage GitHub Pull Requests for the current repository.</p>
<p>hub-issue(1)</p>
<p>Manage GitHub Issues for the current repository.</p>
<p>hub-release(1)</p>
<p>Manage GitHub Releases for the current repository.</p>
<p>hub-sync(1)</p>
<p>Fetch git objects from upstream and update local branches.</p> <h2>CONVENTIONS</h2>
<p>Most hub commands are supposed to be run in a context of an existing local git repository. Hub will automatically detect the GitHub repository that the current working directory belongs to by scanning its git remotes.</p>
<p>In case there are multiple git remotes that are all pointing to GitHub, hub assumes that the main one is named &quot;upstream&quot;, &quot;github&quot;, or &quot;origin&quot;, in that order of preference.</p>
<p>When working with forks, it´s recommended that the git remote for your own fork is named &quot;origin&quot; and that the git remote for the upstream repository is named &quot;upstream&quot;. See ⟨https://help.github.com/articles/configuring-a-remote-for-a-fork/⟩</p>
<p>The default branch (usually &quot;master&quot;) for the current repository is detected like so:</p>
 <pre>git symbolic-ref refs/remotes/origin/HEAD</pre> <p>where <i>origin</i> is the name of the git remote for the upstream repository.</p>
<p>The destination where the currently checked out branch is considered to be pushed to depends on the <b>git config push.default</b> setting. If the value is &quot;upstream&quot; or &quot;tracking&quot;, the tracking information for a branch is read like so:</p>
 <pre>git rev-parse --symbolic-full-name BRANCH@{upstream}</pre> <p>Otherwise, hub scans git remotes to find the first one for which <b>refs/remotes/REMOTE/BRANCH</b> exists. The &quot;origin&quot;, &quot;github&quot;, and &quot;upstream&quot; remotes are searched last because hub assumes that it´s more likely that the current branch is pushed to your fork rather than to the canonical repo.</p> <h2>CONFIGURATION</h2> <h3>GitHub OAuth authentication</h3>
<p>Hub will prompt for GitHub username password the first time it needs to access the API and exchange it for an OAuth token, which it saves in <b>~/.config/hub</b>.</p>
<p>To avoid being prompted, use <b>GITHUB_USER</b> and <b>GITHUB_PASSWORD</b> environment variables.</p>
<p>Alternatively, you may provide <b>GITHUB_TOKEN</b>, an access token with <b>repo</b> permissions. This will not be written to <b>~/.config/hub</b>.</p> <h3>HTTPS instead of git protocol</h3>
<p>If you prefer the HTTPS protocol for git operations, you can configure hub to generate all URLs with <b>https:</b> instead of <b>git:</b> or <b>ssh:</b>:</p>
 <pre>$ git config --global hub.protocol https</pre> <p>This will affect <b>clone</b>, <b>fork</b>, <b>remote add</b> and other hub commands that expand shorthand references to GitHub repo URLs.</p> <h3>GitHub Enterprise</h3>
<p>By default, hub will only work with repositories that have remotes which point to <b>github.com</b>. GitHub Enterprise hosts need to be whitelisted to configure hub to treat such remotes same as github.com:</p>
 <pre>$ git config --global --add hub.host MY.GIT.ORG</pre> <p>The default host for commands like <b>init</b> and <b>clone</b> is still <b>github.com</b>, but this can be affected with the <b>GITHUB_HOST</b> environment variable:</p>
 <pre>$ GITHUB_HOST=my.git.org git clone myproject</pre> <h3>Environment variables</h3>
<p><b>HUB_VERBOSE</b></p>
<p>If this environment variable is set, verbose logging will be printed to stderr.</p>
<p><b>HUB_CONFIG</b></p>
<p>The file path where hub configuration is read from and stored. If <b>XDG_CONFIG_HOME</b> is present, the default is <b>$XDG_CONFIG_HOME/hub</b>; otherwise it´s <b>$HOME/.config/hub</b>. The configuration file is also searched for in <b>XDG_CONFIG_DIRS</b> per XDG Base Directory Specification.</p>
<p><b>HUB_PROTOCOL</b></p>
<p>One of &quot;https&quot;, &quot;ssh&quot;, or &quot;git&quot; as preferred protocol for git clone/push.</p>
<p><b>GITHUB_HOST</b></p>
<p>The GitHub hostname to default to instead of &quot;github.com&quot;.</p>
<p><b>GITHUB_TOKEN</b></p>
<p>OAuth token to use for GitHub API requests.</p>
<p><b>GITHUB_USER</b></p>
<p>The GitHub username of the actor of GitHub API operations.</p>
<p><b>GITHUB_PASSWORD</b></p>
<p>The GitHub password used to exchange user credentials for an OAuth token that gets stored in hub configuration. If not set, it may be interactively prompted for on first run.</p>
<p><b>GITHUB_REPOSITORY</b></p>
<p>A value in &quot;OWNER/REPO&quot; format that specifies the repository that API operations should be performed against. Currently only used to infer the default value of <b>GITHUB_USER</b> for API requests.</p> <h2>BUGS</h2>
<p>⟨https://github.com/github/hub/issues⟩</p> <h2>AUTHORS</h2>
<p>⟨https://github.com/github/hub/contributors⟩</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git/">git</a>(1), <a href="/docs/linux/man/1-git-clone/">git-clone</a>(1), <a href="/docs/linux/man/1-git-remote/">git-remote</a>(1), <a href="/docs/linux/man/1-git-init/">git-init</a>(1), ⟨https://github.com/github/hub⟩</p>

---

title: "git-pull-request(1)"
name: "git-pull-request"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-pull-request/"
description: "git-pull-request – Create pull request for GitHub project"
---

<p><b>git-pull-request</b> - Create pull request for GitHub project</p> <h2>SYNOPSIS</h2>
<pre><code>git-pull-request [&lt;branch&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Create pull request for a project on GitHub via command line.</p>
<p>A personal access token is required for making the API call to open the pull request(s) in GitHub. API Documentation here <i>https://docs.github.com/en/rest/reference/pulls#create-a-pull-request</i></p>
<p>Make sure the personal access token has the right <b>OAuth</b> scopes for the repo(s)</p>
<p>Use <b>GITHUB_TOKEN</b> environment variable, or <b>git config --global --add git-extras.github-personal-access-token &lt;your-personal-access-token&gt;</b></p>
<p>If using multiple accounts, override the global value in the specific repo using <b>git config git-extras.github-personal-access-token &lt;other-acc-personal-access-token&gt;</b></p> <h2>OPTIONS</h2>
<p>&lt;branch&gt;</p>
<p>The local branch to push and use as the pull request head. The base branch is prompted separately.</p> <h2>EXAMPLES</h2>
<pre>$ git pull-request master
Everything up-to-date
  create pull-request for spacewander/spacewander-toolbox 'master'
  title: test
  body:
  base [master]:
  GitHub two-factor authentication code (leave blank if not set up):
...</pre> <h2>AUTHOR</h2>
<p>Written by Tj Holowaychuk &lt;<i>tj@vision-media.ca</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>

---

title: "git-fork(1)"
name: "git-fork"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-fork/"
description: "git-fork – Fork a repo on github"
---

<p><b>git-fork</b> - Fork a repo on github</p> <h2>SYNOPSIS</h2>
<pre><code>git-fork [&lt;github-repo-url&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>If a github repo url is given, fork the repo. Like clone but forks first.</p>
<dl> 
<dt>1.</dt> 
<dd>forks the repo on github</dd> 
<dt>2.</dt> 
<dd>clones the repo into the current dir</dd> 
<dt>3.</dt> 
<dd>adds the original repo as a remote called <b>upstream</b></dd> 
 

</dl>
<p>If a url is not given and the current dir is a github repo, fork the repo.</p>
<dl> 
<dt>1.</dt> 
<dd>forks the current repo</dd> 
<dt>2.</dt> 
<dd>rename the <b>origin</b> remote repo to <b>upstream</b></dd> 
<dt>3.</dt> 
<dd>adds the forked repo as a remote called <b>origin</b></dd> 
 

</dl>
<p>Remotes will use ssh if you have it configured with GitHub, if not, https will be used.</p>
<p>Create a fork of a project on GitHub via command line.</p>
<p>A personal access token is required for making the API call to create a fork in GitHub. API Documentation here <i>https://docs.github.com/en/rest/reference/repos#forks</i></p>
<p>Make sure the personal access token has the right <b>OAuth</b> scopes for the repo(s)</p>
<p>Use <b>GITHUB_TOKEN</b> environment variable, or <b>git config --global --add git-extras.github-personal-access-token &lt;your-personal-access-token&gt;</b></p>
<p>If using multiple accounts, override the global value in the specific repo using <b>git config git-extras.github-personal-access-token &lt;other-acc-personal-access-token&gt;</b></p> <h2>EXAMPLE</h2>
<p>Fork expect.js:</p>
<dl> 
 
<dd> <pre>$ git fork https://github.com/LearnBoost/expect.js</pre> </dd> 
 

</dl>
<p>or just:</p>
<dl> 
 
<dd> <pre>$ git fork LearnBoost/expect.js</pre> </dd> 
 

</dl>
<p>Then:</p>
<dl> 
 
<dd> <pre>$ ..&lt;forks into your github profile and clones repo locally to expect.js dir&gt;...
$ cd expect.js &amp;&amp; git remote -v
  origin          git@github.com:&lt;user&gt;/expect.js (fetch)
  origin          git@github.com:&lt;user&gt;/expect.js (push)
  upstream        git@github.com:LearnBoost/expect.js (fetch)
  upstream        git@github.com:LearnBoost/expect.js (push)</pre> </dd> 
 

</dl>
<p>If the current dir is a clone of expect.js, this has the same effect:</p>
<dl> 
 
<dd> <pre>$ git fork</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Written by Andrew Griffiths &lt;<i>mail@andrewgriffithsonline.com</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>

---

title: "git-request-pull(1)"
name: "git-request-pull"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-request-pull/"
description: "git-request-pull – Generates a summary of pending changes"
---

<p>git-request-pull – Generates a summary of pending changes</p> <h2>SYNOPSIS</h2>
<pre><code>git request-pull [-p] &lt;start&gt; &lt;URL&gt; [&lt;end&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Generate a request asking your upstream project to pull changes into their tree. The request, printed to the standard output, begins with the branch description, summarizes the changes, and indicates from where they can be pulled.</p>
<p>The upstream project is expected to have the commit named by <i>&lt;start&gt;</i> and the output asks it to integrate the changes you made since that commit, up to the commit named by <i>&lt;end&gt;</i>, by visiting the repository named by <i>&lt;URL&gt;</i>.</p> <h2>OPTIONS</h2>
<p>-p</p>
<p>Include patch text in the output.</p>
<p>&lt;start&gt;</p>
<p>Commit to start at. This names a commit that is already in the upstream history.</p>
<p>&lt;URL&gt;</p>
<p>The repository URL to be pulled from.</p>
<p>&lt;end&gt;</p>
<p>Commit to end at (defaults to HEAD). This names the commit at the tip of the history you are asking to be pulled.</p><p>When the repository named by <i>&lt;URL&gt;</i> has the commit at a tip of a ref that is different from the ref you have locally, you can use the <i>&lt;local&gt;</i><b>:</b><i>&lt;remote&gt;</i> syntax, to have its local name, a colon <b>:</b>, and its remote name.</p> <h2>EXAMPLES</h2>
<p>Imagine that you built your work on your <b>master</b> branch on top of the <b>v1.0</b> release, and want it to be integrated into the project. First you push that change to your public repository for others to see:</p>
 <pre>git push https://git.ko.xz/project master</pre> <p>Then, you run this command:</p>
 <pre>git request-pull v1.0 https://git.ko.xz/project master</pre> <p>which will produce a request to the upstream, summarizing the changes between the <b>v1.0</b> release and your <b>master</b>, to pull it from your public repository.</p>
<p>If you pushed your change to a branch whose name is different from the one you have locally, e.g.</p>
 <pre>git push https://git.ko.xz/project master:for-linus</pre> <p>then you can ask that to be pulled with</p>
 <pre>git request-pull v1.0 https://git.ko.xz/project master:for-linus</pre> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>

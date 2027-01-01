---
title: "gh-repo-create(1)"
name: "gh-repo-create"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-repo-create/"
description: "gh-repo-create – Create a new repository"
---

<p>gh-repo-create – Create a new repository</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh repo create [&lt;name&gt;] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Create a new GitHub repository.</p>

<p>To create a repository interactively, use <b>gh repo create</b> with no arguments.</p>

<p>To create a remote repository non-interactively, supply the repository name and one of <b>--public</b>, <b>--private</b>, or <b>--internal</b>. Pass <b>--clone</b> to clone the new repository locally.</p>

<p>To create a remote repository from an existing local repository, specify the source directory with <b>--source</b>. By default, the remote repository name will be the name of the source directory. Pass <b>--push</b> to push any local commits to the new repository.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--add-readme</b></dt> 
<dd>Add a README file to the new repository  </dd> 
<dt><b>-c</b>, <b>--clone</b></dt> 
<dd>Clone the new repository to the current directory  </dd> 
<dt><b>-d</b>, <b>--description</b> <b>&lt;string&gt;</b></dt> 
<dd>Description of the repository  </dd> 
<dt><b>--disable-issues</b></dt> 
<dd>Disable issues in the new repository  </dd> 
<dt><b>--disable-wiki</b></dt> 
<dd>Disable wiki in the new repository  </dd> 
<dt><b>-g</b>, <b>--gitignore</b> <b>&lt;string&gt;</b></dt> 
<dd>Specify a gitignore template for the repository  </dd> 
<dt><b>-h</b>, <b>--homepage</b> <b>&lt;URL&gt;</b></dt> 
<dd>Repository home page URL  </dd> 
<dt><b>--include-all-branches</b></dt> 
<dd>Include all branches from template repository  </dd> 
<dt><b>--internal</b></dt> 
<dd>Make the new repository internal  </dd> 
<dt><b>-l</b>, <b>--license</b> <b>&lt;string&gt;</b></dt> 
<dd>Specify an Open Source License for the repository  </dd> 
<dt><b>--private</b></dt> 
<dd>Make the new repository private  </dd> 
<dt><b>--public</b></dt> 
<dd>Make the new repository public  </dd> 
<dt><b>--push</b></dt> 
<dd>Push local commits to the new repository  </dd> 
<dt><b>-r</b>, <b>--remote</b> <b>&lt;string&gt;</b></dt> 
<dd>Specify remote name for the new repository  </dd> 
<dt><b>-s</b>, <b>--source</b> <b>&lt;string&gt;</b></dt> 
<dd>Specify path to local repository to use as source  </dd> 
<dt><b>-t</b>, <b>--team</b> <b>&lt;name&gt;</b></dt> 
<dd>The name of the organization team to be granted access  </dd> 
<dt><b>-p</b>, <b>--template</b> <b>&lt;repository&gt;</b></dt> 
<dd>Make the new repository based on a template repository   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># create a repository interactively
gh repo create
# create a new remote repository and clone it locally
gh repo create my-project --public --clone
# create a remote repository from the current directory
gh repo create my-project --private --source=. --remote=upstream
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-repo(1)</b></p>

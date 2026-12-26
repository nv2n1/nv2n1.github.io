---

title: "git-scp(1)"
name: "git-scp"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-scp/"
description: "git-scp – Copy files to SSH compatible git-remote"
---

<p><b>git-scp</b> - Copy files to SSH compatible <b>git-remote</b></p> <h2>SYNOPSIS</h2>
<pre><code>`git scp` -h|help|?
`git scp` &lt;remote&gt; [&lt;commits&gt;...|&lt;path&gt;...]
`git rscp` &lt;remote&gt; &lt;path&gt;</code></pre><h2>DESCRIPTION</h2>
<p>A convenient way to copy files from the current working tree to the working directory of a remote repository. If a <b>&lt;commits&gt;...</b> is provided, only files that has changed within the commit range will be copied.</p>
<p>Internally this script uses <b>rsync</b> and not <b>scp</b> as the name suggests.</p>
<p><b>git-rscp</b> - The reverse of <b>git-scp</b>. Copies specific files from the working directory of a remote repository to the current working directory.</p> <h2>OPTIONS</h2>
<p>&lt;remote&gt;</p>
<dl> 
 
<dd> <pre>The git remote where you want to copy your files.</pre> </dd> 
 

</dl>
<p>&lt;commits&gt;...</p>
<dl> 
 
<dd> <pre>Any commit, commit range or tree. Uses `git-diff`(1)</pre> </dd> 
 

</dl>
<p>&lt;path&gt;...</p>
<dl> 
 
<dd> <pre>The &lt;paths&gt; parameters, when given, are used to limit the diff to the named paths (you can give directory names and get diff for all files under them).</pre> </dd> 
 

</dl> <h2>GIT CONFIGS</h2>
<p>To sanitize files using <b>dos2unix</b> before copying files</p>
<dl> 
 
<dd> <pre>$ git config --global --add extras.scp.sanitize dos2unix</pre> </dd> 
 

</dl>
<p>You can run the files through PHP lint (i.e. <b>php -l</b>) before copying files</p>
<dl> 
 
<dd> <pre>$ git config --global --add extras.scp.sanitize php_lint</pre> </dd> 
 

</dl> <h2>EXAMPLES</h2>
<p>Make sure you have <b><a href="/docs/linux/man/1-git-remote/">git-remote</a></b>(1) setup</p>
<dl> 
 
<dd> <pre>$ git remote add staging myStagingServer:/var/www/html</pre> </dd> 
 

</dl>
<p>Copy unstaged files to remote. Useful when you want to make quick test without making any commits</p>
<dl> 
 
<dd> <pre>$ git scp staging</pre> </dd> 
 

</dl>
<p>Copy staged and unstaged files to remote</p>
<dl> 
 
<dd> <pre>$ git scp staging HEAD</pre> </dd> 
 

</dl>
<p>Copy files that has been changed in the last commit, plus any staged or unstaged files to remote</p>
<dl> 
 
<dd> <pre>$ git scp staging HEAD~1</pre> </dd> 
 

</dl>
<p>Copy files that has been changed between now and a tag</p>
<dl> 
 
<dd> <pre>$ git scp staging v1.2.3</pre> </dd> 
 

</dl>
<p>Copy specific files</p>
<dl> 
 
<dd> <pre>$ git scp staging index.html .gitignore .htaccess</pre> </dd> 
 

</dl>
<p>Copy specific directory</p>
<dl> 
 
<dd> <pre>$ git scp staging js/vendor/</pre> </dd> 
 

</dl>
<p>Copy files from specific directory to multiple servers</p>
<dl> 
 
<dd> <pre>$ for dest in web1 web2 web3; do
    git diff --name-only 4.8.3 4.8.2 app/code/community app/design skin/ | xargs git scp $dest
done;</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Written by Chern Jie &lt;<i>lim@chernjie.com</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/chernjie/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>

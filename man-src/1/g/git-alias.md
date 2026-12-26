---

title: "git-alias(1)"
name: "git-alias"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-alias/"
description: "git-alias – Define, search and show aliases"
---

<p><b>git-alias</b> - Define, search and show aliases</p> <h2>SYNOPSIS</h2>
<pre><code>git-alias
git-alias &lt;search-pattern&gt;
git-alias &lt;alias-name&gt; &lt;command&gt;
git-alias [--global]
git-alias [--local]
git-alias [--global] &lt;search-pattern&gt;
git-alias [--local] &lt;search-pattern&gt;
git-alias [--global] &lt;alias-name&gt; &lt;command&gt;
git-alias [--local] &lt;alias-name&gt; &lt;command&gt;</code></pre><h2>DESCRIPTION</h2>
<p>List all aliases, show one alias, or set one (global or local) alias.</p> <h2>OPTIONS</h2>
<p>--global</p>
<p>Show or create alias in the system config</p>
<p>--local</p>
<p>Show or create alias in the repository config</p>
<p>&lt;search-pattern&gt;</p>
<p>The pattern used to search aliases.</p>
<p>&lt;alias-name&gt;</p>
<p>The name of the alias to create.</p>
<p>&lt;command&gt;</p>
<p>The command for which you are creating an alias.</p> <h2>EXAMPLES</h2>
<p>Defining a new alias:</p>
<dl> 
 
<dd> <pre>$ git alias last &quot;cat-file commit HEAD&quot;</pre> </dd> 
 

</dl>
<p>Providing only one argument, <b>git-alias</b> searches for aliases matching the given value:</p>
<dl> 
 
<dd> <pre>$ git alias ^la
last = cat-file commit HEAD</pre> </dd> 
 

</dl>
<p><b>git-alias</b> will show all aliases if no argument is given:</p>
<dl> 
 
<dd> <pre>$ git alias
s = status
amend = commit --amend
rank = shortlog -sn --no-merges
whatis = show -s --pretty='tformat:%h (%s, %ad)' --date=short
whois = !sh -c 'git log -i -1 --pretty=&quot;format:%an &lt;%ae&gt;</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Written by Jonhnny Weslley &lt;<i>jw@jonhnnyweslley.net</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>

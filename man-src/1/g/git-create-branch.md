---

title: "git-create-branch(1)"
name: "git-create-branch"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-create-branch/"
description: "git-create-branch – Create branches"
---

<p><b>git-create-branch</b> - Create branches</p>  <h2>DESCRIPTION</h2>
<p>Creates local branch named &lt;branchname&gt; and optionally sets up a remote tracking branch.</p> <h2>OPTIONS</h2>
<p>Setup a remote tracking branch using <b>remote_name</b>. If <b>remote_name</b> is not supplied, use <b>origin</b> by default.</p>
<p>&lt;--from [start_point]&gt;</p>
<p>Setup a start point when the branch created. If <b>--from</b> is not supplied, use the current branch by default.</p>
<p>&lt;branchname&gt;</p>
<p>The name of the branch to create.</p> <h2>PREFERENCES</h2>
<p>You may save your default preference for the <b>remote</b> option above by using <b>git config</b> with the key <b>git-extras.create-branch.remote</b> whose value will be the default remote when <b>[-r|--remote]</b> is not specified.</p>
<dl> 
 
<dd> <pre>$ git config git-extras.create-branch.remote lucinda</pre> </dd> 
 

</dl>
<p>The command line option <b>-r|--remote</b> will override this preference.</p> <h2>EXAMPLES</h2>
<p>With no remote preference set:</p>
<dl> 
 
<dd> <pre># creates local branch 'integration'
$ git create-branch integration
# creates local &amp; remote branch 'integration' (on default 'origin')
$ git create-branch -r integration
# creates local &amp; remote branch 'integration' on 'upstream'
$ git create-branch -r upstream integration</pre> </dd> 
 

</dl>
<p>With <b>git-extras.create-branch.remote</b> preference set to 'lucinda':</p>
<dl> 
 
<dd> <pre># creates local &amp; remote branch 'integration' (on preference 'lucinda')
$ git create-branch integration
# overriding preference, using default `-r` of 'origin'
# creates local &amp; remote branch 'integration' on default 'origin'
$ git create-branch -r integration
# overriding preference, using specified `-r` of 'upstream'
# creates local &amp; remote branch 'integration' on 'upstream'
$ git create-branch -r upstream integration</pre> </dd> 
 

</dl> <h2>NOTES</h2>
<ul> <li>As of 4.4.0, the default behavior has changed. <b>git-create-branch</b> will no longer automatically setup a remote tracking branch unless the <b>-r|-remote</b> option is specified. See additional note on preference feature in 4.8.0-dev below.</li> <li>As of 4.8.0-dev, the <b>remote</b> option can be set via <b>git config</b> preference as described in <i>Preferences</i> section.</li>
</ul>
<dl> 
 

</dl> <h2>AUTHOR</h2>
<p>Written by Jonhnny Weslley &lt;<i>jw@jonhnnyweslley.net</i>&gt; Modified by Mark Pitman &lt;<i>mark.pitman@gmail.com</i>&gt;, Brian Murrell &lt;<i>btmurrell@gmail.com</i>&gt;.</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>

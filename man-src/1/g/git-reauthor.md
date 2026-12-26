---

title: "git-reauthor(1)"
name: "git-reauthor"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-reauthor/"
description: "git-reauthor – Rewrite history to change author's identity"
---

<p><b>git-reauthor</b> - Rewrite history to change author's identity</p> <h2>SYNOPSIS</h2>
<pre><code>git reauthor [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Lets you replace the author and/or committer identities in commits and tags.</p>
<p>The command goes through all existing commits and tags in all local branches to selectively modify the identities present in those objects. All the other information such as dates, messages,.. are preserved.</p>
<p>You can rewrite all the identities in the commits and tags objects by using the --all flag, or only replace the identities whose email matches the value of the --old-email option. It is also possible to limit the rewrite to a certain type of identity: the author or the committer identity. By default, both of them are affected. <br/> For each of those identities to update, the command will replace the name and/or email with the new correct values as defined via the options. If the new identity name to set is not defined, the current one will be kept (and vice-versa with the email).</p>
<p><b>WARNING!</b> This command rewrites history and as a result you will not able to push your branch to the remote without using the --force option. <br/> See more information with <b>git help filter-branch</b>.</p> <h2>OPTIONS</h2>
<p>-a, --all</p>
<dl> 
 
<dd> <pre>Rewrite ALL identities in commits and tags.</pre> </dd> 
 

</dl>
<p>-c, --use-config</p>
<dl> 
 
<dd> <pre>Define correct values from user Git config
Values of --correct-email and --correct-name options take precedence over the ones from the config if specified as well</pre> </dd> 
 

</dl>
<p>-e, --correct-email &lt;<i>email</i>&gt;</p>
<dl> 
 
<dd> <pre>Define the correct email to set
Empty email '' is allowed</pre> </dd> 
 

</dl>
<p>-n, --correct-name &lt;<i>name</i>&gt;</p>
<dl> 
 
<dd> <pre>Define the correct name to set
Empty name '' is not allowed</pre> </dd> 
 

</dl>
<p>-o, --old-email &lt;<i>email</i>&gt;</p>
<dl> 
 
<dd> <pre>Rewrite identities matching old email in commits and tags
Empty email '' is allowed</pre> </dd> 
 

</dl>
<p>-t, --type &lt;<i>id</i>&gt;</p>
<dl> 
 
<dd> <pre>Define the type of identities affected by the rewrite
Possible type identifiers are: author, committer, both (default)</pre> </dd> 
 

</dl> <h2>EXAMPLES</h2>
<p>Replace the personal email and name of Jack to his work ones</p>
<dl> 
 
<dd> <pre>$ git reauthor --old-email jack@perso.me --correct-email jack@work.com --correct-name 'Jack Foobar'</pre> </dd> 
 

</dl>
<p>Replace the email and name of Jack to the ones defined in the Git config</p>
<dl> 
 
<dd> <pre>$ git reauthor --old-email jack@perso.me --use-config</pre> </dd> 
 

</dl>
<p>Replace only the email of Jack (keep the name already used)</p>
<dl> 
 
<dd> <pre>$ git reauthor --old-email jack@perso --correct-email jack@perso.me</pre> </dd> 
 

</dl>
<p>Change only the committer email of Jack (keep the author email already used)</p>
<dl> 
 
<dd> <pre>$ git reauthor --old-email jack@perso.me --correct-email jack@work.com --type committer</pre> </dd> 
 

</dl>
<p>Change only the name and keep email to merge one user with multiple pseudonyms.</p>
<dl> 
 
<dd> <pre>$ git reauthor --old-email jack@perso.me --correct-name Jack</pre> </dd> 
 

</dl>
<p>Set Jack's identity as the only one of the whole repository</p>
<dl> 
 
<dd> <pre>$ git reauthor --all --correct-email jack@perso.me --correct-name Jack</pre> </dd> 
 

</dl>
<p>Set Jack as the only committer of the whole repository (keeps authors)</p>
<dl> 
 
<dd> <pre>$ git reauthor --all --correct-email jack@perso.me --correct-name Jack --type committer</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Written by Damien Tardy-Panis &lt;<i>damien@tardypad.me</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>

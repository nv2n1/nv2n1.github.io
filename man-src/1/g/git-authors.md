---

title: "git-authors(1)"
name: "git-authors"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-authors/"
description: "git-authors – Generate authors report"
---

<p><b>git-authors</b> - Generate authors report</p> <h2>SYNOPSIS</h2>
<pre><code>git-authors [-l, --list] [--no-email]</code></pre><h2>DESCRIPTION</h2>
<p>See the &quot;MAPPING AUTHORS&quot; section of <b><a href="/docs/linux/man/1-git-shortlog/">git-shortlog</a></b>(1) to coalesce together commits by the same person.</p> <h2>OPTIONS</h2>
<p>-l, --list</p>
<p>Show authors.</p>
<p>--no-email</p>
<p>Don't show authors' email.</p> <h2>EXAMPLES</h2>
<p>Updating AUTHORS file:</p>
<dl> 
 
<dd> <pre>$ git authors</pre> </dd> 
 

</dl>
<p>Listing authors:</p>
<dl> 
 
<dd> <pre>$ git authors --list
TJ Holowaychuk &lt;tj@vision-media.ca&gt;
hemanth.hm &lt;hemanth.hm@gmail.com&gt;
Jonhnny Weslley &lt;jw@jonhnnyweslley.net&gt;
nickl- &lt;github@jigsoft.co.za&gt;
Leila Muhtasib &lt;muhtasib@gmail.com&gt;</pre> </dd> 
 

</dl>
<p>Listing authors without email:</p>
<dl> 
 
<dd> <pre>$ git authors --list --no-email
TJ Holowaychuk
hemanth.hm
Jonhnny Weslley
nickl-
Leila Muhtasib</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Written by Titus Wormer &lt;<i>tituswormer@gmail.com</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>

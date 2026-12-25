---

title: "vipe(1)"
name: "vipe"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vipe/"
description: "vipe – edit pipe"
---

<p>vipe – edit pipe</p> <h2>SYNOPSIS</h2>
<pre><code>command1 | vipe | command2</code></pre><h2>DESCRIPTION</h2>
<p>vipe allows you to run your editor in the middle of a unix pipeline and edit the data that is being piped between programs. Your editor will have the full data being piped from command1 loaded into it, and when you close it, that data will be piped into command2.</p> <h2>ARGUMENTS</h2>
<p>vipe takes an argument --suffix that can be used to provide a file extension to the temp file generated. This enables editors to provide syntax highlighting and activate modes. For example, you can call vipe like</p>

<pre>  vipe --suffix csv
</pre>
<p>to create a tempfile with .csv extensions which makes Emacs (or your favorite editor) launch in CSV major mode.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>EDITOR</dt> 
<dd>Editor to use.</dd> 
<dt>VISUAL</dt> 
<dd>Also supported to determine what editor to use.</dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright 2006 by Joey Hess &lt;id@joeyh.name&gt;</p>
<p>Licensed under the GNU GPL.</p>

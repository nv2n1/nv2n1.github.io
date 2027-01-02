---
title: "lesana-init(1)"
name: "lesana-init"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lesana-init/"
description: "lesana-init – initialize a lesana collection"
---

<p>lesana-init – initialize a lesana collection</p> <h2>SYNOPSIS</h2>
<pre><code>lesana init [–help] [–collection &lt;collection&gt;] [–no-git]</code></pre><h2>DESCRIPTION</h2>
<p>lesana init initializes a new lesana collection.</p>
<p>It will create the directory (if it does not exist) and, unless <b>--no-git</b> is specified it will initialize it as a git repository, create a <b>.gitignore</b> file with some relevant contents and add hooks to update the local cache when the files are changed via git.</p>
<p>It will then create a skeleton <b>settings.yaml</b> file and open it in an editor to start configuring the collection.</p>
<p>When leaving the editor, again unless <b>--no-git</b> is used, it will add this file to the git staging area, but not commit it.</p>
<p>It is safe to run this command on an existing repository, e.g. to install the hooks on a new clone, but it will overwrite the hooks themselves even if they have been changed by the user.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--help<b>,</b><b> -h</b></b></dt> 
<dd>Prints an help message and exits.</dd> 
<dt><b>--collection</b><i> COLLECTION,<b></b></i><b><b> -c</b></b><i><b> COLLECTION</b></i></dt> 
<dd>The directory where the collection will be initialized. Default is .</dd> 
<dt><b>--no-git</b></dt> 
<dd>Do not use git in the current collection.</dd>
</dl><h2>Author</h2>
<p>valhalla@trueelena.org</p> <h2>Copyright</h2>
<p>2020-2021, Elena Grandi</p>

---
title: "subuser(1)"
name: "subuser"
section: "1"
letter: "s"
url: "/docs/linux/man/1-subuser/"
description: "subuser – install, administer, and run desktop applications with Docker."
---

<p>subuser – install, administer, and run desktop applications with Docker.</p> <h2>SYNOPSIS</h2>
<pre><code>subuser [SUBCOMMAND] [SUBCOMMAND ARGS]</code></pre><h2>DESCRIPTION</h2>
<p>subuser allows you to install and administer desktop applications contained using Docker. This is useful if you need to provide portability across Linux distributions or hightened security. The applications have limited access to the main system and user files. Access is granted solely through a whitelisting permissions file.</p> <h2>OPTIONS</h2>
<p>Pass the <b>--help</b> option to any subcommand in order to find its options. The following subcommands are available:</p>
<dl> 
<dt><b>subuser</b></dt> 
<dd>Add, remove, and configure subusers</dd> 
<dt><b>run</b></dt> 
<dd>Run subusers</dd> 
<dt><b>repository</b></dt> 
<dd>Add and configure repositories</dd> 
<dt><b>update</b></dt> 
<dd>Update subuser images</dd> 
<dt><b>remove-old-images</b></dt> 
<dd>Remove unused images to free up disk space</dd> 
<dt><b>registry</b></dt> 
<dd>Interact with the subuser registry</dd> 
<dt><b>list</b></dt> 
<dd>List subusers and images</dd> 
<dt><b>describe</b></dt> 
<dd>Describe subusers and images</dd> 
<dt><b>repair</b></dt> 
<dd>Repair your subuser installation. Useful after migrating to a new system.</dd> 
<dt><b>pkg</b></dt> 
<dd>Create new subuser images</dd> 
<dt><b>dev</b></dt> 
<dd>Use subuser to create portable and reproducible dev environments</dd> 
<dt><b>version</b></dt> 
<dd>Print subuser's version information</dd>
</dl> <h2>EXAMPLES</h2>
<p>To create a subuser named web-browsing based on the iceweasel image</p>
 <pre>$ subuser subuser add web-browsing iceweasel@default</pre> 
<p>To run that subuser</p>
 <pre>$ subuser run web-browsing</pre> 
<p>To create a second subuser, also based on the iceweasel image, but this time reserved for internet banking</p>
 <pre>$ subuser subuser add internet-banking iceweasel@default</pre> 
<p>To run that subuser</p>
 <pre>$ subuser run internet-banking</pre> 
<p>To add a subuser to the PATH</p>
 <pre>$ subuser subuser add-to-path internet-banking</pre> 
<p>To update your subuser images</p>
 <pre>$ subuser update all</pre> 
<p>All updates are atomic, and you can continue to use your subusers while the update command is running. If you find that an older version of a subuser's image was better, you can always roll back the update for that subuser</p>
 <pre>$ subuser registry log
$ subuser lock-subuser-to internet-banking &lt;commit-hash-from-log&gt;</pre>  <h2>AUTHOR</h2>
<p>Timothy Hobbs (timothy.hobbs.cz)</p>

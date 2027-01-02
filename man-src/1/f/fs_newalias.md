---
title: "fs_newalias(1)"
name: "fs_newalias"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_newalias/"
description: "fs_newalias – Creates a new alias for a cell"
---

<p>fs_newalias – Creates a new alias for a cell</p> <h2>SYNOPSIS</h2>
<pre><code>fs newalias [-alias] &lt;alias name&gt;
[-name] &lt;cell name&gt; [-help]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fs newalias</b> command is used when the AFS Cache Manager is in Dynamic Root (<b>-dynroot</b>) mode. It creates a symbolic link in <i>/afs</i> from an alias to the full name of the cell. It also creates a symbolic link from the alias prepended with &quot;.&quot; to the full name of the cell prepended with &quot;.&quot;, the convention for access to the read/write version of the &quot;root.cell&quot; volume of that cell.</p>
<p>This command is used to supplement aliases created via the <i>CellAlias</i> configuration file when <b>afsd</b> starts.</p>
<p>Traditionally, these aliases would be created by the local AFS administrator by creating symbolic links in the &quot;root.afs&quot; volume. Such symlinks do not appear when Dynamic Root is enabled because, with Dynamic Root, the Cache Manager does not mount or look at the &quot;root.afs&quot; volume. This alias capability is a replacement that allows such short names to be created under client control.</p> <h2>CAUTIONS</h2>
<p>Aliases created with <b>fs newalias</b> are only temporary and will be lost when the AFS Cache Manager is restarted or the client machine is rebooted. In order to make the alias permanent, it must be put into the <i>CellAlias</i> file.</p>
<p>There is no way to remove an alias once created without restarting the AFS Cache Manager.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-alias</b> &lt;<i>alias name</i>&gt;</dt> 
<dd>This is the short name to which the user wants to map the real cell name.</dd> 
<dt><b>-name</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>This is the real cell name.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>This command has no output.</p> <h2>EXAMPLES</h2>
<p>There are two ways to call <b>fs newalias</b>:</p>

<pre>   % fs newalias openafs openafs.org
   % fs newalias -alias openafs -name openafs.org
</pre>
<p>Both of the above examples create an alias &quot;openafs&quot; for the cell &quot;openafs.org&quot;. Two links will be created in <i>/afs</i>:</p>

<pre>   /afs/openafs   -&gt;  /afs/openafs.org
   /afs/.openafs  -&gt;  /afs/.openafs.org
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the local superuser root.</p> <h2>SEE ALSO</h2>
<p><b>afsd</b>(8), <b>CellAlias</b>(5), <b>fs_listaliases</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007 Jason Edgecombe &lt;jason@rampaginggeek.com&gt;</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Jason Edgecombe for OpenAFS.</p>

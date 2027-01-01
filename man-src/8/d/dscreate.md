---
title: "dscreate(8)"
name: "dscreate"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dscreate/"
description: "dscreate"
---

<p>dscreate</p> <h2>SYNOPSIS</h2>
<pre><code>dscreate [-h] [-v] [-j] {from-file,interactive,create-template,ds-root} ...</code></pre><h2>POSITIONAL ARGUMENTS</h2>
<dl> 
<dt><b>dscreate</b> <i>from-file</i></dt> 
<dd>Create an instance of Directory Server from an inf answer file</dd> 
<dt><b>dscreate</b> <i>interactive</i></dt> 
<dd>Start interactive installer for Directory Server installation</dd> 
<dt><b>dscreate</b> <i>create-template</i></dt> 
<dd>Display an example inf answer file, or provide a file name to write it to disk.</dd> 
<dt><b>dscreate</b> <i>ds-root</i></dt> 
<dd>Prepare a root directory in which non root user can create, run and administer instances.  </dd>
</dl> <h2>COMMAND <i>'dscreate</i> <i>from-file'</i></h2>
<p>usage: dscreate from-file [-h] [-n] file</p>

<dl> 
<dt><b>file</b></dt> 
<dd>Inf file to use with prepared answers. You can generate an example of this with 'dscreate create-template'  </dd>
</dl> <h2>OPTIONS <i>'dscreate</i> <i>from-file'</i></h2>
<dl> 
<dt><b>-n</b>, <b>--dryrun</b></dt> 
<dd>Validate system and configurations only. Do not alter the system.  </dd>
</dl> <h2>COMMAND <i>'dscreate</i> <i>interactive'</i></h2>
<p>usage: dscreate interactive [-h]</p>
 <h2>COMMAND <i>'dscreate</i> <i>create-template'</i></h2>
<p>usage: dscreate create-template [-h] [--advanced] [template_file]</p>

<dl> 
<dt><b>template_file</b></dt> 
<dd>Write example template to this file  </dd>
</dl> <h2>OPTIONS <i>'dscreate</i> <i>create-template'</i></h2>
<dl> 
<dt><b>--advanced</b></dt> 
<dd>Add advanced options to the template - changing the advanced options may make your instance install fail  </dd>
</dl> <h2>COMMAND <i>'dscreate</i> <i>ds-root'</i></h2>
<p>usage: dscreate ds-root [-h] root_dir [bin_dir]</p>

<dl> 
<dt><b>root_dir</b></dt> 
<dd>A directory that will be used as virtual root.  </dd> 
<dt><b>bin_dir</b></dt> 
<dd>A directory in which administration wrappers are installed. (Should be in PATH)  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display verbose operation tracing during command execution  </dd> 
<dt><b>-j</b>, <b>--json</b></dt> 
<dd>Return the result as a json message  </dd>
</dl> <h2>COMMENTS</h2>
<p>Example of install by a non root user: <br/> PATH=$HOME/bin:$PATH # Should be in .profile <br/> dscreate ds-root $HOME/mydsroot $HOME/bin <br/> hash -d dscreate # bash command to insure new dscreate wrapper will be used <br/> dscreate interactive <br/> # Note: Make sure to use non priviledged port number (i.e &gt; 1000)</p>
 <h2>AUTHOR</h2>
<pre>&quot;Red Hat, Inc., and William Brown&quot; &lt;389-devel@lists.fedoraproject.org&gt;</pre>

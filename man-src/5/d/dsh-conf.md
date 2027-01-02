---
title: "dsh.conf(5)"
name: "dsh-conf"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dsh-conf/"
description: "dsh.conf – configuration file for distributed shell, or dancer's shell"
---

<p>dsh.conf – configuration file for distributed shell, or dancer's shell</p> <h2>DESCRIPTION</h2>
<p><b>/etc/dsh/dsh.conf</b> contains default values used in the <b>dsh</b> program invocation.</p>
<p>An entry in <b>dsh.conf</b> comes in the following format:</p>
<p><b>option</b><i>=</i><b>value</b></p>
<p>where value is &quot;1&quot; or &quot;0&quot; when it requires boolean value. 0 means NO, and 1 means YES.</p>
 <h2>FORMAT</h2>
<dl> 
<dt><b>remoteshell=</b><i>rsh</i></dt> 
<dd> <p>Specify <i>rsh</i> as remote shell</p>  </dd> 
<dt><b>remoteshellopt=</b><i>rsh-opt</i></dt> 
<dd>Specify <i>rsh-opt</i> as an extra option for the invoked remote shell.  </dd> 
<dt><b>forklimit=</b><i>fork limit</i></dt> 
<dd>Specify the number of parallel connection to create at the same time.  </dd> 
<dt><b>waitshell=</b><i>1</i></dt> 
<dd>Specify 1 to to make the shell wait for each individual invocation. See <b>-c</b> and <b>-w</b> option for <b>dsh(</b><i>1</i><b>)</b>  </dd> 
<dt><b>showmachinenames=</b><i>1</i></dt> 
<dd> <p>Show machine names in front of each output. See <b>-M</b> option for <b>dsh(</b><i>1</i><b>)</b></p>  </dd> 
<dt><b>verbose=</b><i>1</i></dt> 
<dd>Give verbose output.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/dsh/dsh.conf</b></dt> 
<dd>Configuration for dsh  </dd>
</dl> <h2>AUTHOR</h2>
<p>dsh was written by Junichi Uekawa &lt;dancer@debian.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b>dsh (</b><i>1</i><b>)</b></p>

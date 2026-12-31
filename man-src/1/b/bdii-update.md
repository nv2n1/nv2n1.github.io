---

title: "bdii-update(1)"
name: "bdii-update"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bdii-update/"
description: "bdii-update – the bdii update process"
---

<p>bdii-update – the bdii update process</p> <h2>SYNOPSIS</h2>
<pre><code>bdii-update [-d ] -c config-file</code></pre><h2>DESCRIPTION</h2>
<p>The <b>bdii-update</b> process obtains the LDIF by reading files found the <b>ldif</b> directory, running providers found in the <b>provider</b> directory and running plugins found in the <b>plugin</b> <br/> directory. The difference between providers and plugins is that providers return complete entries and plugins provide modifications to existing entries. The process can be run either as a daemon that periodically synchronizes an LDAP database or as a command that will print the result to stdout.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-d</dt> 
<dd>Run as a daemon process.</dd> 
<dt>-c config</dt> 
<dd>The configuration to use.</dd>
</dl> <h2>FILES</h2>
<p><i>/etc/bdii.conf</i></p>
<p>The default configuration file.</p> <h2>AUTHOR</h2>
<p>Laurence Field &lt;Laurence.Field at cern dot ch&gt;</p>

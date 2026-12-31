---

title: "openipmish(1)"
name: "openipmish"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openipmish/"
description: "openipmish – Shell interface to an IPMI system"
---

<p>openipmish – Shell interface to an IPMI system</p>
 <h2>SYNOPSIS</h2>
<pre><code>openipmish [option]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>openipmish</b> is a command interpreter that gives the full power of the OpenIPMI library to a user-level command language. It is designed so it can easily be driven with a scripting language like TCL, it has well-formed output.</p>
<p><b>openipmish</b> starts up with no connections or anything of that nature. You must enter commands to make connections to domains.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--dmsg</b></dt> 
<dd>Turn on message debugging, this will dump all messages to debug log output.</dd> 
<dt><b>--drawmsg</b></dt> 
<dd>Turn on raw message debugging, this will dump all low-level messages to debug log output. This differes from normal message debugging in that all protocol messages are also dumped, not just IPMI messages.</dd> 
<dt><b>--dmem</b></dt> 
<dd>Turn on memory debugging, this will cause memory allocation and deallocations to be checked. When the program terminates, it will dump all memory that was not properly freed (leaked).</dd> 
<dt><b>--dlock</b></dt> 
<dd>Turn on lock debugging, this will check lock operations to make sure that locks are help in all the proper places and make sure that locks are properly nested.</dd> 
<dt><b>--snmp</b></dt> 
<dd>Enable the SNMP trap handler. <b>openipmish</b> must be compiled with SNMP code enabled for this option to be available.</dd> 
<dt><b>--help</b></dt> 
<dd>Help output  </dd>
</dl> <h2>COMMANDS</h2>
<p><b>openipmish</b> follows the standard command syntax defined in <b><a href="/docs/linux/man/7-ipmi_cmdlang/">ipmi_cmdlang</a></b>(7). See that for the details on most commands. The IPMI manual that comes with OpenIPMI will also be quite handy.</p>
<p><b>openipmish</b> defines some commands that are not in the standard command language. These are:</p>

<dl> 
<dt><b>read</b></dt> 
<dd>Read and execute commands from the given file.  </dd> 
<dt><b>exit</b></dt> 
<dd>Quit  </dd> 
<dt><b>redisp_cmd on</b>|<b>off</b></dt> 
<dd>Normally, openipmish redisplays the command line when an event comes in. This is nice for interactive use, but bad for scripting. This lets you turn that function on and off.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-ipmi_cmdlang/">ipmi_cmdlang</a></b>(7), <b><a href="/docs/linux/man/1-ipmi_ui/">ipmi_ui</a></b>(1)</p>
 <h2>KNOWN PROBLEMS</h2>
<p>None</p>
 <h2>AUTHOR</h2>
<p>Corey Minyard &lt;cminyard@mvista.com&gt;</p>

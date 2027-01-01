---
title: "rpdcp(1)"
name: "rpdcp"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rpdcp/"
description: "pdcp – copy files to groups of hosts in parallel rpdcp – (reverse pdcp) copy files from a group of hosts in parallel"
---

<p>pdcp – copy files to groups of hosts in parallel <br/> rpdcp - (reverse pdcp) copy files from a group of hosts in parallel</p>
 <h2>SYNOPSIS</h2>
<pre><code>pdcp [options]... src [src2...] dest
rpdcp [options]... src [src2...] dir</code></pre><h2>DESCRIPTION</h2>
<p><b>pdcp</b> is a variant of the <a href="/docs/linux/man/1-rcp/">rcp</a>(1) command. Unlike <a href="/docs/linux/man/1-rcp/">rcp</a>(1), which copies files to a single remote host, <b>pdcp</b> can copy files to multiple remote hosts in parallel. However, <b>pdcp</b> does not recognize files in the format ``rname@rhost:path,'' therefore all source files must be on the local host machine. Destination nodes must be listed on the <b>pdcp</b> command line using a suitable target nodelist option (See the <i>OPTIONS</i> section below). Each destination node listed must have <b>pdcp</b> installed for the copy to succeed.</p>
<p>When <b>pdcp</b> receives SIGINT (ctrl-C), it lists the status of current threads. A second SIGINT within one second terminates the program. Pending threads may be canceled by issuing ctrl-Z within one second of ctrl-C. Pending threads are those that have not yet been initiated, or are still in the process of connecting to the remote host.</p>
<p>Like <a href="/docs/linux/man/1-pdsh/">pdsh</a>(1), the functionality of <b>pdcp</b> may be supplemented by dynamically loadable modules. In <b>pdcp</b>, the modules may provide a new connect protocol (replacing the standard <a href="/docs/linux/man/1-rsh/">rsh</a>(1) protocol), filtering options (e.g. excluding hosts that are down), and/or host selection options (e.g. <i>-a</i> selects all nodes from a local config file). By default, <b>pdcp</b> requires at least one &quot;rcmd&quot; module to be loaded (to provide the channel for remote copy).</p>
 <h2>REVERSE PDCP</h2>
<p><b>rpdcp</b> performs a reverse parallel copy. Rather than copying files to remote hosts, files are retrieved from remote hosts and stored locally. All directories or files retrieved will be stored with their remote hostname appended to the filename. The destination file must be a directory when this option is used.</p>
<p>In other respects, <b>rpdcp</b> is exactly like <b>pdcp</b>, and further statements regarding <b>pdcp</b> in this manual also apply to <b>rpdcp</b>.</p>
 <h2>RCMD MODULES</h2>
<p>The method by which <b>pdcp</b> connects to remote hosts may be selected at runtime using the <i>-R</i> option (See <i>OPTIONS</i> below). This functionality is ultimately implemented via dynamically loadable modules, and so the list of available options may be different from installation to installation. A list of currently available rcmd modules is printed when using any of the <i>-h</i>, <i>-V</i>, or <i>-L</i> options. The default rcmd module will also be displayed with the <i>-h</i> and <i>-V</i> options.</p>
<p>A list of <i>rcmd</i> modules currently distributed with <b>pdcp</b> follows.</p>
<dl> 
<dt>rsh</dt> 
<dd>Uses an internal, thread-safe implementation of BSD <a href="/docs/linux/man/3-rcmd/">rcmd</a>(3) to run commands using the standard <a href="/docs/linux/man/1-rsh/">rsh</a>(1) protocol.</dd> 
<dt>ssh</dt> 
<dd>Uses a variant of <a href="/docs/linux/man/3-popen/">popen</a>(3) to run multiple copies of the <a href="/docs/linux/man/1-ssh/">ssh</a>(1) command.</dd> 
<dt>mrsh</dt> 
<dd>This module uses the mrsh(1) protocol to execute jobs on remote hosts. The mrsh protocol uses a credential based authentication, forgoing the need to allocate reserved ports. In other aspects, it acts just like rsh.</dd> 
<dt>krb4</dt> 
<dd>The krb4 module allows users to execute remote commands after authenticating with kerberos. Of course, the remote rshd daemons must be kerberized.</dd> 
<dt>xcpu</dt> 
<dd>The xcpu module uses the xcpu service to execute remote commands.  </dd>
</dl> <h2>OPTIONS</h2>
<p>The list of available <b>pdcp</b> options is determined at runtime by supplementing the list of standard <b>pdcp</b> options with any options provided by loaded <i>rcmd</i> and <i>misc</i> modules. In some cases, options provided by modules may conflict with each other. In these cases, the modules are incompatible and the first module loaded wins.</p>
 <h2>Standard target nodelist options</h2>
<dl> 
<dt><b>-w</b> <i>TARGETS,...</i></dt> 
<dd>Target and or filter the specified list of hosts. Do not use with any other node selection options (e.g. <i>-a</i>, <i>-g</i>, if they are available). No spaces are allowed in the comma-separated list. Arguments in the <i>TARGETS</i> list may include normal host names, a range of hosts in hostlist format (See <b>HOSTLIST EXPRESSIONS</b>), or a single `-' character to read the list of hosts on stdin. <p>If a host or hostlist is preceded by a `-' character, this causes those hosts to be explicitly excluded. If the argument is preceded by a single `^' character, it is taken to be the path to file containing a list of hosts, one per line. If the item begins with a `/' character, it is taken as a regular expression on which to filter the list of hosts (a regex argument may also be optionally trailed by another '/', e.g. /node.*/). A regex or file name argument may also be preceeded by a minus `-' to exclude instead of include thoses hosts.</p> <p>A list of hosts may also be preceded by &quot;user@&quot; to specify a remote username other than the default, or &quot;rcmd_type:&quot; to specify an alternate rcmd connection type for these hosts. When used together, the rcmd type must be specified first, e.g. &quot;ssh:user1@host0&quot; would use ssh to connect to host0 as user &quot;user1.&quot;</p>   </dd> 
<dt><i><b>-x</b> <i>host,host,...</i></i></dt> 
<dd>Exclude the specified hosts. May be specified in conjunction with other target node list options such as <i>-a</i> and <i>-g</i> (when available). Hostlists may also be specified to the <i>-x</i> option (see the <b>HOSTLIST EXPRESSIONS</b> section below). Arguments to <i>-x</i> may also be preceeded by the filename (`^') and regex ('/') characters as described above, in which case the resulting hosts are excluded as if they had been given to <b>-w</b> and preceeded with the minus `-' character.   </dd>
</dl> <h2>Standard pdcp options</h2>
<dl> 
<dt><i>-h</i></dt> 
<dd>Output usage menu and quit. A list of available rcmd modules will be printed at the end of the usage message.</dd> 
<dt><i>-q</i></dt> 
<dd>List option values and the target nodelist and exit without action.</dd> 
<dt><i>-b</i></dt> 
<dd>Disable ctrl-C status feature so that a single ctrl-C kills parallel copy. (Batch Mode)</dd> 
<dt><i>-r</i></dt> 
<dd>Copy directories recursively.</dd> 
<dt><i>-p</i></dt> 
<dd>Preserve modification time and modes.</dd> 
<dt><i>-e PATH</i></dt> 
<dd>Explicitly specify path to remote <b>pdcp</b> binary instead of using the locally executed path. Can also be set via the environment variable PDSH_REMOTE_PDCP_PATH.</dd> 
<dt><i>-l user</i></dt> 
<dd>This option may be used to copy files as another user, subject to authorization. For BSD rcmd, this means the invoking user and system must be listed in the user´s .rhosts file (even for root).</dd> 
<dt><i>-t seconds</i></dt> 
<dd>Set the connect timeout. Default is 10 seconds.</dd> 
<dt><i>-f number</i></dt> 
<dd>Set the maximum number of simultaneous remote copies to <i>number</i>. The default is 32.</dd> 
<dt><i>-R name</i></dt> 
<dd>Set rcmd module to <i>name</i>. This option may also be set via the PDSH_RCMD_TYPE environment variable. A list of available rcmd modules may be obtained via either the <i>-h</i> or <i>-L</i> options.</dd> 
<dt><i>-M name,...</i></dt> 
<dd>When multiple <b>misc</b> modules provide the same options to <b>pdsh</b>, the first module initialized &quot;wins&quot; and subsequent modules are not loaded. The <i>-M</i> option allows a list of modules to be specified that will be force-initialized before all others, in-effect ensuring that they load without conflict (unless they conflict with eachother). This option may also be set via the PDSH_MISC_MODULES environment variable.</dd> 
<dt><i>-L</i></dt> 
<dd>List info on all loaded <b>pdcp</b> modules and quit.</dd> 
<dt><i>-d</i></dt> 
<dd>Include more complete thread status when SIGINT is received, and display connect and command time statistics on stderr when done. Also, display any module loading errors on stderr, include option conflicts.</dd> 
<dt><i>-V</i></dt> 
<dd>Output <b>pdcp</b> version information, along with list of currently loaded modules, and exit.   </dd>
</dl> <h2>HOSTLIST EXPRESSIONS</h2>
<p>As noted in sections above, <b>pdcp</b> accepts ranges of hostnames in the general form: prefix[n-m,l-k,...], where n &lt; m and l &lt; k, etc., as an alternative to explicit lists of hosts. This form should not be confused with regular expression character classes (also denoted by ``[]''). For example, foo[19] does not represent foo1 or foo9, but rather represents a degenerate range: foo19.</p>
<p>This range syntax is meant only as a convenience on clusters with a prefixNN naming convention and specification of ranges should not be considered necessary -- the list foo1,foo9 could be specified as such, or by the range foo[1,9].</p>
<p>Some examples of range usage follow:</p>

<pre>Copy /etc/hosts to foo01,foo02,...,foo05
    pdcp -w foo[01-05] /etc/hosts /etc
Copy /etc/hosts to foo7,foo9,foo10
    pdcp -w foo[7,9-10] /etc/hosts /etc
Copy /etc/hosts to foo0,foo4,foo5
    pdcp -w foo[0-5] -x foo[1-3] /etc/hosts /etc
</pre>
<p>As a reminder to the reader, some shells will interpret brackets ('[' and ']') for pattern matching. Depending on your shell, it may be necessary to enclose ranged lists within quotes. For example, in tcsh, the first example above should be executed as:</p>
<p> <br/> pdcp -w &quot;foo[01-05]&quot; /etc/hosts /etc</p>
 <h2>ORIGIN</h2>
<p>Pdsh/pdcp was originally a rewrite of IBM dsh(1) by Jim Garlick &lt;garlick@llnl.gov&gt; on LLNL's ASCI Blue-Pacific IBM SP system. It is now also used on Linux clusters at LLNL.</p>
 <h2>LIMITATIONS</h2>
<p>When using <b>ssh</b> for remote execution, stderr of ssh to be folded in with that of the remote command. When invoked by pdcp, it is not possible for ssh to prompt for confirmation if a host key changes, prompt for passwords if RSA keys are not configured properly, etc.. Finally, the connect timeout is only adjustable with ssh when the underlying ssh implementation supports it, and pdsh has been built to use the correct option.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-pdsh/">pdsh</a>(1)</p>

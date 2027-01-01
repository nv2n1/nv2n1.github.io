---
title: "targetclid(8)"
name: "targetclid"
section: "8"
letter: "t"
url: "/docs/linux/man/8-targetclid/"
description: "targetclid – daemon component for targetcli"
---

<p><b>targetclid</b> - daemon component for targetcli</p> <h2>DESCRIPTION</h2>
<p><b>targetclid</b> is the daemon component of targetcli, which will help retain state of various configfs object in memory, hence any new request/command can directly use the in memory objects instead of reconstructing them by parsing through the entire configfs files again and again for each and every single command. This will greatly improve the overall execution time taken by targetcli commands at scale.</p>
 <h2>USAGE</h2>
<p><b>targetclid [cmd]</b> <br/> <b>--help</b> for additional usage information. <br/> <b>--version</b> for version information.</p> <h2>QUICKSTART &amp; EXAMPLES</h2>
<dl> 
<dt>To start using the daemon, one need to enable targetclid socket,</dt> 
<dd>$ systemctl enable targetclid.socket</dd> 
<dt>If you would like to use the daemonized approach as default method then,</dt> 
<dd>$ targetcli set global auto_use_daemon=true <br/> $ targetcli ls</dd> 
<dt>You can use interactive mode,</dt> 
<dd>$ targetcli &lt;hit-enter&gt; <br/> targetcli shell version 2.1.51 <br/> Entering targetcli interactive mode for daemonized approach. <br/> Type 'exit' to quit. <br/> /&gt; pwd <br/> / <br/> /&gt; cd /iscsi <br/> /&gt; pwd <br/> /iscsi <br/> /&gt; exit</dd> 
<dt>You can also use batch mode for sending multiple commands in one go,</dt> 
<dd>$ targetcli set global daemon_use_batch_mode=true <br/> Parameter daemon_use_batch_mode is now 'true'. <br/> $ targetcli &lt;hit-enter&gt; <br/> targetcli shell version 2.1.51 <br/> Entering targetcli batch mode for daemonized approach. <br/> Enter multiple commands separated by newline and type 'exit' to run them all in one go. <br/> /&gt; ls <br/> /&gt; pwd <br/> /&gt; get global loglevel_file <br/> /&gt; exit</dd> 
<dt>You can set preference to stop using daemonized mode even when the daemon is not running,</dt> 
<dd>$ targetcli --disable-daemon</dd>
</dl> <h2>FILES</h2>
<p><b>/etc/target/saveconfig.json</b> <br/> <b>/etc/target/backup/*</b> <br/> <b>/var/run/targetclid.sock</b> <br/> <b>/var/run/targetclid.pid</b></p> <h2>ENVIRONMENT</h2> <h3>TARGETCLI_HOME</h3>
<p>If set, this variable points to a directory that should be used instead of ~/.targetcli</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-targetcli/">targetcli</a></b>(8), <b><a href="/docs/linux/man/8-targetctl/">targetctl</a></b>(8), <b>tcmu-runner</b>(8)</p> <h2>AUTHOR</h2>
<p>Written by Prasanna Kumar Kalever &lt;prasanna.kalever@redhat.com&gt; <br/> Man page written by Prasanna Kumar Kalever &lt;prasanna.kalever@redhat.com&gt;</p> <h2>REPORTING BUGS</h2>
<p>Report bugs via &lt;targetcli-fb-devel@lists.fedorahosted.org&gt; <br/> or &lt;https://github.com/open-iscsi/targetcli-fb/issues&gt;</p>

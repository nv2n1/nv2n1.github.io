---
title: "softflowctl(8)"
name: "softflowctl"
section: "8"
letter: "s"
url: "/docs/linux/man/8-softflowctl/"
description: "softflowctl – Remote control program for softflowd"
---

<p><code>softflowctl</code> – Remote control program for softflowd</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>softflowctl</code></td> <td>[<code>-h</code>] [<code>-c</code> <var>ctl_sock</var>] <var>command</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>softflowctl</code> is a remote control program used to control a running softflowd(8) daemon.</p>
<p>The command line options are as follows:</p>
<dl> 
<dt><code>-c</code> <var>ctlsock</var></dt> 
<dd>Specify an alternate location for the remote control socket. Default is /var/run/softflowd.ctl</dd> 
<dt><code>-h</code></dt> 
<dd>Display command line usage information.</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt>shutdown</dt> 
<dd>Ask softflowd(8) to gracefully exit. This is equivalent to sending it a <code>SIGTERM</code> or <code>SIGINT</code>.</dd> 
<dt>exit</dt> 
<dd>Ask softflowd(8) to immediately exit. No flow expiry processing or data export is performed.</dd> 
<dt>expire-all</dt> 
<dd>Immediately expire all tracked flows.</dd> 
<dt>delete-all</dt> 
<dd>Immediately delete all tracked flows. No flow expiry processing or data export is performed.</dd> 
<dt>statistics</dt> 
<dd>Return statistics collected by softflowd(8) on expired flows.</dd> 
<dt>debug+</dt> 
<dd>Increase the debugging level of softflowd(8)</dd> 
<dt>debug-</dt> 
<dd>Decrease the debugging level.</dd> 
<dt>stop-gather</dt> 
<dd>Stops network data collection by softflowd(8).</dd> 
<dt>start-gather</dt> 
<dd>Resumes network data collection.</dd> 
<dt>dump-flows</dt> 
<dd>Return information on all tracked flows.</dd> 
<dt>timeouts</dt> 
<dd>Print information on flow timeout parameters.</dd> 
<dt>send-template</dt> 
<dd>Resend a NetFlow v.9 template record before the next flow export. Has no effect for other flow export versions.</dd>
</dl> <h2>BUGS</h2>
<p>All times are unconditionally displayed in UTC, regardless of the system timezone. Please report bugs in softflowctl to https://github.com/irino/softflowd/issues</p> <h2>AUTHORS</h2>
<p>Damien Miller ⟨djm@mindrot.org⟩ <br/> Hitoshi Irino (current maintainer) ⟨irino@sfc.wide.ad.jp⟩</p> <h2>SEE ALSO</h2>
<p>softflowd(8)</p>

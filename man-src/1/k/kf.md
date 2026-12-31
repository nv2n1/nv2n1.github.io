---

title: "kf(1)"
name: "kf"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kf/"
description: "kf – securely forward tickets"
---

<p><code>kf</code> – securely forward tickets</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>kf</code></td> <td>[<code>-p</code> <var>port</var> | <code>--port</code>=<var>port</var>] [<code>-l</code> <var>login</var> | <code>--login</code>=<var>login</var>] [<code>-c</code> <var>ccache</var> | <code>--ccache</code>=<var>ccache</var>] [<code>-F</code> | <code>--forwardable</code>] [<code>-G</code> | <code>--no-forwardable</code>] [<code>-h</code> | <code>--help</code>] [<code>--version</code>] <var>host ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>kf</code> program forwards tickets to a remote host through an authenticated and encrypted stream. Options supported are:</p>
<dl> 
<dt><code>-p</code> <var>port</var>, <code>--port</code>=<var>port</var></dt> 
<dd>port to connect to</dd> 
<dt><code>-l</code> <var>login</var>, <code>--login</code>=<var>login</var></dt> 
<dd>remote login name</dd> 
<dt><code>-c</code> <var>ccache</var>, <code>--ccache</code>=<var>ccache</var></dt> 
<dd>remote cred cache</dd> 
<dt><code>-F</code>, <code>--forwardable</code></dt> 
<dd>forward forwardable credentials</dd> 
<dt><code>-G</code>, <code>--no-forwardable</code></dt> 
<dd>do not forward forwardable credentials</dd> 
<dt><code>-h</code>, <code>--help</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>--version</code></dt> <dd style="width: auto;"> </dd>
</dl>
<p><code>kf</code> is useful when you do not want to enter your password on a remote host but want to have your tickets one for example AFS.</p>
<p>In order for <code>kf</code> to work you will need to acquire your initial ticket with forwardable flag, i.e. <code>kinit</code> <code>--forwardable</code>.</p>
<p><code>telnet</code> is able to forward tickets by itself.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-kinit/">kinit</a>(1), <a href="/docs/linux/man/1-telnet/">telnet</a>(1), <a href="/docs/linux/man/8-kfd/">kfd</a>(8)</p>

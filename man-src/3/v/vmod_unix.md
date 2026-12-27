---
title: "vmod_unix(3)"
name: "vmod_unix"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vmod_unix/"
description: "vmod_unix – Utilities for Unix domain sockets"
---

<p>vmod_unix - Utilities for Unix domain sockets</p> <h2>SYNOPSIS</h2>
<pre><code>import unix [as name] [from "path"]
STRING user()
STRING group()
INT uid()
INT gid()</code></pre><h2>DESCRIPTION</h2>
<p>This VMOD provides information about the credentials of the peer process (user and group of the process owner) that is connected to a Varnish listener via a Unix domain socket, if the platform supports it.</p>
<p>Examples:</p> 
<pre>import unix;
sub vcl_recv {
      # Return &quot;403 Forbidden&quot; if the connected peer is
      # not running as the user &quot;trusteduser&quot;.
      if (unix.user() != &quot;trusteduser&quot;) {
              return( synth(403) );
      }
      # Require the connected peer to run in the group
      # &quot;trustedgroup&quot;.
      if (unix.group() != &quot;trustedgroup&quot;) {
              return( synth(403) );
      }
      # Require the connected peer to run under a specific numeric
      # user id.
      if (unix.uid() != 4711) {
              return( synth(403) );
      }
      # Require the connected peer to run under a numeric group id.
      if (unix.gid() != 815) {
              return( synth(403) );
      }
}
</pre>
<p>Obtaining the peer credentials is possible on a platform that supports one of the following:</p> <ul> <li><i><a href="/docs/linux/man/3-getpeereid/">getpeereid</a>(3)</i> (such as FreeBSD and other BSD-derived systems)</li> <li>the socket option <b>SO_PEERCRED</b> for <i><a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2)</i> (Linux)</li> <li><i>getpeerucred(3C)</i> (SunOS and descendants)</li>
</ul><p>On SunOS and friends, the <b>PRIV_PROC_INFO</b> privilege set is added to the Varnish child process while the VMOD is loaded, see <i>setppriv(2)</i>.</p>
<p>On most platforms, the value returned is the effective user or group that was valid when the peer process initiated the connection.</p> <h3>STRING user()</h3>
<p>Return the user name of the peer process owner.</p>
<p>Restricted to: <b>client</b>, <b>backend</b>.</p> <h3>STRING group()</h3>
<p>Return the group name of the peer process owner.</p>
<p>Restricted to: <b>client</b>, <b>backend</b>.</p> <h3>INT uid()</h3>
<p>Return the numeric user id of the peer process owner.</p>
<p>Restricted to: <b>client</b>, <b>backend</b>.</p> <h3>INT gid()</h3>
<p>Return the numeric group id of the peer process owner.</p>
<p>Restricted to: <b>client</b>, <b>backend</b>.</p> <h2>ERRORS</h2>
<p>All functions in this VMOD are subject to the following constraints:</p> <ul> <li>None of them may be called in <b>vcl_init{}</b> or <b>vcl_fini{}</b>. If one of them is called in <b>vcl_init{}</b>, then the VCL program will fail to load, with an error message from the VMOD.</li> <li>If called on a platform that is not supported, then VCL failure is invoked. An error message is written to the log (with the <b>VCL_Error</b> tag), and for all VCL subroutines except for <b>vcl_synth{}</b>, control is directed immediately to <b>vcl_synth{}</b>, with the response status set to 503 and the reason string set to &quot;VCL failed&quot;. <p>If the failure occurs during <b>vcl_synth{}</b>, then <b>vcl_synth{}</b> is aborted, and the response line &quot;503 VCL failed&quot; is sent.</p> </li> <li>If the current listener is not a Unix domain socket, or if the attempt to read credentials fails, then a <b>VCL_Error</b> message is written to the log. The STRING functions (unix.user() and unix.group()) return <b>NULL</b>, while the INT functions (unix.uid() and unix.gid()) return -1.</li>
</ul><h2>SEE ALSO</h2> <ul> <li><i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i></li> <li><i><a href="/docs/linux/man/7-vcl/">vcl</a>(7)</i></li> <li><i><a href="/docs/linux/man/3-getpeereid/">getpeereid</a>(3)</i></li> <li><i><a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2)</i></li> <li><i>getpeerucred(3C)</i></li> <li><i>setppriv(2)</i></li>
</ul><h2>COPYRIGHT</h2> 
<pre>This document is licensed under the same conditions as Varnish itself.
See LICENSE for details.
SPDX-License-Identifier: BSD-2-Clause
Authors: Geoffrey Simmons &lt;geoffrey.simmons@uplex.de&gt;
</pre>

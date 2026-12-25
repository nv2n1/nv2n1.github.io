---
title: "X11::Protocol::Ext::DPMS(3)"
name: "x11-protocol-ext-dpms"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-protocol-ext-dpms/"
description: "X11::Protocol::Ext::DPMS – Perl module for the X11 Protocol DPMS Extension"
---

<p>X11::Protocol::Ext::DPMS – Perl module for the X11 Protocol DPMS Extension</p> <h2>SYNOPSIS</h2>
<pre><code>  use X11::Protocol;
  $x = X11::Protocol-&gt;new();
  $x-&gt;init_extension('DPMS');</code></pre><h2>DESCRIPTION</h2>
<p>This module is used to control the DPMS features of compliant monitors.</p> <h2>SYMBOLIC CONSTANTS</h2>
<p>This extension adds the constant type DPMSPowerLevels, with values as defined in the standard.</p> <h2>REQUESTS</h2>
<p>This extension adds several requests, called as shown below:</p>

<pre>  $x-&gt;DPMSGetVersion =&gt; ($major, $minor)
  $x-&gt;DPMSCapable =&gt; ($capable)
  $x-&gt;DPMSGetTimeouts =&gt; ($standby_timeout, $suspend_timeout, $off_timeout)
  $x-&gt;DPMSSetTimeouts($standby_timeout, $suspend_timeout, $off_timeout) =&gt; ()
  $x-&gt;DPMSEnable =&gt; ()
  $x-&gt;DPMSDisable =&gt; ()
  $x-&gt;DPMSForceLevel($power_level) =&gt; ()
  $x-&gt;DPMSInfo =&gt; ($power_level,$state)
</pre> <h2>AUTHOR</h2>
<p>Jay Kominek &lt;jay.kominek@colorado.edu&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), X11::Protocol, <i>X Display Power Management Signaling (DPMS) Extension (X Consortium Standard)</i></p>

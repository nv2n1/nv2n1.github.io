---
title: "xpachanges(7)"
name: "xpachanges"
section: "7"
letter: "x"
url: "/docs/linux/man/7-xpachanges/"
description: "XPAChanges – Changes For Users from XPA 1.0 and 2.0"
---

<p>XPAChanges – Changes For Users from XPA 1.0 and 2.0</p> <h2>SYNOPSIS</h2>
<pre><code>This document describes changes that will affect users who migrate from XPA 1.0 to XPA 2.0.</code></pre><h2>DESCRIPTION</h2>
<p>There have been a few changes that affect users who upgrade XPA from version 1.0 to version 2.0. These changes are detailed below.</p>
<ul> <li>XPA commands no longer have a resolver routine (this is open to negotiations, but we decided the idea was dumb). For the SAOtng program, this means that you must explicitly specify the access point, i.e.,:  <pre>  cat foo.fits | xpaset SAOtng fits
    </pre> <p>instead of:</p>  <pre>  cat foo.fits | xpaset SAOtng
    </pre> </li> <li>By default, xpaset, xpaget, etc. now wait for the server callback to complete; i.e., the old -W is implied (and the switch is ignored). This allows support for better error handling. If you want xpaset, etc. to return before the callback is complete, use -n switch:  <pre>  echo &quot;file foo.fits&quot; | xpaset -n SAOtng
    </pre> </li> <li>The old -w switch in xpaset and xpaget is no longer necessary (and is ignored), since you can have more than one process communicating with an xpa access point at one time.</li> <li>The new -p switch on xpaset means you need not read from stdout:  <pre>  xpaset -p SAOtng colormap I8
    </pre> <p>will send the paramlist to the SAOtng callback without reading from stdin.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>See xpa(n) for a list of XPA help pages</p>

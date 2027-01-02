---
title: "verify-proxy-tool(1)"
name: "verify-proxy-tool"
section: "1"
letter: "v"
url: "/docs/linux/man/1-verify-proxy-tool/"
description: "verify-proxy-tool – tool to verify a certificate chain including proxies"
---

<p>verify-proxy-tool – tool to verify a certificate chain including proxies</p>
 <h2>SYNOPSIS</h2>
<pre><code>verify-proxy-tool [-h|--help] [-d|--debug] [-q|--quiet] [-t|--atnotbefore] [proxy]</code></pre><h2>DESCRIPTION</h2>
<p>This tool does a full chain check of a proxy, following the same logic as the <b>lcmaps_verify_proxy.mod</b> LCMAPS plugin. See for details the corresponding man page.</p>
<p>When no proxy filename is specified as last argument, the default proxy filename for the user is used, i.e. /tmp/x509up_u&lt;UID&gt;.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d,<b> --debug</b></b></dt> 
<dd>Show (debug) output, repeat this option to get more debugging output.</dd> 
<dt><b>-q,<b> --quiet</b></b></dt> 
<dd>Show less output, only printing errors, not warnings.</dd> 
<dt><b>-h,<b> --help</b></b></dt> 
<dd>Show short helptext</dd> 
<dt><b>-t,<b> --atnotbefore</b></b></dt> 
<dd>Verify the proxy chain at (5 minutes after) the 'notBefore' time of the leaf proxy instead of at the current time.  </dd>
</dl> <h2>RETURN VALUES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>verification and program succeeded</dd> 
<dt><b>1</b></dt> 
<dd>non-verification error, e.g. setup of parameters failed.</dd> 
<dt><b>2</b></dt> 
<dd>verification error, i.e. proxy is invalid.  </dd>
</dl> <h2>BUGS</h2>
<p>Please report any errors to the Nikhef Grid Middleware Security Team &lt;grid-mw-security-support@nikhef.nl&gt;.</p>
 <h2>SEE ALSO</h2>
<p><b>lcmaps_verify_proxy.mod</b>(8).</p>
 <h2>AUTHORS</h2>
<p>LCMAPS and the LCMAPS plug-ins were written by the Grid Middleware Security Team &lt;grid-mw-security@nikhef.nl&gt;.</p>

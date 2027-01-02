---
title: "opendkim-testmsg(8)"
name: "opendkim-testmsg"
section: "8"
letter: "o"
url: "/docs/linux/man/8-opendkim-testmsg/"
description: "opendkim-testmsg – DKIM message tst"
---

<p><b>opendkim-testmsg</b> - DKIM message tst</p> <h2>SYNOPSIS</h2>
<pre><code>opendkim-testmsg [-C] [-d domain] [-K] [-k keypath] [-s selector] [-t path]</code></pre><h2>DESCRIPTION</h2>
<p><b>opendkim-testmsg</b> signs or verifies an input message. This is similar to the test mode for <i>opendkim(8)</i> except that it does not use the same configuration system or milter interface. Rather, it is a direct access to the DKIM library with those functions &quot;out of the way&quot;.</p>
<p>The message is read from standard input. In signing mode, the complete signed message will then be written to standard output. When verifying, there will be no output unless an error occurred.</p>
<p>To sign a message, the -d, -k and -s settings in the SYNOPSIS above must be provided. If all of them are absent, the input message will be verified. If some but not all are present, an error is returned.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-C</i></dt> 
<dd>If specified, the signature header field generated in signing mode will be line-terminated with carriage-return line-feed, instead of just line-feed.</dd> 
<dt><i>-d domain</i></dt> 
<dd>Names the domain in which signing is to be done. More specifically, names the domain in which the public key matching the provided private key would be found in a live test.</dd> 
<dt><i>-K</i></dt> 
<dd>Arranges to keep temporary files generated during message canonicalization for debugging purposes.</dd> 
<dt><i>-k keypath</i></dt> 
<dd>Specifies the path to the private key file which should be used to sign the input message.</dd> 
<dt><i>-s selector</i></dt> 
<dd>Names the selector within the specified domain that should be included in the signature.</dd> 
<dt><i>-t path</i></dt> 
<dd>Specifies the directory in which temporary files are to be created. The default is <i>/tmp.</i></dd>
</dl> <h2>VERSION</h2>
<p>This man page covers the version of <i>opendkim-testmsg</i> that shipped with version 2.11.0 of <i>OpenDKIM.</i></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011-2013, The Trusted Domain Project. All rights reserved.</p> <h2>SEE ALSO</h2>
<p><i>opendkim(8)</i></p>
<p>RFC6376 - DomainKeys Identified Mail</p>

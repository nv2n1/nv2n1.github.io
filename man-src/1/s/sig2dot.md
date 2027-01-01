---
title: "sig2dot(1)"
name: "sig2dot"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sig2dot/"
description: "sig2dot – creates a .dot file from a GPG signature listing"
---

<p>sig2dot – creates a .dot file from a GPG signature listing</p> <h2>SYNOPSIS</h2>
<pre><code>sig2dot [OPTIONS] &lt; input-file &gt; output-file</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>sig2dot</b> command. Sig2dot parses the output of &quot;gpg --list-sigs&quot; and produces a .dot file that can be used as input to a graphing program.</p> <h2>OPTIONS</h2>
<p><i>sig2dot</i> accepts the following options:</p>
<dl> 
<dt><b>-b</b></dt> 
<dd>Black and white / do not colorize.</dd> 
<dt><b>-d &lt;date&gt;</b></dt> 
<dd>Render graph as it appeared on &lt;date&gt; (ignores more recent signatures). Date must be in the format &quot;YYYY-MM-DD&quot;. Will also ignore keys that have since been revoked.</dd> 
<dt><b>-s &lt;html-file-name&gt;</b></dt> 
<dd>Produces a sory HTML statistics file with the number of signatures per node.</dd> 
<dt><b>-a</b></dt> 
<dd>Graph all keys, even if they do not have a signature</dd> 
<dt><b>-r &lt;key-revoked-string&gt;</b></dt> 
<dd>Sets the text for the key-revoked string used by GnuPG. The default is what is used in the English version. This parameter can be set for versions of GnuPG localized to other languages. Default: &quot;[revoked&quot;.</dd> 
<dt><b>-t &lt;title&gt;</b></dt> 
<dd>Sets the title for the graph generated. Default: &quot;Keyring Statistics&quot;.</dd> 
<dt><b>-u &lt;user-not-found-string&gt;</b></dt> 
<dd>Sets the text for the user-not-found string used by GnuPG. The default is what is used in the English version. This parameter can be set for versions of GnuPG localized to other languages. Default: &quot;[user id not found]&quot;.</dd> 
<dt><b>-q</b></dt> 
<dd>Be quiet.</dd> 
<dt><b>-h</b></dt> 
<dd>Print help and exit.</dd> 
<dt><b>-v</b></dt> 
<dd>Print version and exit.</dd>
</dl> <h2>EXAMPLE</h2>
<p>gpg --list-sigs | sig2dot &gt; sigs.dot</p>
<p>springgraph &lt; sigs.dot &gt; sigs.png</p> <h2>SEE ALSO</h2>
<p><b>springgraph(1)</b> <b>gnupg(1)</b></p> <h2>AUTHORS</h2>
<p>Darxus@ChaosReigns.com with modifications by Kevin Rosenberg. Versions 0.35 and later are by Christoph Berg &lt;cb@df7cb.de&gt;. This manual page was written by Kevin M. Rosenberg &lt;kmr@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>

---
title: "debsigs-autosign(1)"
name: "debsigs-autosign"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debsigs-autosign/"
description: "debsigs-autosign – batch-sign Debian package files"
---

<p>debsigs-autosign – batch-sign Debian package files</p> <h2>SYNOPSIS</h2>
<pre><code>debsigs-autosign [options] sigtype [ ... ]</code></pre><h2>DESCRIPTION</h2>
<p><i>debsigs-autosign</i> reads a newline-delimited list of file names from standard input and runs <i>debsigs</i>(1) on each package, with arguments determined by the options, operands, and environment of <i>debsigs-autosign</i>. See the <b>debsigs</b>(1) manual page for more information about the signature types.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--archive=</b><i>keyid</i></dt> 
 
<dt><b>--maint=</b><i>keyid</i></dt> 
 
<dt><b>--origin=</b><i>keyid</i></dt> 
<dd>The above options specify cryptographic key identifiers for use with <i><a href="/docs/linux/man/1-gpg/">gpg</a></i>(1).</dd> 
<dt><b>--secring=</b><i>file</i></dt> 
<dd>This option identifies a secret keyring file for use with <i><a href="/docs/linux/man/1-gpg/">gpg</a></i>(1).</dd> 
<dt><b>--verbose</b></dt> 
<dd>Displays verbose output.</dd>
</dl> <h2>OPERANDS</h2>
<p>Each operand is a signature type to apply to the Debian package(s) to be processed. Currently recongnized signature types are <b>archive</b>, <b>maint</b>, and <b>origin</b>.</p> <h2>ENVIRONMENT</h2>
<p>The following environment variables are recognized by <i>debsigs-autosign</i>:</p>
<dl> 
<dt><i>DEBSIGS_ARCHIVE_ID</i></dt> 
 
<dt><i>DEBSIGS_MAINT_ID</i></dt> 
 
<dt><i>DEBSIGS_ORIGIN_ID</i></dt> 
<dd>The above variables specify cryptographic key identifiers for use with <i><a href="/docs/linux/man/1-gpg/">gpg</a></i>(1).</dd> 
<dt><i>DEBSIGS_SECRING</i></dt> 
<dd>This variable identifies a secret keyring file for use with <i><a href="/docs/linux/man/1-gpg/">gpg</a></i>(1).</dd>
</dl> <h2>AUTHORS</h2>
<dl> 
<dt>John Goerzen &lt;jgoerzen@complete.org&gt;</dt> 
 
<dt>Branden Robinson &lt;branden@debian.org&gt;</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>debsigs</b>(1), <b>debsig-verify</b>(1), <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1)</p>

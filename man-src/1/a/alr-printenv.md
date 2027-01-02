---
title: "alr-printenv(1)"
name: "alr-printenv"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alr-printenv/"
description: "alr-printenv – Print the build environment variables"
---

<p>alr-printenv – Print the build environment variables</p> <h2>SYNOPSIS</h2>
<pre><code>alr printenv [options]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>--details</dt> 
<dd>Print details about the environment variables and their origin</dd> 
<dt>--unix</dt> 
<dd>Use a UNIX shell format for the export (default)</dd> 
<dt>--powershell</dt> 
<dd>Use a Windows PowerShell format for the export</dd> 
<dt>--wincmd</dt> 
<dd>Use a Windows CMD shell format for the export</dd>
</dl> <h2>GLOBAL OPTIONS</h2>
<dl> 
<dt>-c, --config=<i>ARG</i></dt> 
<dd>Override configuration folder location</dd> 
<dt>-f, --force</dt> 
<dd>Keep going after a recoverable troublesome situation</dd> 
<dt>-h, --help</dt> 
<dd>Display general or command-specific help</dd> 
<dt>-n, --non-interactive</dt> 
<dd>Assume default answers for all user prompts</dd> 
<dt>--no-color</dt> 
<dd>Disables colors in output</dd> 
<dt>--no-tty</dt> 
<dd>Disables control characters in output</dd> 
<dt>--prefer-oldest</dt> 
<dd>Prefer oldest versions instead of newest when resolving dependencies</dd> 
<dt>--version</dt> 
<dd>Displays version and exits</dd> 
<dt>-q</dt> 
<dd>Limit output to errors</dd> 
<dt>-v</dt> 
<dd>Be more verbose (use twice for extra detail)</dd> 
<dt>-d, --debug[]</dt> 
<dd>Enable debug-specific log messages</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Print the environment variables used to build the crate. This command can be used to setup a build environment, for instance before starting an IDE.</p>
<p>Examples: - eval $(alr printenv <i>--unix</i>) - alr printenv <i>--powershell</i> | Invoke-Expression</p>
 <h2>SEE ALSO</h2>
<p><i>alr(1)</i>, <i>alr-config(1)</i>, <i>alr-toolchain(1)</i>, <i>alr-version(1)</i>, <i>gprbuild(1)</i></p> <h2>AUTHOR</h2>
<p>Generated with generate-man from Alire execution</p>

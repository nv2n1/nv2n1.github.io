---
title: "envstore(1)"
name: "envstore"
section: "1"
letter: "e"
url: "/docs/linux/man/1-envstore/"
description: "envstore – save and restore environment variables"
---

<p><code>envstore</code> – save and restore environment variables</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>envstore</code></td> <td><var>command</var> [<var>args ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>envstore</code> can save and restore environment variables, thus transferring them between different shells.</p>
<p><var>command</var> must be one of</p>
<dl> 
<dt><code>clear</code></dt> 
<dd>Forget all stored variables</dd> 
<dt><code>eval</code></dt> 
<dd>Produce shell code for evaluation, restoring all saved variables</dd> 
<dt><code>list</code></dt> 
<dd>List saved variables in better readable format</dd> 
<dt><code>save</code> <var>variable</var> [<var>value</var>]</dt> 
<dd>Save <var>variable</var> either with its current shell value or with <var>value</var></dd> 
<dt><code>rm</code> <var>variable</var></dt> 
<dd>Remove <var>variable</var> from store</dd>
</dl>
<p>Note: Only the first character of <var>command</var> is checked, so <code>envstore</code> <code>e</code> instead of <code>envstore</code> <code>eval</code>, <code>envstore</code> <code>c</code> for <code>envstore</code> <code>clear</code>, etc., are also valid.</p>
<p>For convenience, the options <code>--version</code> and <code>--help</code> are also supported.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>ENVSTORE_FILE</code></dt> 
<dd>The file in which the environment parameters are stored, /tmp/envstore-<var>EUID</var> by default,</dd>
</dl> <h2>LIMITATIONS</h2>
<p>Variable names or values must not contain null bytes or newlines.</p>
<p>Due to limitations imposed by most shells, it is not possible to save parameters containing more than one consecutive whitespace. <code>envstore</code> will save and display them correctly, but unless you do <code>IFS</code> trickery, your shell will not be able to load them.</p>
<p>The current maximum length (in bytes) is 255 bytes for the variable name and 1023 bytes for its content.</p> <h2>AUTHOR</h2>
<p><code>envstore</code> was written by Daniel Friesel ⟨derf@derf.homelinux.org⟩.</p>
<p>Original idea and script by Maximilian Gass ⟨mxey@ghosthacking.net⟩.</p> <h2>SEE ALSO</h2>
<p>envify(1)</p>

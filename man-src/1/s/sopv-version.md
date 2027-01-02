---
title: "sopv-version(1)"
name: "sopv-version"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sopv-version/"
description: "sopv-version – Get sopv version, build, and compatibility information"
---

<p><b>sopv-version</b> - Get sopv version, build, and compatibility information</p> <h2>SYNOPSIS</h2>
<pre><code>sopv [--debug] version [--backend|--extended|--sop-spec|--sopv]</code></pre><h2>DESCRIPTION</h2>
<p><b>sopv version</b> emits version, build, and compatibility information about the specific implementation of <b>sopv</b>.</p>
<p>With no options supplied, <b>sopv version</b> produces a single line of text to standard output and exits 0.</p>
<p>The line of output is separated by whitespace into two fields. The first field is the name of the <b>sopv</b> implementation and the second field is the version number.</p> <h2>EXAMPLES</h2>
<pre>$ sopv version
ExampleSop 5.2.3
$ sopv version --sopv
1.1
$</pre> <h2>OPTIONS</h2>
<p>At most one of the following options is allowed.</p>
<dl> 
<dt><b>--backend</b></dt> 
<dd>Emit a single line describing the primary backend of the tool and its version information.</dd> 
<dt><b>--extended</b></dt> 
<dd>Emit multiple lines of arbitrary build and configuration information. The first line of output will be the same as the line emitted when running <b>sopv version</b> with no options. This information is always useful when submitting a bug report about any <b>sopv</b> implementation.</dd> 
<dt><b>--sop-spec</b></dt> 
<dd>Indicate the targeted version of the sop internet-draft <i>https://datatracker.ietf.org/doc/draft-dkg-openpgp-stateless-cli/</i>. If the output begins with a <b>~</b>, it indicates that the targeted draft is incomplete.</dd> 
<dt><b>--sopv</b></dt> 
<dd>Indicate the level of compliance with <b>sopv</b>. If no level of <b>sopv</b> is fully supported, this will fail with <b>UNSUPPORTED_OPTION</b>. Otherwise, it will emit a level to standard output, like &quot;1.0\n&quot; or &quot;1.1\n&quot;. See the VERSION HISTORY section of sopv(1) for more details.</dd>
</dl> <h2>RETURN CODE</h2>
<p><b>sopv version</b> returns 0 to to indicate success.</p>
<p>If the implementation does not understand one of the variants, it will return the non-zero code for <b>UNSUPPORTED_OPTION</b>.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Daniel Kahn Gillmor. Your implementation of <b>sopv</b> is likely written by someone else in alignment with the SOP specification. Please run <b>sopv version</b> to learn more about your implementation.</p> <h2>SEE ALSO</h2>
<p>sopv(1), sopv-verify(1), sopv-inline-verify(1), Stateless OpenPGP Command Line Interface <i>https://datatracker.ietf.org/doc/draft-dkg-openpgp-stateless-cli/</i>, RFC 9580 <i>https://www.rfc-editor.org/rfc/rfc9580.html</i></p>

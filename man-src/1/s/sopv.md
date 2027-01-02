---
title: "sopv(1)"
name: "sopv"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sopv/"
description: "sopv – Verify OpenPGP signatures"
---

<p><b>sopv</b> - Verify OpenPGP signatures</p> <h2>SYNOPSIS</h2>
<pre><code>sopv [--debug] subcommand</code></pre><h2>DESCRIPTION</h2>
<p><b>sopv</b> is the verification-only subset of the OpenPGP Stateless Command Line Interface, also known as &quot;SOP&quot;.</p>
<p><b>sopv</b> is designed to verify OpenPGP signatures. It can verify detached signatures as well as inline signatures. The caller indicates which signers are acceptable by supplying a set of OpenPGP certificates.</p> <h2>EXAMPLES</h2>
<pre>$ sopv version
ExampleSop 2.3.0
$ sopv verify libfoo-3.1.2.tgz.sig libfoo-keys.pgp &lt; libfoo-3.1.2.tgz
2025-02-03T0:02:25Z 8CD219FC05D9DE9F3D59B784160B8EF5536B0D27 8CD219FC05D9DE9F3D59B784160B8EF5536B0D27 mode:binary {&quot;signers&quot;:[&quot;libfoo-keys.pgp&quot;]}
$ sopv inline-verify --verifications-out=verifs.txt alice.cert &lt; alice-message.csf
This is a message from Alice
$ cat verifs.txt
2025-02-13T00:04:49Z 63339423454CA210DAA886C08723C4D38E0802F6 F255F2A602AC1DFF2331085E5DAE32C783FC418D mode:text {&quot;signers&quot;:[&quot;alice.cert&quot;]}
$</pre>
<p>To do something only when a detached signature is valid:</p>
<dl> 
 
<dd> <pre>if sopv verify libfoo-3.1.2.tgz.sig libfoo-keys.pgp &lt; libfoo-3.1.2.tgz &gt; /dev/null; then
  # The software was signed correctly ...
fi</pre> </dd> 
 

</dl>
<p>To do something only when an inline signature is valid:</p>
<dl> 
 
<dd> <pre>if sopv inline-verify alice.cert &lt; alice-message.csf &gt; alice.message; then
  # alice.message is data that was signed by alice ...
fi</pre> </dd> 
 

</dl> <h2>SUBCOMMANDS</h2>
<p>Exactly one subcommand must be supplied.</p>
<dl> 
<dt><b>sopv version</b></dt> 
<dd>Get version, build, and compatibility information about the <b>sopv</b> implementation. See sopv-version(1) for more information.</dd> 
<dt><b>sopv verify</b></dt> 
<dd>Verify detached OpenPGP signatures over a message. See sopv-verify(1) for more information.</dd> 
<dt><b>sopv inline-verify</b></dt> 
<dd>Verify an inline-signed OpenPGP message. See sopv-inline-verify(1) for more information.</dd>
</dl> <h2>COMMON OPTIONS</h2>
<p>All <b>sopv</b> subcommands accept this option.</p>
<dl> 
<dt><b>--debug</b></dt> 
<dd>Emit more detailed output on standard error, if available.</dd>
</dl>
<p>Each subcommand also has its own distinct options and arguments, see the corresponding manual page.</p> <h2>INPUT DATA TYPES</h2>
<p>Some <b>sopv</b> subcommands take data types as inputs, either as arguments or on standard input.</p>
<dl> 
<dt><b>DATE</b></dt> 
<dd>Dates are represented directly in ISO-8601-compliant format, in UTC with the Z suffix. For example, <b>2025-02-12T05:22:33Z</b></dd> 
<dt><b>CERTS</b></dt> 
<dd>A collection of OpenPGP certificates, also known as &quot;Transferable Public Keys&quot;. Each <b>CERTS</b> input may be unarmored, or may use OpenPGP ASCII armor.</dd> 
<dt><b>SIGNATURES</b></dt> 
<dd>A collection of OpenPGP signatures. Each individual <b>SIGNATURES</b> input may be unarmored, or may use OpenPGP ASCII armor.</dd> 
<dt><b>INLINESIGNED</b></dt> 
<dd>An OpenPGP Signed Message or a text document that is signed internally with the OpenPGP Cleartext Signing Framework. An OpenPGP Signed Message input may be unarmored, or may use OpenPGP ASCII armor.</dd>
</dl> <h2>VERIFICATIONS</h2>
<p>In some cases, <b>sopv</b> emits a <b>VERIFICATIONS</b> text stream, which contains a concise description of every valid OpenPGP signature discovered.</p>
<p>Each line in a <b>VERIFICATIONS</b> stream represents a valid signature from an acceptable signer. There are at least three fixed fields which are separated from one another and the final optional fields by whitespace.</p>
<p>The fields are, in order:</p>
<dl> 
<dt><i>timestamp</i></dt> 
<dd>The time of the signature, in ISO-8601 date format, in UTC.</dd> 
<dt><i>signing_key_fingerprint</i></dt> 
<dd>The fingerprint of the signing key (may be a primary key or a signing-capable subkey).</dd> 
<dt><i>primary_key_fingerprint</i></dt> 
<dd>The fingerprint of the primary key of the OpenPGP certificate that contains the signing key (may be the same as the signing key)</dd> 
<dt><i>signing_mode</i></dt> 
<dd>This optional field is either <b>mode:text</b> or <b>mode:binary</b>.</dd> 
<dt><i>optional_additional_data</i></dt> 
<dd>If <i>signing_mode</i> is present, the final optional field extends to the end of the line, and is either free-form text, or a JSON object. If it starts with <b>{</b> it is a JSON object. The JSON object may contain a &quot;<b>signers</b>&quot; member, which is a JSON list of the names of each <b>CERTS</b> object that could have authored the signature.</dd>
</dl> <h2>SPECIAL DESIGNATORS</h2>
<p>Wherever a <b>CERTS</b> or <b>SIGNATURES</b> or <b>VERIFICATIONS</b> object is pointed to on the command line, it is typically presented as a path to a filename. In addition, <b>sopv</b> should also accept a special designator, which is any string starting with a <b>@</b> character.</p>
<p>There are two established kinds of special designator:</p>
<dl> 
<dt><b>@FD:</b><i>nnn</i></dt> 
<dd>This means to read from or write to the file descriptor identified numerically by <i>nnn</i>. Note that this is also a valid argument for <b>--verifications-out</b> in <b>sop inline-verify</b>. It can be used there to operate <b>sopv</b> on an entirely read-only filesystem.</dd> 
<dt><b>@ENV:</b><i>varname</i></dt> 
<dd>This means to read the value from the environment variable named <i>varname</i>. Note that typically only text-based data is transmittable in this way; a <b>CERTS</b> argument should be armored, for example. Note also that this can only be used for input to <b>sopv</b>, not output (as <b>sopv</b> cannot set the values in its callers' environment).</dd>
</dl>
<p>If you want to refer to a file in the filesystem whose name actually begins with an <b>@</b> (for example, <b>@foo</b>), you should indicate that file to <b>sopv</b> using <b>./@foo</b> to avoid an <b>AMBIGUOUS_INPUT</b> error.</p> <h2>VERSION HISTORY</h2>
<p>The <b>sopv</b> specification keeps a version history similar to semantic versioning <i>https://semver.org/</i>. Implementations indicate their compliance with a specific level of the spec with <b>sopv version --sopv</b> (see sopv-version(1))</p>
<dl> 
<dt>1.1</dt> 
<dd>Everything from 1.0. Additionally, the <b>VERIFICATIONS</b> output includes the fourth field (<i>signing_mode</i>), and the final field of <b>VERIFICATIONS</b> is a JSON object containing at least a &quot;<b>signers</b>&quot; member as described above.</dd> 
<dt>1.0</dt> 
<dd>The subcommands <b>version</b>, <b>verify</b>, and <b>inline-verify</b>. The common argument <b>--debug</b> (even if it produces no additional messages to stderr). <b>sopv version</b> arguments <b>--extended</b>, <b>--sop-spec</b>, <b>--backend</b>, <b>--sopv</b>. For <b>sopv verify</b> and <b>sopv inline-verify</b>, the arguments <b>--not-before</b> and <b>--not-after</b>. For <b>sopv inline-verify</b>, the <b>--verifications-out</b> argument. Special designators <b>@ENV:</b> and <b>@FD:</b> for any <b>CERTS</b> and <b>SIGNATURES</b> input. Special designator <b>@FD:</b> for any <b>VERIFICATIONS</b> output. At least the first three fields in any <b>VERIFICATIONS</b> output.</dd>
</dl> <h2>RETURN CODES</h2>
<p><b>sopv</b> indicates success by returning 0.</p>
<p>A failure is indicated by returning any non-zero return code, often using values from the following table.</p>
<table border="1" style="border-style: solid;"> <tr> <td>Value</td> <td>Mnemonic</td> <td>Meaning</td> </tr> <tr> <td>0</td> <td><b>OK</b></td> <td>Success</td> </tr> <tr> <td>1</td> <td><b>UNSPECIFIED_FAILURE</b></td> <td>An otherwise unspecified failure occurred</td> </tr> <tr> <td>3</td> <td><b>NO_SIGNATURE</b></td> <td>No acceptable signatures found</td> </tr> <tr> <td>19</td> <td><b>MISSING_ARG</b></td> <td>Missing required argument</td> </tr> <tr> <td>37</td> <td><b>UNSUPPORTED_OPTION</b></td> <td>Unsupported option</td> </tr> <tr> <td>41</td> <td><b>BAD_DATA</b></td> <td>Invalid data type (secret key where <b>CERTS</b> expected, etc)</td> </tr> <tr> <td>59</td> <td><b>OUTPUT_EXISTS</b></td> <td>Output file already exists</td> </tr> <tr> <td>61</td> <td><b>MISSING_INPUT</b></td> <td>Input file does not exist</td> </tr> <tr> <td>69</td> <td><b>UNSUPPORTED_SUBCOMMAND</b></td> <td>Unsupported subcommand</td> </tr> <tr> <td>71</td> <td><b>UNSUPPORTED_SPECIAL_PREFIX</b></td> <td><b>sopv</b> does not know how to handle the special designator</td> </tr> <tr> <td>73</td> <td><b>AMBIGUOUS_INPUT</b></td> <td>A file with the name of the special designator is present</td> </tr>
</table>
<p>Details about warnings or errors may also be emitted to standard error.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Daniel Kahn Gillmor. Your implementation of <b>sopv</b> is likely written by someone else in alignment with the SOP specification. Please run <b>sopv version</b> to learn more about your implementation.</p> <h2>SEE ALSO</h2>
<p>sopv-version(1), sopv-verify(1), sopv-inline-verify(1), Stateless OpenPGP Command Line Interface <i>https://datatracker.ietf.org/doc/draft-dkg-openpgp-stateless-cli/</i>, RFC 9580 <i>https://www.rfc-editor.org/rfc/rfc9580.html</i></p>

---
title: "futility(1)"
name: "futility"
section: "1"
letter: "f"
url: "/docs/linux/man/1-futility/"
description: "futility – Unified firmware utility"
---

<p>futility – Unified firmware utility</p> <h2>SYNOPSIS</h2>
<pre><code>futility [options] COMMAND [args...]</code></pre><h2>DESCRIPTION</h2>
<p>futility is the unified firmware utility, which will eventually replace most of the distinct verified boot tools formerly produced by the vboot_reference package.</p>
<p>When symlinked under the name of one of those previous tools, it should fully implement the original behavior. It can also be invoked directly as futility, followed by the original name as the first argument.</p>
<p>Global options:</p>
<dl> 
<dt><b>--vb1</b></dt> 
<dd>Use only vboot v1.0 binary formats</dd> 
<dt><b>--vb21</b></dt> 
<dd>Use only vboot v2.1 binary formats</dd> 
<dt><b>--debug</b></dt> 
<dd>Be noisy about what's going on</dd>
</dl>
<p>The following commands are built-in:</p>
<dl> 
<dt>create</dt> 
<dd>Create a keypair from an RSA .pem file</dd> 
<dt>dump_fmap</dt> 
<dd>Display FMAP contents from a firmware image</dd> 
<dt>dump_kernel_config</dt> 
<dd>Prints the kernel command line</dd> 
<dt>gbb_utility</dt> 
<dd>Manipulate the Google Binary Block (GBB)</dd> 
<dt>help</dt> 
<dd>Show a bit of help (you're looking at it)</dd> 
<dt>load_fmap</dt> 
<dd>Replace the contents of specified FMAP areas</dd> 
<dt>pcr</dt> 
<dd>Simulate a TPM PCR extension operation</dd> 
<dt>show</dt> 
<dd>Display the content of various binary components</dd> 
<dt>sign</dt> 
<dd>Sign / resign various binary components</dd> 
<dt>vbutil_firmware</dt> 
<dd>Verified boot firmware utility</dd> 
<dt>vbutil_kernel</dt> 
<dd>Creates, signs, and verifies the kernel partition</dd> 
<dt>vbutil_key</dt> 
<dd>Wraps RSA keys with vboot headers</dd> 
<dt>vbutil_keyblock</dt> 
<dd>Creates, signs, and verifies a keyblock</dd> 
<dt>verify</dt> 
<dd>Verify the signatures of various binary components</dd> 
<dt>version</dt> 
<dd>Show the futility source revision and build date</dd>
</dl>
<p>Use &quot;futility help COMMAND&quot; for more information.</p>
<p>Usage: futility [options] COMMAND [args...]</p>
<p>This is the unified firmware utility, which will eventually replace most of the distinct verified boot tools formerly produced by the vboot_reference package.</p>
<p>When symlinked under the name of one of those previous tools, it should fully implement the original behavior. It can also be invoked directly as futility, followed by the original name as the first argument.</p>
<p>Global options:</p>
<dl> 
<dt><b>--vb1</b></dt> 
<dd>Use only vboot v1.0 binary formats</dd> 
<dt><b>--vb21</b></dt> 
<dd>Use only vboot v2.1 binary formats</dd> 
<dt><b>--debug</b></dt> 
<dd>Be noisy about what's going on</dd>
</dl>
<p>The following commands are built-in:</p>
<dl> 
<dt>create</dt> 
<dd>Create a keypair from an RSA .pem file</dd> 
<dt>dump_fmap</dt> 
<dd>Display FMAP contents from a firmware image</dd> 
<dt>dump_kernel_config</dt> 
<dd>Prints the kernel command line</dd> 
<dt>gbb_utility</dt> 
<dd>Manipulate the Google Binary Block (GBB)</dd> 
<dt>help</dt> 
<dd>Show a bit of help (you're looking at it)</dd> 
<dt>load_fmap</dt> 
<dd>Replace the contents of specified FMAP areas</dd> 
<dt>pcr</dt> 
<dd>Simulate a TPM PCR extension operation</dd> 
<dt>show</dt> 
<dd>Display the content of various binary components</dd> 
<dt>sign</dt> 
<dd>Sign / resign various binary components</dd> 
<dt>vbutil_firmware</dt> 
<dd>Verified boot firmware utility</dd> 
<dt>vbutil_kernel</dt> 
<dd>Creates, signs, and verifies the kernel partition</dd> 
<dt>vbutil_key</dt> 
<dd>Wraps RSA keys with vboot headers</dd> 
<dt>vbutil_keyblock</dt> 
<dd>Creates, signs, and verifies a keyblock</dd> 
<dt>verify</dt> 
<dd>Verify the signatures of various binary components</dd> 
<dt>version</dt> 
<dd>Show the futility source revision and build date</dd>
</dl>
<p>Use &quot;futility help COMMAND&quot; for more information.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>futility</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>futility</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info futility</b></dd>
</dl>
<p>should give you access to the complete manual.</p>

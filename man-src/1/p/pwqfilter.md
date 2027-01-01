---
title: "pwqfilter(1)"
name: "pwqfilter"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pwqfilter/"
description: "pwqfilter – Manage binary passphrase filter files"
---

<p><code>pwqfilter</code> – Manage binary passphrase filter files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pwqfilter [<var>options</var>]</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>pwqfilter</code> program searches, creates, or updates binary passphrase filter files, which can also be used with <a href="/docs/linux/man/1-pwqcheck/">pwqcheck</a>(1) and <a href="/docs/linux/man/8-pam_passwdqc/">pam_passwdqc</a>(8). Input and/or output binary filter files are specified via their corresponding command-line options, whereas passphrases to look up or add, or their hashes, are read from standard input.</p>
<p><code>pwqfilter</code> works on arbitrary plain text strings or hex-encoded hashes, and thus can also be reused in lieu of <a href="/docs/linux/man/1-grep/">grep</a>(1) for many purposes unrelated to passphrases and security.</p>
<p>For the binary filters, <code>pwqfilter</code> and thus the rest of passwdqc currently use an improved cuckoo filter, which is a probabilistic data structure. Occasional false positives are possible (fewer than 1 in a billion), but false negatives are not.</p> <h2>MODE OPTIONS</h2>
<dl> 
<dt><code>--lookup</code></dt> 
<dd>Look up plaintexts or hashes on standard input against an existing filter. This is the default mode.</dd> 
<dt><code>--status</code></dt> 
<dd>Report usage statistics for an existing filter.</dd> 
<dt><code>--create=CAPACITY</code></dt> 
<dd>Create a new filter with CAPACITY entries, reading the initial set of plaintexts or hashes from standard input. <p>The currently implemented cuckoo filter has a typical maximum load of around 98% (as long as there are no duplicate inputs and the hashes are unbiased, or less otherwise). The specified CAPACITY should thus be higher than the maximum expected number of entries by at least 2.04%.</p> </dd> 
<dt><code>--insert</code></dt> 
<dd>Insert (add) entries into an existing filter, reading the plaintexts or hashes from standard input.</dd> 
<dt><code>--test-fp-rate</code></dt> 
<dd>Estimate the false positive rate (FP rate) of a filter. This option can be used on its own or along with another mode, in which case the test is performed after that other mode's action.</dd>
</dl> <h2>OPTIMIZATION OPTIONS</h2>
<p>These can be used with <code>--create</code> or <code>--insert</code>.</p>
<dl> 
<dt><code>--optimize-fp-rate</code></dt> 
<dd>Better than default FP rate at a cost of briefly slower inserts after a load of 30% to 40% and then again after 60% to 70%.</dd> 
<dt><code>--optimize-fp-rate-at-high-load</code></dt> 
<dd>Better than default FP rate at load ~95% to 98%, a lot worse below ~90%.</dd>
</dl> <h2>INPUT AND OUTPUT OPTIONS</h2>
<dl> 
<dt><code>-f FILE</code>, <code>--filter=FILE</code></dt> 
<dd>Read an existing filter from FILE</dd> 
<dt><code>-o FILE</code>, <code>--output=FILE</code></dt> 
<dd>Write a new or modified filter to FILE</dd> 
<dt><code>--pre-hashed</code></dt> 
<dd>Look up or insert by hex-encoded hashes, not plaintexts. <p>This option is later implied for further actions on filters created with it specified and no <code>--hash-*</code>, because <code>pwqfilter</code> has no way to know what hash type such filters use.</p> </dd> 
<dt><code>--hash-md4</code></dt> 
<dd>Hash plaintexts with MD4 prior to lookup or insert. This is the default for new filters. <p>When used with <code>--pre-hashed</code>, specify that the pre-hashing was done with MD4.</p> <p>Cuckoo filters' use of a hash function is non-cryptographic, hence MD4's otherwise inadequate cryptographic security is irrelevant.</p> </dd> 
<dt><code>--hash-ntlm-cp1252</code></dt> 
<dd>Hash assumed CP1252 encoding plaintexts with NTLM prior to lookup or insert, or specify that the pre-hashing was done that way (e.g., like it was in a HIBP v7 download).</dd>
</dl> <h2>LOOKUP OUTPUT MODIFIER OPTIONS</h2>
<p>These are similar to those of <a href="/docs/linux/man/1-grep/">grep</a>(1).</p>
<dl> 
<dt><code>-c</code>, <code>--count</code></dt> 
<dd>Output a count of (non-)matching lines instead of the lines themselves.</dd> 
<dt><code>-n</code>, <code>--line-number</code></dt> 
<dd>Prefix each line with its number in the input stream.</dd> 
<dt><code>-v</code>, <code>--invert-match</code></dt> 
<dd>Output or count non-matching lines.</dd>
</dl> <h2>GENERAL OPTIONS</h2>
<dl> 
<dt><code>--verbose</code></dt> 
<dd>Output additional information.</dd> 
<dt><code>--version</code></dt> 
<dd>Output <code>pwqfilter</code> program version and exit.</dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Output <code>pwqfilter</code> help text and exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>When looking up against an existing filter, <code>pwqfilter</code> exits with 0 if selected plaintexts or hashes are found, 1 if not found, or 2 on error. These exit codes are compatible with those of <a href="/docs/linux/man/1-grep/">grep</a>(1). In other modes, <code>pwqfilter</code> exits with 0 on success and 2 on error.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-grep/">grep</a>(1), <a href="/docs/linux/man/1-pwqcheck/">pwqcheck</a>(1), <a href="/docs/linux/man/5-passwdqc-conf/">passwdqc.conf</a>(5), <a href="/docs/linux/man/8-pam_passwdqc/">pam_passwdqc</a>(8).</p>
<p>https://www.openwall.com/passwdqc/</p> <h2>AUTHORS</h2>
<p><code>pwqfilter</code> and this manual page were written by Solar Designer.</p>

---
title: "jwt-verify(1)"
name: "jwt-verify"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jwt-verify/"
description: "jwt-verify – Verify a JSON Web Token"
---

<p><b>jwt-verify</b> - Verify a JSON Web Token</p> <h2>SYNOPSIS</h2>
<p>jwt-verify [options] token ...</p><p>jwt-verify [options] - &lt; token</p><h2>DESCRIPTION</h2>
<p><b>jwt-verify</b> Decodes and (optionally) verifies the signature of a JSON Web Token.</p>
<p>By default, the token(s) will be decoded and verified. If there is a signature block on the JWT, then you must give a JWK key with the <b>-k</b> option. Verifying a signature requires specifying the algorithm, so it must either be in the key file (as the <b>alg</b> attribute), or passed on the command line with the <b>-a</b> argument.</p>
<p><b>jwt-verify</b> will not assume the algorithm from the JWT itself (for security reasons), however, the algorithm in the JWT must match what you provide to <b>jwt-verify</b>.</p>
<p>Tokens may be passed on the command line, after any options, separated by spaces, or passed via <b>stdin</b>, one per line. To use <b>stdin</b>, you must pass <b>-</b> as the last and only argument after any options.</p>
<p>When using the <b>--verbose</b> option, <b>jwt-verify</b> will print the JSON <i>HEADER</i> and <i>PAYLOAD</i> to <b>stdout</b>.</p>
<p>If used in conjunction with <b>--print</b>, the JSON will be piped to the command’s <b>stdin</b>. It will be called twice: once for <i>HEAD</i> and once for <i>PAYLOAD</i>.</p>
<p>One use is to pass it through <b>jq -C</b> for indenting and colorization. Another would be to use an external program to validate the <i>PAYLOAD</i> contents. A non-0 exit status from the program will cause verification to fail.</p> <h3>Options</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show common options and quit.</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>List all supported algorithms that can be passed to the <b>-a</b> option and quit.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Show the contents of the <i>HEADER</i> and <i>PAYLOAD</i> of the JWT in addition to verifying the token.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Do not output anything except for hard errors. The exit value will be the number of token validation failures.</dd> 
<dt><b>-a</b> <i>ALG</i>, <b>--algorithm</b>=<i>ALG</i></dt> 
<dd>Specify the algorithm to be used when verifying the signature block of any tokens passed to the program. See <b>-l</b> for values of <i>ALG</i>.</dd> 
<dt><b>-k</b> <i>FILE</i>, <b>--key</b>=<i>FILE</i></dt> 
<dd>Path to a file containing a key in JSON Web Key format. If your keys are in PEM or DER (or some other common format that <i>OpenSSL</i> understands), then you can convert it to a JWK with the <b>key2jwk(1)</b> tool.</dd> 
<dt><b>-p</b> <i>CMD</i>, <b>--print</b>=<i>CMD</i></dt> 
<dd>Pipe JSON of header and payload to <i>CMD</i> through its <b>stdin</b>. This option only makes sense with <b>--verbose</b>.</dd>
</dl> <h2>BUGS</h2>
<p>See GitHub Issues: <a href="https://github.com/benmcollins/libjwt/issues">https://github.com/benmcollins/libjwt/issues</a></p> <h2>AUTHOR</h2>
<p><b>jwt-verify</b> was originally written by Jeremy Thien. Major rewriting and man page by Ben Collins <a href="mailto:bcollins@libjwt.io">bcollins@libjwt.io</a>.</p> <h2>SEE ALSO</h2>
<p><b>jwt-generate(1)</b>, <b>key2jwk(1)</b>, <b>jwk2key(1)</b></p>

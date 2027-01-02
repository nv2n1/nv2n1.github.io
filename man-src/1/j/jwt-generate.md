---
title: "jwt-generate(1)"
name: "jwt-generate"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jwt-generate/"
description: "jwt-generate – Generate a JSON Web Token"
---

<p><b>jwt-generate</b> - Generate a JSON Web Token</p> <h2>SYNOPSIS</h2>
<pre><code>jwt-generate [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>jwt-generate</b> Generates and (optionally) signs a JSON Web Token.</p>
<p>By default this will simply encode a JWT. If you want a signature, then you must give a JWK key with the <b>-k</b> option. Generating a signature requires specifying the algorithm, so it must either be in the key file (as the <b>alg</b> attribute), or passed on the command line with the <b>-a</b> argument.</p>
<p>If <b>-a</b> is specified and the key has an <b>alg</b> attribute, they must match.</p>
<p>One token will be generated for each call. You can specify claims using the <b>-c</b> option. By default, <b>jwt-generate</b> will add the <b>iat</b> claim, which is <b>Issued At</b> and is the time in seconds since the <i>Unix Epcoch</i>.</p>
<p>When using the <b>--verbose</b> option, <b>jwt-generate</b> will print the JSON <i>HEADER</i> and <i>PAYLOAD</i> to <b>stdout</b>.</p>
<p>If used in conjunction with <b>--print</b>, the JSON will be piped to the command’s <b>stdin</b>. It will be called twice: once for <i>HEAD</i> and once for <i>PAYLOAD</i>.</p>
<p>One use is to pass it through <b>jq -C</b> for indenting and colorization. Another would be to use an external program to inspect the <i>PAYLOAD</i> contents. A non-0 exit status from the program will cause generating the token to fail.</p> <h3>Options</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show common options and quit.</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>List all supported algorithms that can be passed to the <b>-a</b> option and quit.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Show the contents of the <i>HEADER</i> and <i>PAYLOAD</i> of the JWT in addition to generating the token. <b>NOTE</b> the header will not show the <b>typ</b> or <b>alg</b> attributes since they do not get added until the final step.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Do not output anything except for hard errors. On success you will only see the token generared.</dd> 
<dt><b>-n</b>, <b>--no-iat</b></dt> 
<dd>Do not add the iat (Issued-At) time to the token. Useful for a slightly smaller token, and for reproducible output.</dd> 
<dt><b>-a</b> <i>ALG</i>, <b>--algorithm</b>=<i>ALG</i></dt> 
<dd>Specify the algorithm to be used when signing the token.</dd> 
<dt><b>-k</b> <i>FILE</i>, <b>--key</b>=<i>FILE</i></dt> 
<dd>Path to a file containing a key in JSON Web Key format. If your keys are in PEM or DER (or some other common format that <i>OpenSSL</i> understands), then you can convert it to a JWK with the <b>key2jwk(1)</b> tool.</dd> 
<dt><b>-c</b> <i>CLAIM</i>, <b>--claim</b>=<i>CLAIM</i></dt> 
<dd>Add a claim to the JWT. The format of <i>CLAIM</i> is <b>t</b>:<b>key</b>=<b>value</b> Where <b>t</b> is the type and is one of <b>i</b> for integer, <b>s</b> for string, or <b>b</b> for boolean. The value for integer must be parseable by <b><a href="/docs/linux/man/3-strtol/">strtol</a>(3)</b>. For boolean, any value starting with <b>0</b>, <b>f</b>, or <b>F</b> will be interpreted as <b>false</b>. Anything else will be considered <b>true</b>. They <b>key</b> is any <i>ASCII</i> string.</dd> 
<dt><b>-j</b> <i>JSON</i>, <b>--json</b>=<i>JSON</i></dt> 
<dd>Use JSON string as the payload of the token. This will not replace, but be added to the payload. The string must be in valid JSON, meaning either a <b>{}</b> object or a <b>[]</b> array.</dd>
</dl> <h2>BUGS</h2>
<p>See GitHub Issues: <a href="https://github.com/benmcollins/libjwt/issues">https://github.com/benmcollins/libjwt/issues</a></p> <h2>AUTHOR</h2>
<p><b>jwt-generate</b> was originally written by Jeremy Thien. Major rewriting and man page by Ben Collins <a href="mailto:bcollins@libjwt.io">bcollins@libjwt.io</a>.</p> <h2>SEE ALSO</h2>
<p><b>jwt-verify(1)</b>, <b>key2jwk(1)</b>, <b>jwk2key(1)</b></p>

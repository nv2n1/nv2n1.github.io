---
title: "sexp-conv(1)"
name: "sexp-conv"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sexp-conv/"
description: "sexp-conv – convert s-expression to a different encoding"
---

<p>sexp-conv – convert s-expression to a different encoding</p> <h2>SYNOPSIS</h2>
<p>Conversion: sexp-conv [OPTION]... &lt; INPUT-SEXP</p><p>Fingerprinting: sexp-conv --hash[=algorithm] [OPTION]... &lt; INPUT-SEXP</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>sexp-conv</b> command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page. Instead, it has documentation in the GNU Info format; see below.</p>
<p><b>sexp-conv</b> is a program that converts S-expressions. It automatically detects the s-expression syntax variant of the input. It is primarily used by the `lsh' packages, which stores keys and most other objects on disk in that format, but may be of other use as well.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below. For a complete description, see the Info files.</p>
<dl> 
<dt><b>--hash=<i>algorithm</i></b></dt> 
<dd>Output only the hash of the s-expression, using <i>algorithm</i> (default: sha1).</dd> 
<dt><b>--raw-hash</b></dt> 
<dd>Alias for --hash, for compatibility with lsh 1.x.</dd> 
<dt><b>--once</b></dt> 
<dd>Process exactly one s-expression.</dd> 
<dt><b>--spki-hash</b></dt> 
<dd>Output an SPKI hash for the object. <b>Not yet implemented.</b></dd> 
<dt><b>-s, --syntax=<i>format</i></b></dt> 
<dd>Variant of S-expression to output. Valid S-expression formats are: transport, canonical (binary), advanced, and hex (same as advanced, but numbers in hex instead of base64).</dd> 
<dt><b>-w, --width=<i>width</i></b></dt> 
<dd>Limit output to lines of <i>width</i> characters (has no effect on canonical syntax). Zero means no limit.</dd> 
<dt><b>-?, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show version of program.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ssh-conv</b>(1), <b>lsh</b>(1), <b>lshd</b>(8), http://theworld.com/~cme/spki.txt. <br/> The programs are documented fully by the <i>sexp</i> section under the <i>Getting Started</i> header of the lsh info page, available via the Info system.</p> <h2>BUGS</h2>
<p>This program should be documented in the nettle manual, not in the lsh manual.</p> <h2>AUTHOR</h2>
<p>This manual page was originally written by Timshel Knoll &lt;timshel@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others). Edited by Magnus Holmgren &lt;magnus@kibibyte.se&gt;.</p>

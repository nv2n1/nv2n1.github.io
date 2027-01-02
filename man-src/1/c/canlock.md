---
title: "canlock(1)"
name: "canlock"
section: "1"
letter: "c"
url: "/docs/linux/man/1-canlock/"
description: "canlock – CLI frontend for libcanlock library"
---

<p>canlock – CLI frontend for libcanlock library</p> <h2>SYNOPSIS</h2>
<p>canlock -h | -v</p><p>canlock [-q] -o</p><p>canlock [-a scheme] -l [uid]mid</p><p>canlock [-a scheme] -k [uid]mid</p><p>canlock [-q] -c key,lock</p><p>canlock [-q] -m keys,locks</p><h2>DESCRIPTION</h2>
<p>Command line utility for Netnews Cancel-Lock authentication scheme.</p>
<p><b>canlock</b> can be used to create &lt;c-lock&gt; and &lt;c-key&gt; elements according to RFC 8315. The secret data is read from standard input (using EOF for termination).</p>
<p><b>canlock</b> also provides a verify interface with the -c option. An external header parser is required to extract the &lt;c-key&gt; and &lt;c-lock&gt; elements from the article headers. <br/> The command line utilities <b>canlock-mhp</b>(1) and <b>canlock-hfp</b>(1) can be used for this purpose.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-a</b><i> scheme</i></dt> 
<dd>Use the hash algorithm specified by &lt;scheme&gt;. <br/> Supported values for &lt;scheme&gt; (by version 3.0.0 of canlock): <br/> sha1, sha224, sha256, sha384, sha512 <p>If this option is not present, sha256 is used as default value (because this is the mandatory algorithm defined by RFC 8315).</p> </dd> 
<dt><b>-l</b><i> [uid]mid</i></dt> 
<dd>Generate Cancel-Lock for Message-ID &lt;mid&gt;. <br/> The Message-ID can be prepended with an optional User-ID &lt;uid&gt;. <p>The result is a &lt;c-lock&gt; element.</p> </dd> 
<dt><b>-k</b><i> [uid]mid</i></dt> 
<dd>Generate Cancel-Key for Message-ID &lt;mid&gt;. <br/> The Message-ID can be prepended with an optional User-ID &lt;uid&gt;. <p>The result is a &lt;c-key&gt; element.</p> </dd> 
<dt><b>-c</b><i> c-key,c-lock</i></dt> 
<dd>Verify whether &lt;c-key&gt; element of a cancel or supersede matches the &lt;c-lock&gt; element of a target article.</dd> 
<dt><b>-m</b><i> keys,locks</i></dt> 
<dd>Verify whether one of multiple keys matches one of multiple locks. <br/> The elements of both lists must be separated by SP (space) characters. <br/> Anything must be passed as single parameter of the &quot;-m&quot; option, use appropriate quoting.</dd> 
<dt><b>-q</b></dt> 
<dd>Write no result to standard output. <p>Only valid if specified before -c and -o options.</p> </dd> 
<dt><b>-h</b></dt> 
<dd>Print help message, then exit.</dd> 
<dt><b>-o</b></dt> 
<dd>Print whether libcanlock reports support for overwriting secret data in memory. <p>The exit status is zero if <b>cl_clear_secret</b>(3) returned zero.</p> </dd> 
<dt><b>-v</b></dt> 
<dd>Print version and compile time options, then exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>Zero on success or regular exit respectively. <br/> All other values indicate an error.</p> <h2>AUTHORS</h2>
<p>Michael Baeuerle</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;mailto:michael.baeuerle@gmx.net&gt;.</p> <h2>STANDARDS</h2>
<p><b>canlock</b> tries to comply with the following standards:</p>
<p>RFC 5537, RFC 6234, RFC 8315</p> <h2>SEE ALSO</h2>
<p><b>canlock-hfp</b>(1), <b>canlock-mhp</b>(1), <b>cl_clear_secret</b>(3), <b>cl_get_lock</b>(3), <b>cl_get_key</b>(3), <b>cl_split</b>(3), <b>cl_verify</b>(3), <b>cl_verify_multi</b>(3) <br/> <b>http://en.wikipedia.org/wiki/Usenet</b></p>

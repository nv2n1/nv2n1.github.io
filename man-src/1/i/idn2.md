---

title: "idn2(1)"
name: "idn2"
section: "1"
letter: "i"
url: "/docs/linux/man/1-idn2/"
description: "idn2 – Libidn2 Internationalized Domain Names conversion tool"
---

<p>idn2 – Libidn2 Internationalized Domain Names conversion tool</p> <h2>SYNOPSIS</h2>
<pre><code>idn2 [OPTION]... [STRINGS]...</code></pre><h2>DESCRIPTION</h2>
<p>The idn2 tool converts DNS domains from UTF-8 to ASCII compatible encoding (ACE) form, as used in the DNS protocol. The encoding format is the Internationalized Domain Name (IDNA2008/TR46) format.</p>
<p>Internationalized Domain Name (IDNA2008) convert STRINGS, or standard input.</p>
<p>Command line interface to the Libidn2 implementation of IDNA2008.</p>
<p>All strings are expected to be encoded in the locale charset.</p>
<p>To process a string that starts with `-', for example `-foo', use `--' to signal the end of parameters, as in `idn2 <b>--quiet</b> <b>--</b> <b>-foo</b>'.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit</dd> 
<dt><b>-d</b>, <b>--decode</b></dt> 
<dd>Decode (punycode) domain name</dd> 
<dt><b>-l</b>, <b>--lookup</b></dt> 
<dd>Lookup domain name (default)</dd> 
<dt><b>-r</b>, <b>--register</b></dt> 
<dd>Register label</dd> 
<dt><b>-T</b>, <b>--tr46t</b></dt> 
<dd>Enable TR46 transitional processing</dd> 
<dt><b>-N</b>, <b>--tr46nt</b></dt> 
<dd>Enable TR46 non-transitional processing</dd> 
<dt><b>--no-tr46</b></dt> 
<dd>Disable TR46 processing</dd> 
<dt><b>--usestd3asciirules</b></dt> 
<dd>Enable STD3 ASCII rules</dd> 
<dt><b>--no-alabelroundtrip</b></dt> 
<dd>Disable A-label roundtrip for lookups</dd> 
<dt><b>--debug</b></dt> 
<dd>Print debugging information</dd> 
<dt><b>--quiet</b></dt> 
<dd>Silent operation</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Simon Josefsson, Tim Ruehsen.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: help-libidn@gnu.org</p>
<p>Report Debian bugs to: https://bugs.debian.org/ <br/> Libidn2 home page: &lt;https://www.gnu.org/software/libidn/#libidn2&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt;</p>
<p>Packaged by Debian (2.3.8-5) <br/> Copyright © 2011-2025 Simon Josefsson, Tim Ruehsen. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-idn/">idn</a>(1)</p>
<p>The full documentation for <b>idn2</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>idn2</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info idn2</b></dd>
</dl>
<p>should give you access to the complete manual.</p>

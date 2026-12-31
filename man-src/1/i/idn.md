---

title: "idn(1)"
name: "idn"
section: "1"
letter: "i"
url: "/docs/linux/man/1-idn/"
description: "idn – Internationalized Domain Names command line tool"
---

<p>idn – Internationalized Domain Names command line tool</p> <h2>SYNOPSIS</h2>
<pre><code>idn [OPTION]... [STRINGS]...</code></pre><h2>DESCRIPTION</h2>
<p>Internationalized Domain Name (IDN) convert STRINGS, or standard input.</p>
<p>Command line interface to the internationalized domain name library.</p>
<p>All strings are expected to be encoded in the preferred charset used by your locale. Use <b>--debug</b> to find out what this charset is. You can override the charset used by setting environment variable CHARSET.</p>
<p>To process a string that starts with '-', for example '-foo', use '--' to signal the end of parameters, as in: idn <b>--quiet</b> <b>-a</b> <b>--</b> <b>-foo</b></p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit</dd> 
<dt><b>-s</b>, <b>--stringprep</b></dt> 
<dd>Prepare string according to nameprep profile</dd> 
<dt><b>-d</b>, <b>--punycode-decode</b></dt> 
<dd>Decode Punycode</dd> 
<dt><b>-e</b>, <b>--punycode-encode</b></dt> 
<dd>Encode Punycode</dd> 
<dt><b>-a</b>, <b>--idna-to-ascii</b></dt> 
<dd>Convert to ACE according to IDNA (default mode)</dd> 
<dt><b>-u</b>, <b>--idna-to-unicode</b></dt> 
<dd>Convert from ACE according to IDNA</dd> 
<dt><b>--allow-unassigned</b></dt> 
<dd>Toggle IDNA AllowUnassigned flag (default off)</dd> 
<dt><b>--usestd3asciirules</b></dt> 
<dd>Toggle IDNA UseSTD3ASCIIRules flag (default off)</dd> 
<dt><b>--no-tld</b></dt> 
<dd>Don't check string for TLD specific rules Only for <b>--idna-to-ascii</b> and <b>--idna-to-unicode</b></dd> 
<dt><b>-n</b>, <b>--nfkc</b></dt> 
<dd>Normalize string according to Unicode v3.2 NFKC</dd> 
<dt><b>-p</b>, <b>--profile</b>=<i>STRING</i></dt> 
<dd>Use specified stringprep profile instead Valid stringprep profiles: Nameprep iSCSI Nodeprep Resourceprep trace SASLprep</dd> 
<dt><b>--debug</b></dt> 
<dd>Print debugging information</dd> 
<dt><b>--quiet</b></dt> 
<dd>Silent operation</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Simon Josefsson.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: help-libidn@gnu.org</p>
<p>Report Debian bugs to: https://bugs.debian.org/ <br/> GNU Libidn home page: &lt;https://www.gnu.org/software/libidn/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt;</p>
<p>Packaged by Debian (1.44-1) <br/> Copyright © 2026 Simon Josefsson. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>idn</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>idn</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info idn</b></dd>
</dl>
<p>should give you access to the complete manual.</p>

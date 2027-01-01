---

title: "recode(1)"
name: "recode"
section: "1"
letter: "r"
url: "/docs/linux/man/1-recode/"
description: "recode – converts files between character sets"
---

<p>recode – converts files between character sets</p> <h2>SYNOPSIS</h2>
<pre><code>recode [OPTION]... [ [CHARSET] | REQUEST [FILE]... ]</code></pre><h2>DESCRIPTION</h2>
<p>Recode converts files between various character sets and surfaces.</p>
<p>If a long option shows an argument as mandatory, then it is mandatory for the equivalent short option also. Similarly for optional arguments.</p> <h3>Listings:</h3>
<dl> 
<dt><b>-l</b>, <b>--list</b>[=<i>FORMAT</i>]</dt> 
<dd>list one or all known charsets and aliases</dd> 
<dt><b>-k</b>, <b>--known</b>=<i>PAIRS</i></dt> 
<dd>restrict charsets according to known PAIRS list</dd> 
<dt><b>-h</b>, <b>--header[</b>=<i>[LN</i>/]NAME]</dt> 
<dd>write table NAME on stdout using LN, then exit</dd> 
<dt><b>-T</b>, <b>--find-subsets</b></dt> 
<dd>report all charsets being subset of others</dd> 
<dt><b>-C</b>, <b>--copyright</b></dt> 
<dd>display copyright and copying conditions</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h3>Operation modes:</h3>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>explain sequence of steps and report progress</dd> 
<dt><b>-q</b>, <b>--quiet</b>, <b>--silent</b></dt> 
<dd>inhibit messages about irreversible recodings</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>force recodings even when not reversible</dd> 
<dt><b>-t</b>, <b>--touch</b></dt> 
<dd>touch the recoded files after replacement</dd> 
<dt><b>-i</b>, <b>-p</b>, <b>--sequence</b>=<i>STRATEGY</i></dt> 
<dd>ignored for backwards compatibility</dd>
</dl> <h3>Fine tuning:</h3>
<dl> 
<dt><b>-s</b>, <b>--strict</b></dt> 
<dd>use strict mappings; discard untranslatable characters</dd> 
<dt><b>-d</b>, <b>--diacritics</b></dt> 
<dd>convert only diacritics and special characters for HTML/LaTeX/BibTeX</dd> 
<dt><b>-S</b>, <b>--source</b>[=<i>LN</i>]</dt> 
<dd>limit recoding to strings and comments as for LN</dd> 
<dt><b>-c</b>, <b>--colons</b></dt> 
<dd>use colons instead of double quotes for diaeresis</dd> 
<dt><b>-g</b>, <b>--graphics</b></dt> 
<dd>approximate IBMPC rulers by ASCII graphics</dd> 
<dt><b>-x</b>, <b>--ignore</b>=<i>CHARSET</i></dt> 
<dd>ignore CHARSET while choosing a recoding path</dd> 
<dt><b>-I</b>, <b>--prefer-iconv</b></dt> 
<dd>use iconv if possible</dd>
</dl>
<p>Option <b>-l</b> with no FORMAT nor CHARSET list available charsets and surfaces. FORMAT is `decimal', `octal', `hexadecimal' or `full' (or one of `dohf'). Unless DEFAULT_CHARSET is set in environment, CHARSET defaults to the locale dependent encoding, determined by LC_ALL, LC_CTYPE, LANG. With <b>-k</b>, possible before charsets are listed for the given after CHARSET, both being tabular charsets, with PAIRS of the form `BEF1:AFT1,BEF2:AFT2,...' and BEFs and AFTs being codes are given as decimal numbers. LN is some language, it may be `c', `perl' or `po'; `c' is the default.</p>
<p>REQUEST is SUBREQUEST[,SUBREQUEST]...; SUBREQUEST is ENCODING[..ENCODING]... ENCODING is [CHARSET][/[SURFACE]]...; REQUEST often looks like BEFORE..AFTER, with BEFORE and AFTER being charsets. An omitted CHARSET implies the usual charset; an omitted [/SURFACE]... means the implied surfaces for CHARSET; a / with an empty surface name means no surfaces at all. See the manual.</p>
<p>Each FILE is recoded over itself, destroying the original. If no FILE is specified, then act as a filter and recode stdin to stdout.</p> <h2>MAINTAINER</h2>
<p>Maintained by Reuben Thomas &lt;rrt@sc3d.org&gt;.</p> <h2>AUTHOR</h2>
<p>Written by François Pinard &lt;pinard@iro.umontreal.ca&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at https://github.com/rrthomas/recode</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1990-2023 Free Software Foundation, Inc. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>recode</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>recode</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info recode</b></dd>
</dl>
<p>should give you access to the complete manual.</p>

---

title: "natspec(1)"
name: "natspec"
section: "1"
letter: "n"
url: "/docs/linux/man/1-natspec/"
description: "natspec – command line utility to access libnatspec functions"
---

<p> natspec &#8211; command line utility to access libnatspec functions </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>natspec</code> [<code>-c</code>&nbsp;|&nbsp;<code>--codepage</code>] [<code>-f</code>&nbsp;|&nbsp;<code>--fsenc</code>] [<code>--utf8</code>] [<code>--country-id</code>] [<code>--system-locale</code>] [<code>-i</code>&nbsp;|&nbsp;<code>--info</code>] [<code>-a&nbsp;</code><i>encoding</i>&nbsp;|&nbsp;<code>--transl&nbsp;</code><i>encoding</i>] [<code>-v</code>&nbsp;|&nbsp;<code>--verbose</code>] [<code>-s&nbsp;</code><i>operating system</i>&nbsp;|&nbsp;<code>--charset&nbsp;</code><i>operating system</i>]</dt>
<dt> <code>natspec</code> [<code>-h</code>&nbsp;|&nbsp;<code>--help</code> | <code>-V</code>&nbsp;|&nbsp;<code>--version</code>]</dt></dl>
<h2>DESCRIPTION</h2>
<dd>This manual page documents briefly the <code>natspec</code> command. </dd>
<p> This manual page was written for the Debian distribution because the original program does not have a manual page. </p>
<p> <code>natspec</code> is a command line utility to access libnatspec functions.</p>
<h2>OPTIONS</h2>
<p> The program follows the usual GNU command line syntax, with long options starting with two dashes (&quot;-&quot;). A summary of options is included below. </p>
<p> <code>-c</code>, <code>--codepage</code></p>
<dl>
<dd> Print DOS codepage for current locale.</dd></dl>
<p> <code>-f</code>, <code>--fsenc</code></p>
<dl>
<dd> Print filename encoding for current locale.</dd></dl>
<p> <code>--utf8</code></p>
<dl>
<dd> Return 0 if current locale uses UTF-8.</dd></dl>
<p> <code>--country-id</code></p>
<dl>
<dd> Print country ID for DOS.</dd></dl>
<p> <code>--system-locale</code></p>
<dl>
<dd> Print system locale.</dd></dl>
<p> <code>-i</code>, <code>--info</code></p>
<dl>
<dd> Print summary information about current locale.</dd></dl>
<p> <code>-a </code><i>encoding</i>, <code>--transl=</code><i>encoding</i></p>
<dl>
<dd> Transliterate <i>ARGS</i> from <i>encoding</i> to the current encoding and print the result.</dd></dl>
<p> <code>-v</code>, <code>--verbose</code></p>
<dl>
<dd> Be verbose.</dd></dl>
<p> <code>-s </code><i>operating system</i>, <code>--charset=</code><i>operating system</i></p>
<dl>
<dd> Print charset for the <i>operating system</i>. <i>operating system</i> can be one of unix, win, dos, mac.</dd></dl>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Show summary of options.</dd></dl>
<p> <code>-V</code>, <code>--version</code></p>
<dl>
<dd> Show version of program.</dd></dl>
<p> When being called without options, <code>-i</code> is implied.</p>
<h2>ENVIRONMENT</h2>
<p> <code>LC_ALL</code></p>
<dl>
<dd> Used for detecting current locale.</dd></dl>
<h2>AUTHOR</h2>
<p> <code>Andrew Shadoura</code> &lt;bugzilla [at] tut.by&gt;</p>
<dl>
<dd> Wrote this manpage for the Debian system.</dd></dl>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 2009 Andrew O. Shadoura </p>
<p> This manual page was written for the Debian system (and may be used by others). </p>
<p> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Lesser General Public License, Version 2.1 or (at your option) any later version published by the Free Software Foundation. </p>
<p> On Debian systems, the complete text of the GNU Lesser General Public License can be found in /usr/share/common-licenses/LGPL-2.1. </p>

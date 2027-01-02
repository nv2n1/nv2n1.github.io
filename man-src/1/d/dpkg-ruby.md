---
title: "dpkg-ruby(1)"
name: "dpkg-ruby"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpkg-ruby/"
description: "dpkg-ruby – Utility to read a dpkg style db file, dpkg-awk clone"
---

<p>dpkg-ruby – Utility to read a dpkg style db file, dpkg-awk clone</p> <h2>SYNOPSIS</h2>
<pre><code>dpkg-ruby [(-f|--file) filename] [(-d|--debug) ##] [(-s|--sort) list] [(-n|--numeric) list] [(-rs|--rec_sep) ??] '&lt;fieldname&gt;:&lt;regex&gt;' ... -- &lt;out_fieldname&gt; ..</code></pre><h2>DESCRIPTION</h2>
<p><i>dpkg-ruby</i> Parses a dpkg status file(or other similarly formatted file) and outputs the resulting records. It can use regex on the field values to limit the returned records, and it can also be told which fields to output. As another option, it can sort the matched fields.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b><i> filename</i></dt> 
 
<dt><b>--file</b><i> filename</i></dt> 
<dd>The file to parse. The default is /var/lib/dpkg/status.</dd> 
<dt><b>-d</b><i> [#]</i></dt> 
 
<dt><b>--debug</b><i> [#]</i></dt> 
<dd>Each time this is specified, it increased the debug level.</dd> 
<dt><b>-s</b><i> field(s)</i></dt> 
 
<dt><b>--sort</b><i> field(s)</i></dt> 
<dd>A space or comma separated list of fields to sort on.</dd> 
<dt><b>-n</b><i> field(s)</i></dt> 
 
<dt><b>--numeric</b><i> field(s)</i></dt> 
<dd>A space or comma separated list of fields that should be interpreted as numeric in value.</dd> 
<dt><b>-rs</b><i> ??</i></dt> 
 
<dt><b>--rec_sep</b><i> ??</i></dt> 
<dd>Output this string at the end of each output paragraph.</dd> 
<dt><b>-h</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Display some help.</dd> 
<dt><i>fieldname</i></dt> 
<dd>The fields from the file, that are matched with the regex given. The <i>fieldname</i>s are case insensitive.</dd> 
<dt><i>out_fieldname</i></dt> 
<dd>The fields from the file, that are outputted for each record. If the first field listed is begins with <i>^</i>, then the list that follows are fields <i>NOT</i> to be outputted.</dd>
</dl> <h2>BUGS</h2>
<p>Be warned that the author has only a shallow understanding of the dpkg packaging system, so there are probably tons of bugs in this program.</p>
<p>This program comes with no warranties. If running this program causes fire and brimstone to rain down upon the earth, you will be on our own.</p>
<p>This program accesses the dpkg database directly in places, querying for data that cannot be gotten via dpkg.</p>
 <h2>AUTHOR</h2>
<p>Fumitoshi UKAI &lt;ukai@debian.or.jp&gt;. This manual page are based on (or almost copy from :) dpkg-awk(1) manual written by Adam Heath &lt;doogie@debian.org&gt;</p>

---
title: "pmlogbasename(1)"
name: "pmlogbasename"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmlogbasename/"
description: "pmlogbasename – basename of a PCP archive"
---

<p><b>pmlogbasename</b> - basename of a PCP archive</p> <h2>SYNOPSIS</h2>
<pre><code>pmlogbasename [-D debug] name</code></pre><h2>DESCRIPTION</h2>
<p><b>pmlogbasename</b> takes <i>name</i> (usually the name of one of the physical files in a PCP archive) and strips it of any compression suffixes then strips it of any PCP archive component suffixes, then reports the result (the basename of a PCP archive) on standard output.</p>
<p>The compression suffixes known to PCP are: <b>.xz</b>, <b>.lzma</b>, <b>.bz2</b>, <b>.bz</b>, <b>.gz</b>, <b>.Z</b> and <b>.z</b>.</p>
<p>The PCP archive component suffixes are: <b>.meta</b>, <b>.index</b> and <b>.</b><i>&lt;n&gt;</i> for any integer <i>&lt;n&gt;</i>.</p>
<p>For the most part the stripping is purely textual and is done without tests for the existence of any of the associated files, although if <i>name</i> does not match the pattern of a valid file name for a PCP archive then the output is <i>name</i> without any stripping.</p>
<p>The one exception is when <i>name</i> ends with <i>.N</i> where <i>N</i> is a sequence of 1 or more digits, in which case an ambiguity occurs. For example consider <i>name</i> to be <b>20241125.05.48</b>, where this could mean the archive basename is really <b>20241125.05.48</b> or it could mean this refers to volume <b>48</b> of the archive basename <b>20241125.05</b>. In the former case, the file <i>name</i><b>.meta</b> (or one of the compressed versions of this) should exist and <i>pmlogbasename</i> probes the filesystem to determine if such a file exists.</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmlogbasename</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl0</td> <td>report the name of each file that exists and potentially matches <i>name</i></td> </tr> <tr> <td style="border-right-style: solid;">appl1</td> <td>report the name of each file that does <b>not</b> exist but was probed looking for matches with <i>name</i></td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) and <b>LOGARCHIVE</b>(5).</p>

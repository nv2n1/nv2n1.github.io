---
title: "amreindex(8)"
name: "amreindex"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amreindex/"
description: "amreindex – re-index tapes or specific dump"
---

<p>amreindex – re-index tapes or specific dump</p> <h2>SYNOPSIS</h2>
<p>amreindex [--timestamp|-t timestamp] [--verbose] [-o configoption...] config</p><p>amreindex [--verbose] [--exact-match] [-o configoption...] config [hostname [ disk [ date [ hostname [...] ] ] ]]</p><h2>DESCRIPTION</h2>
<p><b>Amreindex</b> reindex Amanda dump images by reading them from storage volume(s) and passing it to the application for reindexing.</p>
<p><b>Amreindex</b> works in two different ways, it can works on all dumps of a single run or for a list of specified dumps.</p>
<p>It reindex the dumps speficied on the command line or it reindex all dumps from the run specified by the timestamp (or latest run if no timestamp specified).</p>
<p>If a changer is available, it is used to load the required tapes. Otherwise, the application interactively requests the tapes.</p>
<p>Not all applications support reindexing.</p>
<p>See the &quot;<b>CONFIGURATION OVERRIDE</b>&quot; section in <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8) for information on the -o option.</p> <h2>EXAMPLE</h2>
<pre># reindex the most recent dump
amreindex MYCONFIG
# reindex all dumps of a specific run
amreindex MYCONFIG --timestamp 20121108013001
# reindex a specific dump
amreindex MYCONFIG localhost /boot 20131108013001</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b>amreindex</b>(8)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHOR</h2>
<p><b>Ian Turner</b> &lt;ian@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>

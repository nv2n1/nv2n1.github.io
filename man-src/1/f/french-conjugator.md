---
title: "french-conjugator(1)"
name: "french-conjugator"
section: "1"
letter: "f"
url: "/docs/linux/man/1-french-conjugator/"
description: "french-conjugator – conjugate French verbs"
---

<p>french-conjugator – conjugate French verbs</p> <h2>SYNOPSIS</h2>
<pre><code>echo aimer | french-conjugator &gt; result.txt</code></pre><h2>DESCRIPTION</h2>
<p><b>french-conjugator</b> reads the infinitive form of French verbs from the command line or from standard input and writes (to standard output) the complete conjugation of those verbs, if they are known.</p>
<p>The standard input is not read if verbs are passed as command-line arguments.</p>
<p>Each mode and tense is introduced by a line that starts with a hyphen and a space, and ends with a colon. The mode and tense in that line are always in English, regardless of the user's current locale. (This is meant to facilitate automatic parsing of the output. For a French user interface, see the GNOME application and applet.) The conjugation is ended with a line that only contains a hyphen. If the given verb is unknown or not in the infinitive form, only this line is written.</p>
<p>The command flushes its output buffer after finishing each answer. This allows the command to be easily called from another program through two pipes.</p>
<p>The command starts by loading its database from XML files (stored typically in /usr/share/verbiste-0.1). This takes some time, so it is a good idea to have the command answer many requests instead of running it for each request.</p>
<p>The verbiste library's source archive contains Perl and Java example programs that illustrate this technique.</p>
<p>There must not be any leading or trailing white spaces on the lines read by the command.</p>
<p>In the <b>past participle</b> tense, four lines are written: they correspond in order to the masculine singular, masculine plural, feminine singular and feminine plural.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>display a help page and exit</dd> 
<dt><b>--version</b></dt> 
<dd>display version information and exit</dd> 
<dt><b>--lang=L</b></dt> 
<dd>select the language to use (<b>fr</b> for French or <b>it</b> for Italian); French is the default language</dd> 
<dt><b>--mode=M</b></dt> 
<dd>only display mode <b>M</b>, where <b>M</b> can be <b>infinitive</b>, <b>indicative</b>, <b>conditional</b>, <b>subjunctive</b>, <b>imperative</b> or <b>participle</b> (<b>M</b> can also be a comma-separated list of modes)</dd> 
<dt><b>--tense=T</b></dt> 
<dd>only display tense <b>T</b>, where <b>T</b> can be <b>present</b>, <b>past</b>, <b>imperfect</b> or <b>future</b> (<b>T</b> can also be a comma-separated list of tenses)</dd> 
<dt><b>--pronouns</b></dt> 
<dd>show the pronouns</dd> 
<dt><b>--all-infinitives</b></dt> 
<dd>print the infinitive form of all the verbs in the knowledge base, one per line, unsorted; other command-line arguments are ignored</dd> 
<dt><b>--data-dir=D</b></dt> 
<dd>Get the XML data files from directory D instead of the default one.</dd>
</dl> <h2>EXAMPLES</h2>
<p>$ french-conjugator aimer <br/> - infinitive present: <br/> aimer <br/> - indicative present: <br/> aime <br/> aimes <br/> aime <br/> aimons <br/> aimez <br/> aiment <br/> - indicative imperfect: <br/> aimais <br/> aimais <br/> aimait <br/> [...] <br/> - participle past: <br/> aimé <br/> aimés <br/> aimée <br/> aimées <br/> -</p> <h2>LICENSE</h2>
<p>This program is free software; you may redistribute it under the terms of the GNU General Public License. This program has absolutely no warranty.</p> <h2>AUTHOR</h2>
<p>See the verbiste(3) manual page.</p> <h2>BUGS</h2>
<p>See the verbiste(3) manual page.</p> <h2>SEE ALSO</h2>
<p>verbiste(3), french-deconjugator(1).</p>

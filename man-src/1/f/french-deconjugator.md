---
title: "french-deconjugator(1)"
name: "french-deconjugator"
section: "1"
letter: "f"
url: "/docs/linux/man/1-french-deconjugator/"
description: "french-deconjugator – analyze conjugated French verbs"
---

<p>french-deconjugator – analyze conjugated French verbs</p> <h2>SYNOPSIS</h2>
<pre><code>echo aimé | french-deconjugator &gt; result.txt</code></pre><h2>DESCRIPTION</h2>
<p><b>french-deconjugator</b> reads conjugated French verbs from the command line or from standard input and writes (to standard output) the verb's <b>infinitive</b> form, the <b>mode</b> (infinitive, indicative, conditional, subjunctive, imperative or participle), the <b>tense</b> (present, past, imperfect, future), the <b>person</b> (1, 2 or 3, while 0 is used for the present participle tense, and 4 and 5 are used in the past participle tense), and the <b>number</b> (singular or plural). These fields are separated by a comma and a space.</p>
<p>The standard input is not read if verbs are passed as command-line arguments.</p>
<p>By convention, persons 4 and 5 are used in the <b>past participle</b> tense to indicate the gender: 4 means masculine (e.g., &quot;aimé&quot; or &quot;aimés&quot;) and 5 means feminine (e.g., &quot;aimée&quot; or &quot;aimées&quot;).</p>
<p>A single conjugated form can correspond to more than one mode, tense and person. In this case, each alternative is written on its own line.</p>
<p>In all cases, the end of the answer is marked by an empty line. If the word is unknown, only this empty line is written. The names for the mode, tense and number are always in English. (This is meant to facilitate automatic parsing of the output. For a French user interface, see the GNOME application and applet.)</p>
<p>The command flushes its output buffer after finishing each answer. This allows the command to be easily called from another program through two pipes.</p>
<p>The command starts by loading its database from XML files (stored typically in /usr/share/verbiste-0.1). This takes some time, so it is a good idea to have the command answer many requests instead of running it for each request.</p>
<p>The verbiste library's source archive contains Perl and Java example programs that illustrate this technique.</p>
<p>This commands expects to read Latin-1 characters and writes Latin-1 characters. There must not be any leading or trailing white spaces on the lines read by the command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>display a help page and exit</dd> 
<dt><b>--version</b></dt> 
<dd>display version information and exit</dd> 
<dt><b>--lang=L</b></dt> 
<dd>select the language to use (<b>fr</b> for French or <b>it</b> for Italian); French is the default language</dd> 
<dt><b>--all-infinitives</b></dt> 
<dd>print the infinitive form of all the verbs in the knowledge base, one per line, unsorted; other command-line arguments are ignored</dd> 
<dt><b>--data-dir=D</b></dt> 
<dd>Get the XML data files from directory D instead of the default one.</dd>
</dl> <h2>EXAMPLES</h2>
<p>$ french-deconjugator aimé <br/> aimer, participle, past, 0, singular</p>
<p>$ echo -ne 'a\nplu\nété\n' | french-deconjugator <br/> avoir, indicative, present, 3, singular</p>
<p>plaire, participle, past, 0, singular <br/> pleuvoir, participle, past, 0, singular</p>
<p>être, participle, past, 0, singular</p>
 <h2>LICENSE</h2>
<p>This program is free software; you may redistribute it under the terms of the GNU General Public License. This program has absolutely no warranty.</p> <h2>AUTHOR</h2>
<p>See the verbiste(3) manual page.</p> <h2>BUGS</h2>
<p>See the verbiste(3) manual page.</p> <h2>SEE ALSO</h2>
<p>verbiste(3), french-conjugator(1).</p>

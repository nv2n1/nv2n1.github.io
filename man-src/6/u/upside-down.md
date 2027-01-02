---
title: "upside-down(6)"
name: "upside-down"
section: "6"
letter: "u"
url: "/docs/linux/man/6-upside-down/"
description: "upside-down – assorted text filters"
---

<p>ken, b1ff, censor, chef, cockney, eleet, fanboy, fudd, jethro, jibberish, jive, kenny, kraut, ky00te, nethackify, newspeak, nyc, pirate, rasterman, scottish, spammer, scramble, studly, uniencode, upside-down - assorted text filters</p> <h2>SYNOPSIS</h2>
<p>$SHELL | chef</p><p>newspeak &lt; thesis.tex &gt; newthesis.tex</p><p>eleet | wall # b1ff works well too</p><p>b1ff | ircII | censor</p><h2>DESCRIPTION</h2>
<p>All of these programs are filters to do all sorts of strange things to text. No personal, racial, religious or societal slurs are intended. For amusement only.</p>
<p>All the filters read input from stdin, change it, and write the filtered text to stdout. Some filters also support reading from files and writing to stdout.</p>
<dl> 
<dt>b1ff</dt> 
<dd>The B1FF filter</dd> 
<dt>lolcat</dt> 
<dd>As seen in internet gifs everywhere.</dd> 
<dt>cockney</dt> 
<dd>Cockney English</dd> 
<dt>chef</dt> 
<dd>convert English on stdin to Mock Swedish on stdout</dd> 
<dt>eleet</dt> 
<dd>K3wl hacker slang</dd> 
<dt>fanboy</dt> 
<dd>Speak like a fanboy. Filters out extraneous words and focuses on the words fans use. By default, it will speak like a fan of git/Linus/linux development. To change this, pass as parameters the words that the fanboy typically uses. Alternatively, pass the name of a topic that typically has fanboys to use a predefined word list.</dd> 
<dt>fudd</dt> 
<dd>Elmer Fudd</dd> 
<dt>jethro</dt> 
<dd>Hillbilly text filter</dd> 
<dt>jive</dt> 
<dd>Jive English</dd> 
<dt>jibberish</dt> 
<dd>Runs text through a random selection of the rest of the filters, to make really weird output.</dd> 
<dt>ken</dt> 
<dd>English into Cockney, featuring (dubious) rhyming slang for a lot of computer terminology.</dd> 
<dt>kraut</dt> 
<dd>Generates text with a bad German accent.</dd> 
<dt>kenny</dt> 
<dd>Generates text as spoken by Kenny on South Park.</dd> 
<dt>ky00te</dt> 
<dd>This program places a very cute (and familiar to FurryMuck fans) accent on any text file.</dd> 
<dt>nethackify</dt> 
<dd>Wiped out text like can be found in nethack.</dd> 
<dt>newspeak</dt> 
<dd>A-la-1984</dd> 
<dt>censor</dt> 
<dd>CDA-ize text</dd> 
<dt>nyc</dt> 
<dd>Brooklyn English</dd> 
<dt>pirate</dt> 
<dd>Talk like a pirate.</dd> 
<dt>rasterman</dt> 
<dd>Makes text look like it came from the keyboard of Carsten Haitzler.</dd> 
<dt>scottish</dt> 
<dd>Fake scottish (dwarven) accent filter, inspired by the character &quot;Durkon&quot; from Order of the Stick.</dd> 
<dt>spammer</dt> 
<dd>Turns honest text into something that is liable to be flagged as spam.</dd> 
<dt>scramble</dt> 
<dd>Scramble the &quot;inner&quot; letters of each word in the input into a random order. The resulting text is still strangely readable.</dd> 
<dt>studly</dt> 
<dd>Studly caps.</dd> 
<dt>uniencode</dt> 
<dd>Use glorious unicode to the fullest possible extent. As seen previously in many man pages.</dd> 
<dt>upside-down</dt> 
<dd>Flips text upside down. Stand on your head and squint to read the output.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Other filters:</p>
<dl> 
<dt><b>pig</b></dt> 
<dd>From the bsdgames package, pig converts text to pig latin.</dd> 
<dt><b>dog --oog</b></dt> 
<dd>From the dog package, dog can also function as a filter, converting text to OOG-speak.</dd>
</dl> <h2>AUTHORS</h2>
<p>The eleet, upside-down, chef, b1ff, and censor filters were written by Joey Hess &lt;joey@kitenet.net&gt;. Daniel V Klein &lt;dvk@lonewolf.com&gt; wrote the cockney, jive, and nyc filters. jibberish is by Raul Miller &lt;rdm@test.legislate.com&gt;, jethro is by Duane Paulson &lt;ci922@cleveland.freenet.edu&gt;, rasterman is by Zachary Beane, ken is by Stephen K Mulrine &lt;skm@eqsn.net&gt;, newspeak is by Jamie Zawinski &lt;jwz@jwz.org&gt;, studly is by Nick Phillips &lt;nwp@lemon-computing.com&gt;, Gurkan Sengun &lt;gurkan@linuks.mine.nu&gt; wrote nethackify, Dougal Campbell &lt;dougal@gunters.org&gt; wrote pirate, kraut is by John Sparks, scottish by Adam Borowski, Kenny is by Christian Garbs and Alan Eldridge, and scramble by Andrew J. Buehler.</p>

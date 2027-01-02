---
title: "unsort(1)"
name: "unsort"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unsort/"
description: "unsort – reorder lines in a file in semirandom ways"
---

<p><code>unsort</code> – reorder lines in a file in semirandom ways</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>unsort</code></td> <td>[<code>-hvrpncmMsz0l</code>] [<code>--help</code>] [<code>--version</code>] [<code>--random</code>] [<code>--heuristic</code>] [<code>--identity</code>] [<code>--filenames</code><var>[=profile]</var>] [<code>--separator</code> <var>sep</var>] [<code>--concatenate</code>] [<code>--merge</code>] [<code>--merge-random</code>] [<code>--seed</code> <var>integer</var>] [<code>--zero-terminated</code>] [<code>--null</code>] [<code>--linefeed</code>] [<var>file</var> ...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>unsort</code> prints the lines in the input files (or standard input) in semi-random order. Available algorithms are a Mersenne Twister based PRNG and a heuristic algorithm that aims to create a subjective even distribution.</p> <h3>Command line options</h3>
<dl> 
<dt><code>-h,</code> <code>--help</code></dt> 
<dd>Display a concise summary of the available options and argument syntax.</dd> 
<dt><code>-v,</code> <code>--version</code></dt> 
<dd>Display version and copyright information.</dd> 
<dt><code>-r,</code> <code>--random</code></dt> 
<dd>Use the Mersenne Twister based randomization algorithm.</dd> 
<dt><code>-p,</code> <code>--heuristic</code></dt> 
<dd>Use the heuristic “shuffling” algorithm which permutes the lines in such a way that they're spread more or less evenly in the output. This is the default.</dd> 
<dt><code>-n,</code> <code>--identity</code></dt> 
<dd>Do not reorder lines in the input. Useful if you just want to merge the files.</dd> 
<dt><code>-f,</code> <code>--filenames</code><var>[=profile]</var></dt> 
<dd>Assumes the input has a structure similar to filenames and apply randomization seperately to each directory level. <p>An example would be a list of mp3 files where the top level is the genre, the second level is the name of the artist and the third level is the name of the album. The <code>--filenames</code> option allows you to randomize the list with different randomization strategies for each of the artist, album and track levels.</p> <p>Two types of randomization are supported: simple and proportional. Simple randomization picks one entry from each directory at that level in a round-robin fashion. If one directory contains fewer entries than the others, it will run out and stop appearing at some point before the end of the output.</p> <p>Proportional randomization will spread the directory entries evenly over the output.</p> <p>The <var>profile</var> argument can be used to specify which randomization types to use. It is a concatenation of the randomization types to use for each level. Use <var>1</var> for simple randomization and <var>n</var> for proportional randomization. If the input has more levels than specified, the last character determines the randomization type for all subsequent levels.</p> <p>For example, <code>--filenames</code>=<var>n1n</var> means: use proportional randomization for the genre, use simple randomization for the artists and use proportional randomization again for the album names and all levels below that.</p> </dd> 
<dt><code>-S,</code> <code>--separator</code> <var>sep</var></dt> 
<dd>The directory separator to use with <code>-f</code>. Defaults to ‘/’.</dd> 
<dt><code>-r,</code> <code>--concatenate</code></dt> 
<dd>Concatenate all input files then apply the shuffling algorithm to the result as a whole.</dd> 
<dt><code>-m,</code> <code>--merge</code></dt> 
<dd>Shuffle all input files seperately then merge the result. Equal-sized files will be merged in the order in which they appear on the command line.</dd> 
<dt><code>-M,</code> <code>--merge-random</code></dt> 
<dd>Shuffle all input files seperately then merge the result. Equal-sized files will be merged in random order. This is the default.</dd> 
<dt><code>-s,</code> <code>--seed</code> <var>integer</var></dt> 
<dd>Use this integer as a seed, instead of random data from the environment.</dd> 
<dt><code>-z,</code> <code>--zero-terminated,</code> <code>-0,</code> <code>--null</code></dt> 
<dd>Lines are terminated with a \0 character.</dd> 
<dt><code>-l,</code> <code>--linefeed</code></dt> 
<dd>Lines are terminated with a \n character. This is the default.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-sort/">sort</a>(1)</p>

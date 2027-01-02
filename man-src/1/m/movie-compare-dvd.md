---
title: "movie-compare-dvd(1)"
name: "movie-compare-dvd"
section: "1"
letter: "m"
url: "/docs/linux/man/1-movie-compare-dvd/"
description: "movie-compare-dvd – Test whether a burn was successful"
---

<p><b>movie-compare-dvd</b> - Test whether a burn was successful</p> <h2>SYNOPSIS</h2>
<pre><code>movie-compare-dvd directory1_to_check directory2_to_check</code></pre><h2>DESCRIPTION</h2>
<p>This program takes two directory names and compares all the files in the two directories with each other. I personally use this program to compare the files on a freshly burnt DVD with the originals, but the program can compare any two directories for differences.</p>
<p>The program takes into account that files might be named slightly differently in the different directories. Currently, it takes into account that lowercase and uppercase letters should be treated as being the same, and the underscore and minus signs are treated equally.</p> <h2>DIAGNOSTICS</h2>
<p>The program will report &quot;<i>The files are the same</i>&quot; if the directories are equal.</p>
<p>The program will report &quot;<i>The files are NOT the same</i>&quot; if the directories are not the same and will report the differences in diff-style output. In this case, the program will exit with a non-zero exit code.</p> <h2>EXAMPLE</h2>
<dl> 
<dt>The command line that I use most often is:</dt> 

<dd><b>movie-compare-dvd</b> <i>dvd_buffer_directory</i> <i>/dvdmount</i></dd></dl> <h2>SEE ALSO</h2>
<p><b>videotrans</b>(1), <b>movie-title</b>(1), <b>movie-make-title</b>(1), <b>movie-make-title-simple</b>(1), <b>movie-rip-epg.data</b>(1), <b>movie-to-dvd</b>(1)</p> <h2>AUTHOR</h2>
<p>The author is Sven Berkvens-Matthijsse (sven@berkvens.net). Please send any project related e-mail to <b>videotrans@berkvens.net</b>.</p> <h2>BUGS</h2>
<p>None known. Please report any bugs to <b>videotrans@berkvens.net</b>!</p>

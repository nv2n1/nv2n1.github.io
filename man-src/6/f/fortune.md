---
title: "fortune(6)"
name: "fortune"
section: "6"
letter: "f"
url: "/docs/linux/man/6-fortune/"
description: "fortune – print a random, hopefully interesting, adage"
---

<p>fortune – print a random, hopefully interesting, adage</p> <h2>SYNOPSIS</h2>
<pre><code>fortune [-acefilosuw] [-n length] [ -m pattern] [[n%] file/dir/all]</code></pre><h2>DESCRIPTION</h2>
<p>When <b>fortune</b> is run with no arguments it prints out a random epigram. Epigrams are divided into several categories, where each category is sub-divided into those which are potentially offensive and those which are not.</p> <h3>Options</h3>
<p>The options are as follows:</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>Choose from all lists of maxims, both offensive and not. (See the <b>-o</b> option for more information on offensive fortunes.)</dd> 
<dt><b>-c</b></dt> 
<dd>Show the cookie file from which the fortune came.</dd> 
<dt><b>-e</b></dt> 
<dd>Consider all fortune files to be of equal size (see discussion below on multiple files).</dd> 
<dt><b>-f</b></dt> 
<dd>Print out the list of files which would be searched, but don't print a fortune.</dd> 
<dt><b>-l</b></dt> 
<dd>Long dictums only. See <b>-n</b> on how ``long'' is defined in this sense.</dd> 
<dt><b>-m </b><i>pattern</i></dt> 
<dd>Print out all fortunes which match the basic regular expression <i>pattern</i>. The syntax of these expressions depends on how your system defines <b><a href="/docs/linux/man/3-re_comp/">re_comp</a></b>(3) or <b><a href="/docs/linux/man/3-regcomp/">regcomp</a></b>(3), but it should nevertheless be similar to the syntax used in <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1).  </dd>
</dl>
<p>The fortunes are output to standard output, while the names of the file from which each fortune comes are printed to standard error. Either or both can be redirected; if standard output is redirected to a file, the result is a valid fortunes database file. If standard error is <i>also</i> redirected to this file, the result is <i>still valid</i>, <b>but there will be ``bogus''</b> <b>fortunes</b>, i.e. the filenames themselves, in parentheses. This can be useful if you wish to remove the gathered matches from their original files, since each filename-record will precede the records from the file it names.</p>
<dl> 
<dt><b>-n </b><i>length</i></dt> 
<dd>Set the longest fortune length (in characters) considered to be ``short'' (the default is 160). All fortunes longer than this are considered ``long''. Be careful! If you set the length too short and ask for short fortunes, or too long and ask for long ones, fortune goes into a never-ending thrash loop.</dd> 
<dt><b>-o</b></dt> 
<dd>Choose only from potentially offensive aphorisms. The -o option is ignored if a fortune directory is specified. <p><b>Please, please, please request a potentially</b> <b>offensive fortune if and only if</b> <b>you believe, deep in your heart,</b> <b>that you are willing to be</b> <b>offended. (And that you'll just quit</b> <b>using</b> -o <b>rather</b> <b>than give us grief about it,</b> <b>okay?)</b></p>  </dd>
</dl>
<p>... let us keep in mind the basic governing philosophy of The Brotherhood, as handsomely summarized in these words: we believe in healthy, hearty laughter -- at the expense of the whole human race, if needs be. Needs be.</p><p>--H. Allen Smith, &quot;Rude Jokes&quot;</p> <dl> 
<dt><b>-s</b></dt> 
<dd>Short apothegms only. See <b>-n</b> on which fortunes are considered ``short''.</dd> 
<dt><b>-i</b></dt> 
<dd>Ignore case for <i>-m</i> patterns.</dd> 
<dt><b>-w</b></dt> 
<dd>Wait before termination for an amount of time calculated from the number of characters in the message. This is useful if it is executed as part of the logout procedure to guarantee that the message can be read before the screen is cleared.</dd> 
<dt><b>-u</b></dt> 
<dd>Don't translate UTF-8 fortunes to the locale when searching or translating.</dd>
</dl>
<p>The user may specify alternate sayings. You can specify a specific file, a directory which contains one or more files, or the special word <i>all</i> which says to use all the standard databases. Any of these may be preceded by a percentage, which is a number <i>n</i> between 0 and 100 inclusive, followed by a <i>%</i>. If it is, there will be a <i>n</i> percent probability that an adage will be picked from that file or directory. If the percentages do not sum to 100, and there are specifications without percentages, the remaining percent will apply to those files and/or directories, in which case the probability of selecting from one of them will be based on their relative sizes.</p>
<p>As an example, given two databases <i>funny</i> and <i>not-funny</i>, with <i>funny</i> twice as big (in number of fortunes, not raw file size), saying</p> <p><b>fortune</b> <i>funny not-funny</i></p>
<p>will get you fortunes out of <i>funny</i> two-thirds of the time. The command</p><p><b>fortune</b> 90% <i>funny</i> 10% <i>not-funny</i></p>
<p>will pick out 90% of its fortunes from <i>funny</i> (the ``10% not-funny'' is unnecessary, since 10% is all that's left).</p><p>The <b>-e</b> option says to consider all files equal; thus</p> <p><b>fortune -e</b> <i>funny not-funny</i></p>
<p>is equivalent to</p><p><b>fortune</b> 50% <i>funny</i> 50% <i>not-funny</i></p>
 <h2>FILES</h2>
<p>Note: these are the defaults as defined at compile time.</p>

<dl> 
<dt><i>/usr/share/games/fortunes</i></dt> 
<dd>Directory for innoffensive fortunes.</dd> 
<dt><i>/usr/share/games/fortunes/off</i></dt> 
<dd>Directory for offensive fortunes.</dd>
</dl>
<p>If a particular set of fortunes is particularly unwanted, there is an easy solution: delete the associated <i>.dat</i> file. This leaves the data intact, should the file later be wanted, but since <b>fortune</b> no longer finds the pointers file, it ignores the text file.</p> <h2>BUGS</h2>
<p>The supplied fortune databases have been attacked, in order to correct orthographical and grammatical errors, and particularly to reduce redundancy and repetition and redundancy. But especially to avoid repetitiousness. This has not been a complete success. In the process, some fortunes may also have been lost.</p>
<p>The fortune databases are now divided into a larger number of smaller files, some organized by format (poetry, definitions), and some by content (religion, politics). There are parallel files in the main directory and in the offensive files directory (e.g., fortunes/definitions and fortunes/off/definitions). Not all the potentially offensive fortunes are in the offensive fortunes files, nor are all the fortunes in the offensive files potentially offensive, probably, though a strong attempt has been made to achieve greater consistency. Also, a better division might be made.</p>
<p>When passing files to fortune, directories must be specified by absolute pathnames, and filenames starting with a dot are ignored. See: http://bugs.debian.org/cgi-bin/bugreport.cgi?bug=241888</p> <h2>HISTORY</h2>
<p>This version of fortune is based on the NetBSD fortune 1.4, but with a number of bug fixes and enhancements.</p>
<p>The original fortune/strfile format used a single file; strfile read the text file and converted it to null-delimited strings, which were stored after the table of pointers in the .dat file. By NetBSD fortune 1.4, this had changed to two separate files: the .dat file was only the header (the table of pointers, plus flags; see <i>strfile.h</i>), and the text strings were left in their own file. The potential problem with this is that text file and header file may get out of synch, but the advantage is that the text files can be easily edited without resorting to unstr, and there is a potential savings in disk space (on the assumption that the sysadmin kept both .dat file with strings and the text file).</p>
<p>Many of the enhancements made over the NetBSD version assumed a Linux system, and thus caused it to fail under other platforms, including BSD. The source code has since been made more generic, and currently works on SunOS 4.x as well as Linux, with support for more platforms expected in the future. Note that some bugs were inadvertently discovered and fixed during this process.</p>
<p>At a guess, a great many people have worked on this program, many without leaving attributions.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-re_comp/">re_comp</a></b>(3), <b><a href="/docs/linux/man/3-regcomp/">regcomp</a></b>(3), <b><a href="/docs/linux/man/1-strfile/">strfile</a></b>(1), <b><a href="/docs/linux/man/1-unstr/">unstr</a></b>(1)</p>

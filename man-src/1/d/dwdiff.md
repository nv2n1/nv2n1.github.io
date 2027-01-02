---
title: "dwdiff(1)"
name: "dwdiff"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dwdiff/"
description: "dwdiff – a delimited word diff program"
---

<p>dwdiff – a delimited word diff program</p> <h2>SYNOPSIS</h2>
<pre><code>dwdiff [OPTIONS] OLD FILE NEW FILE
dwdiff [OPTIONS] --diff-input [DIFF FILE]</code></pre><h2>DESCRIPTION</h2>
<p><b>dwdiff</b> is a <b>diff</b> program that operates at the word level instead of the line level. It is different from <b>wdiff</b> in that it allows the user to specify what should be considered whitespace, and in that it takes an optional list of characters that should be considered delimiters. Delimiters are single characters that are treated as if they are words, even when there is no whitespace separating them from preceding words or delimiters. <b>dwdiff</b> is mostly command-line compatible with <b>wdiff</b>. Only the --autopager, --terminal and --avoid-wraps options are not supported.</p>
<p>The default output from <b>dwdiff</b> is the new text, with the deleted and inserted parts annotated with markers. Command line options are available to change both what is printed, and the markers.</p> <h2>OPTIONS</h2>
<p><b>dwdiff</b> accepts the following options (Note that all strings will first be escape expanded. All standard \-escapes are supported, as well as \u and \U Unicode escapes):</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a short help message.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print version and copyright information.</dd> 
<dt><b>-d</b> <i>delimiters</i>, <b>--delimiters</b>=<i>delimiters</i></dt> 
<dd>Specify a list of characters to be used as delimiters. The default is empty.</dd> 
<dt><b>-P</b>, <b>--punctuation</b></dt> 
<dd>Use punctuation characters as delimiters. The exact set of punctuation characters depends on the current locale.</dd> 
<dt><b>-W</b> <i>whitespace</i>, <b>--white-space</b>=<i>whitespace</i></dt> 
<dd>Specify a list of characters to be used as whitespace. The default set of whitespace characters depends on the current locale.</dd> 
<dt><b>-u</b>, <b>--diff-input</b></dt> 
<dd>Interpret the input as the output from <b>diff</b> in the Unified Diff format (usually produced by <b>diff -u</b>). In this case only one input file is allowed. This option allows reformating diff output with <b>dwdiff</b>, and is useful for example to post-process the output of <b>svn diff</b>.</dd> 
<dt><b>-1</b>, <b>--no-deleted</b></dt> 
<dd>Suppress printing of words deleted from the first file.</dd> 
<dt><b>-2</b>, <b>--no-inserted</b></dt> 
<dd>Suppress printing of words inserted in the second file.</dd> 
<dt><b>-3</b>, <b>--no-common</b></dt> 
<dd>Suppress printing of words common to both files.</dd> 
<dt><b>-L</b>[<i>width</i>], <b>--line-numbers</b>[=<i>width</i>]</dt> 
<dd>Show line numbers at the start of each line. The line numbers displayed are the line number in the old file and the line number in the new file respectively. The optional <i>width</i> argument is the minimum number of positions per line number.</dd> 
<dt><b>-C</b><i>num</i>, <b>--context</b>=<i>num</i></dt> 
<dd>Show <i>num</i> lines of context before and after each changes. A line with only -- is printed between blocks of changes.</dd> 
<dt><b>-s</b>, <b>--statistics</b></dt> 
<dd>Print statistics when done. The numbers printed include the number of words from in both files, the number of deleted words, the number of inserted words, and the number of changed words. The number of changed words is counted as the number of words that are removed from the first file, and the number of words that replace them from the second file. All of these numbers are also expressed as a percentage of the total number of words in the file the words came from.</dd> 
<dt><b>-i</b>, <b>--ignore-case</b></dt> 
<dd>Ignore differences in case when comparing words. This option is only available if the diff program that is called provides it.</dd> 
<dt><b>-I</b>, <b>--ignore-formatting</b></dt> 
<dd>Ignore differences in formatting of characters. This option switches to using the Unicode compatibility decomposition instead of the canonical decomposition. The compatibility decomposition discards formatting information. For example, the ligature fi will be decomposed into two separate characters for the purposes of comparison. However, also super- and subscript will be regarded equal as well as different rotations of the same character.</dd> 
<dt><b>-c</b>[<i>spec</i>], <b>--color</b>[=<i>spec</i>]</dt> 
<dd>Color mode. The optional <i>spec</i> can be used to customize the colors. <i>spec</i> consists of [<i>delete</i>],[<i>insert</i>]. If either is omited it will be set to its default color (bright red or bright green respectively). Both parts of the <i>spec</i> consist of [<i>foreground</i>][:<i>background</i>]. To obtain a list of permissible color names, use the word ``list'' as <i>spec</i>. Alternatively, you can specify any escape sequence to set attributes as a color by prepending <i>e:</i>.</dd>
<dd>The standard markers for the begin and end of deleted and inserted text are suppressed, but any markers specified on the command line will still be printed.</dd></dl>
<dl> 
<dt><b>-l</b>, <b>--less-mode</b></dt> 
<dd>As -p but also overstrike deleted whitespace.</dd> 
<dt><b>-p</b>, <b>--printer</b></dt> 
<dd>Use overstriking with an underscore and bold text to emphasize changes. This is implemented by first printing the underscore or a duplicate of the character to be printed, followed by a backspace, followed by the character. On regular terminals you won't see any effect. The <b><a href="/docs/linux/man/1-less/">less</a></b>(1) command will however show underlined and bold text.</dd>
<dd>The standard markers for the begin and end of deleted and inserted text are suppressed, but any markers specified on the command line will still be printed.</dd></dl>
<dl> 
<dt><b>-m</b><i>num</i>, <b>--match-context</b>=<i>num</i></dt> 
<dd>Use <i>num</i> words of context before and after words for matching. Words in the old text will then only match words in the new text if words surrounding them are also equal. This improves the output for <b>dwdiff</b> for large changes with frequently occurring words. However, using context requires more disk space and more processing time. The default value is 1. Set this option to 0 to revert to the pre 1.5 behavior.</dd> 
<dt><b>--aggregate-changes</b></dt> 
<dd>Allow multiple close changes to be treated as one change, if context words are used (see <b>--match-context</b>). This option reduces the processing time as the changes reported by the <b>diff</b> program are not post-processed to give more precise results.</dd> 
<dt><b>-A</b> <i>algorithm</i>, <b>--algorithm</b>=<i>algorithm</i></dt> 
<dd>Select the algorithm to be used for determining differences. There are three possible values for <i>algorithm</i>: <i>best</i>, which tries to find the minimal set of changes, <i>normal</i>, which trades some optimality for speed, and <i>fast</i>, which assumes that the input is large and contains few changes. By default the <i>normal</i> algorithm is used.</dd> 
<dt><b>-S</b>[<i>marker</i>], <b>--paragraph-separator</b>[=<i>marker</i>]</dt> 
<dd>Show insertion or deletion of blocks of lines with only whitespace characters. A special marker is inserted into the output to indicate these blocks. The default marker is --.</dd> 
<dt><b>--wdiff-output</b></dt> 
<dd>Create <b>wdiff</b> compatible output. The <b>dwdiff</b> program uses a different output algorithm, which provides a more intuitive output.</dd> 
<dt><b>-w</b> <i>string</i>, <b>--start-delete</b>=<i>string</i></dt> 
<dd>Specify a string to mark begin of deleted text. The default is [-.</dd> 
<dt><b>-x</b> <i>string</i>, <b>--stop-delete</b>=<i>string</i></dt> 
<dd>Specify a string to mark end of deleted text. The default is -].</dd> 
<dt><b>-y</b> <i>string</i>, <b>--start-insert</b>=<i>string</i></dt> 
<dd>Specify a string to mark begin of inserted text. The default is {+.</dd> 
<dt><b>-z</b> <i>string</i>, <b>--stop-insert</b>=<i>string</i></dt> 
<dd>Specify a string to mark end of inserted text. The default is +}.</dd> 
<dt><b>-R</b>, <b>--repeat-markers</b></dt> 
<dd>Repeat the begin and end markers at the start and end of line if a change crosses a newline.</dd> 
<dt><b>--profile</b>=<i>name</i></dt> 
<dd>Load the profile with name <i>name</i> from the <b>.dwdiffrc</b> file in the user's home directory. Only the last profile named is actually read, unless it is followed by a <b>--no-profile</b> option. By default the profile named <i>default</i> is read.</dd> 
<dt><b>--no-profile</b></dt> 
<dd>Disable reading of profiles, unless followed by another <b>--profile</b> option. This also disables reading the <i>default</i> profile.</dd>
</dl>
<p>A single dash (-) as a file can be used to denote standard input. Only one file can be read from standard input. To stop <b>dwdiff</b> from interpreting file names that start with a dash as options, one can specify a double dash (--) after which <b>dwdiff</b> will interpret any following arguments as files to read.</p>
<p>The exit status of <b>dwdiff</b> indicates the result of the comparison: 0 if the files are the same, 1 if the files are different. Should an error occur, <b>dwdiff</b> will exit with status 2.</p> <h2>PROFILES</h2>
<p>Since version 2.1.0, <b>dwdiff</b> allows users to create profiles. A profile is a set of options that can be loaded using the <b>--profile</b> option. Profiles are specified in the <b>.dwdiffrc</b> in the user's home directory. The format of the <b>.dwdiffrc</b> file is as follows:</p>
<p>A line contains either a profile header (a text enclosed in []) or a long option name without leading dashes, optionally followed by it's argument. Arguments are stripped of whitespace surrounding it. If an argument starts and ends with matching double or single quotes, these are removed as well. Comments can be included by starting a line with a hash mark (#).</p>
<p>If no profile is specified, the profile named <i>default</i> will be loaded, unless the <b>--no-profile</b> option is specified. Here is an example <b>.dwdiffrc</b>:</p>
<p>[default] <br/> color red,blue <br/> punctuation</p>
<p>[html] <br/> start-delete &lt;span style=&quot;color=red&quot;&gt; <br/> stop-delete &lt;/span&gt; <br/> start-insert &lt;span style=&quot;color=green&quot;&gt; <br/> stop-insert &lt;/span&gt;</p>
<p>[space-only] <br/> # Use only a space as whitespace. <br/> white-space &quot; &quot; <br/>
</p> <h2>BUGS</h2>
<p>If you think you have found a bug, please check that you are using the latest version of <b>dwdiff</b> &lt;http://os.ghalkes.nl/dwdiff.html&gt;. When reporting bugs, please include a minimal example that demonstrates the problem.</p> <h2>AUTHOR</h2>
<p>G.P. Halkes &lt;dwdiff@ghalkes.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2017 G.P. Halkes and others <br/> <b>dwdiff</b> is licensed under the GNU General Public License version 3. <br/> For more details on the license, see the file COPYING in the documentation directory. On Un*x systems this is usually /usr/share/doc/dwdiff-$VERSION$.</p> <h2>SEE ALSO</h2>
<p><b>dwfilter</b>(1), <b><a href="/docs/linux/man/1-wdiff/">wdiff</a></b>(1), <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1)</p>

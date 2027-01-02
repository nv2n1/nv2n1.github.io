---
title: "manilist(1)"
name: "manilist"
section: "1"
letter: "m"
url: "/docs/linux/man/1-manilist/"
description: "manilist – report status of files in a source directory"
---

<p>manilist – report status of files in a source directory</p> <h2>SYNOPSIS</h2>
<pre><code>manilist [ -abcdhnptV ] [ -i extension ] [ -f manifest ] [ -p format ] [ -s string ] [ -w which ] [ -x extension ] [ -C separator ] [ -I included ] [ -L colsize ] [ -X excluded ] [ files or directories ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Manilist</i> scans a source directory and produces a report on the status of each file: whether it is up-to-date or not with respect to <i>patchlevel.h ,</i> if it is missing from MANIFEST.new, and some other useful information which may be dynamically configured. It can be use to maintain a MANIFEST.new file, produce a detailed listing and status of a group of directories, etc... The rich set of options concur to make <i>manilist</i> a perfect low-level tool.</p>
<p>Under its simplest invocation form at the top level directory of a package, with no arguments, <i>manilist</i> will scan the MANIFEST.new and produce a report on the status of each file listed there. Each line starts with a single character flag which indicates the state of the file, followed by the name of the file.</p>
<p>What happens in fact is more complex than that. <i>Manilist</i> scans the MANIFEST.new file and then loops over all the files listed there. Internally, <i>manilist</i> maintains an inclusion and an exclusion list, both specifying extensions for files. For instance, the inclusion list could be ('.c', '.h') and the exclusion ('.o', ',v') so that C sources are included and object or RCS files excluded. By default, all files but those excluded are used. Some other selections may be applied at this stage, as will be explained later on. For those files which pass this selection process, a report is issued according to a report <i>format</i>, which by default is &quot;<i>A:%c %n</i>&quot;. The letter <i>A</i> (or anything before the initial ':' character is the file selection specification we've been talking about. The remaining is the formatting, a string which is printed as-is, modulo some escape sequences. It so happens that <i>%c</i> is the character flag and <i>%n</i> is the name of the current file.</p>
<p>Generally speaking, <i>manilist</i> should be regarded as a tool which emits configurable reports on a set of files, selectively picking them among a list or by directly scanning the directories to see what's out there...</p>
<p>By specifying a set of directories or files as arguments on the command line, you restrict the scanning area, limiting to reports concerning those files or directories. If you do not specify any, manilist restricts its report to the current directory and its subdirectories, unless the <b>-t</b> option is given.</p> <h2>OPTIONS</h2>
<p><i>Manilist</i> recognizes the following options:</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>Make a report for <i>all</i> the files, regardless of what is specified by the <i>included</i> and <i>excluded</i> suffix lists.</dd> 
<dt><b>-b</b></dt> 
<dd>Assume current directory is the base (root) of the package tree. When this option is not specified, <i>manilist</i> will look for a <i>.package</i> file to indicate the root directory of the package (also called the top) and complain if it does not find it.</dd> 
<dt><b>-c</b></dt> 
<dd>Check files against those listed in MANIFEST.new (or whatever file specified via the <b>-f</b> option) and report discrepancies via the <i>%c</i> macro.</dd> 
<dt><b>-d</b></dt> 
<dd>Dump included and excluded suffix lists on stderr, extensions being space separated. A good way to know the default lists is to run: <i>manilist</i> <i>-f /dev/null -bd.</i></dd> 
<dt><b>-f<i> manifest</i></b></dt> 
<dd>Specify an alternate manifest file, the default being to use MANIFEST.new.</dd> 
<dt><b>-h</b></dt> 
<dd>Print the usage help message and exit.</dd> 
<dt><b>-i<i> extensions</i></b></dt> 
<dd>Add new extensions to the included suffix list. The <i>extensions</i> argument must list the suffixes separated by spaces, as in <b>-i</b><i> '.ph .pl'</i> to add both <i>.ph</i> and <i>.pl</i> to the existing suffixes. Note that the argument needs to be quoted to protect spaces against shell interpretation.</dd> 
<dt><b>-n</b></dt> 
<dd>Do not use any manifest file. Rather scan the directories and act as with all the files there were already listed in a manifest.</dd> 
<dt><b>-p<i> format</i></b></dt> 
<dd>Set the new printing format, which has the form <i>selection</i>:<i>string</i>, with <i>selection</i> being a list of single letters specifying which files from the manifest are to be used for reports, and <i>string</i> being a message to print as report, with some macro substitutions. It is also possible to have column formatting by specifying a '|' inside the string to delimit the different columns you wish to see. See also <b>-C</b> and <b>-L</b> for more formatting parameters.</dd> 
<dt><b>-s<i> string</i></b></dt> 
<dd>Specify the <i>string</i> part of the printing format (see <b>-p</b> for a general description of the <i>format</i>). Available macros are listed further down the manual page.</dd> 
<dt><b>-t</b></dt> 
<dd>Start from the top directory (the root directory of the distribution) regardless of the current directory. There must be a <i>.package</i> file to indicate what the top directory is.</dd> 
<dt><b>-w<i> selection</i></b></dt> 
<dd>Specifiy the <i>selection</i> part of the printing format. Available selections will be discussed later.</dd> 
<dt><b>-x<i> extensions</i></b></dt> 
<dd>Add new extensions to the excluded suffix list. The <i>extensions</i> argument must list the suffixes separated by spaces, as in <b>-x</b><i> '.s .p'</i> to add both <i>.s</i> and <i>.p</i> to the existing list. Note that the argument needs to be quoted to protect spaces against shell interpretation.</dd> 
<dt><b>-C<i> separator</i></b></dt> 
<dd>Give the column separator, which is to be used in place of the '|' character in the report format string. By default, it is a single space.</dd> 
<dt><b>-I<i> included</i></b></dt> 
<dd>Specify a new list of suffixes to be included in the reports. This overrides the original default list (whereas <b>-i</b> is used to <i>add</i> suffixes to the list). Suffixes must be space separated.</dd> 
<dt><b>-L<i> colsize</i></b></dt> 
<dd>When using column formatting (the '|' character being used to denote columns), this option may be used to specify the maximum column width, separating each width by a single ','. Leaving a width unspecified does not impose any limit on its width. For instance, if the format string is <i>%n|%d|%t</i>, one could limit the middle column (descriptions from MANIFEST.new) to 40 characters and the name column (first one) to 15 characters, leaving the last one with no imposed limits, by using <b>-L</b><i> 15,40,</i>.</dd> 
<dt><b>-V</b></dt> 
<dd>Print version number and exit.</dd> 
<dt><b>-X<i> excluded</i></b></dt> 
<dd>Specify a new list of suffixes to be excluded in the reports. This overrides the original default list (whereas <b>-x</b> is used to <i>add</i> suffixes to the list). Suffixes must be space separated.</dd>
</dl> <h2>USING FORMATS</h2>
<p>The flexibility of <i>manilist</i> is brought by its use of a dynamic formatting string for providing its reports. It is possible to specify a format via the <b>-p</b> option or just parts of it: the text string via <b>-s</b> and the file selection with <b>-w</b>.</p> <h3>File Selection</h3>
<p>The leading part of the formatting string tells <i>manilist</i> which files you wish to see in the final report. Available selectors are:</p>

<dl> 
<dt><b>A</b></dt> 
<dd>All the files but the excluded ones (i.e. those files whose suffix is listed in the exclusion list). This is the default action.</dd> 
<dt><b>a</b></dt> 
<dd>All the files included and/or excluded (shortcut for <i>ix</i>). Note that files which are neither included nor excluded will not appear in the report.</dd> 
<dt><b>d</b></dt> 
<dd>Report only for directories.</dd> 
<dt><b>f</b></dt> 
<dd>Report only for files.</dd> 
<dt><b>i</b></dt> 
<dd>Only included files are listed.</dd> 
<dt><b>m</b></dt> 
<dd>Only those files or directories found in the manifest are listed.</dd> 
<dt><b>n</b></dt> 
<dd>Only those files or directories <i>not</i> found in the manifest are listed.</dd> 
<dt><b>x</b></dt> 
<dd>Only excluded files are listed.</dd>
</dl>
<p>When you specify more than one letter, the resulting report depends on the nature of the selection. For <i>d</i>, <i>f</i>, <i>m</i> and <i>n</i>, a logical union is performed. This means specifying <i>fd</i> or <i>mn</i> is the same as not specifying anything, but it's less efficient since <i>manilist</i> is forced to perform the checks it would otherwise bypass. The <i>i</i> and <i>x</i> selectors are special: by default, all the files not excluded are reported. Specifying <i>x</i> also asks for excluded files. Specifying <i>i</i> restricts the report to the included files. Using both at the same time (<i>ix</i>) will force a report for files which are included or excluded.</p> <h3>Macro Substitution</h3>
<p>The string part of the report format can make use of the following macros:</p>

<dl> 
<dt>%c</dt> 
<dd>A character coding the status of the file.</dd> 
<dt>%d</dt> 
<dd>Description from the manifest file, if any.</dd> 
<dt>%n</dt> 
<dd>Name of the file (its path from the top directory).</dd> 
<dt>%s</dt> 
<dd>Size of the file, in bytes.</dd> 
<dt>%t</dt> 
<dd>Time stamp of the last modification.</dd>
</dl> <h3>File Status</h3>
<p>The <i>%c</i> macro, giving a single character coding the file status, can expand into one of the following.</p>
<dl> 
<dt>.</dt> 
<dd>The file is up to date (not newer than <i>patchlevel.h</i>).</dd> 
<dt>-</dt> 
<dd>The file is present in the manifest but is missing.</dd> 
<dt>&gt;</dt> 
<dd>The file has been modified since last patch (newer than <i>patchlevel.h</i>).</dd> 
<dt>+</dt> 
<dd>The file exists but is not listed in the manifest.</dd> 
<dt>o</dt> 
<dd>The file exists but is not listed in the manifest and is older than <i>patchlevel.h</i></dd> 
<dt>x</dt> 
<dd>The file is listed in the manifest and exists, but has been excluded. Naturally, this will appear in the report only if the <i>x</i> selector is given in the report format.</dd> 
<dt>?</dt> 
<dd>The file is listed in the manifest, does not exist, and was excluded.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The command <br/>
</p>
<pre><i>manilist -ct -p 'ni:%n'</i>

</pre><p>will list all the source files from your distribution which are not listed in your MANIFEST.new file. Note that this includes only &quot;source&quot; files, that is to say files whose extension is listed in the inclusion list. If you do not wish this restriction, replace the formatting string with <i>n:%n</i> (only the excluded files will not appear).</p>
<p>To build an initial MANIFEST file, use: <br/>
</p>
<pre><i>manilist -n -p 'Af:%n' &gt; MANIFEST</i>

</pre><p><br/>
from the top directory. You will eventually want to fill in descriptions for each file listed in the manifest.</p><h2>FILES</h2>
<dl> 
<dt>MANIFEST.new</dt> 
<dd>Default manifest file, listing files and giving a small description for each of them.</dd>
</dl> <h2>AUTHOR</h2>
<p>Raphael Manfredi &lt;Raphael.Manfredi@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>manifake(1), makedist(1), pat(1).</p>

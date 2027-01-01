---
title: "unshar(1)"
name: "unshar"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unshar/"
description: "unshar – unpack a shar archive"
---

<p><b>unshar</b> - unpack a shar archive</p> <h2>SYNOPSIS</h2>
<p>unshar [-flags] [-flag [value]] [--option-name[[=| ]value]] [&lt;file&gt;...]</p><p>The operands that this program operates on may be specified either on the command line or read from standard input, one per line. In that input, leading and trailing white space is stripped, blank lines are ignored. Standard input may not be a terminal.</p><h2>DESCRIPTION</h2>
<p>Unshar scans the input files (typically email messages) looking for the start of a shell archive. If no files are given, then standard input is processed instead. It then passes each archive discovered through an invocation of the shell program to unpack it.</p>

<p>This program will perform its function for every file named on the command line or every file named in a list read from stdin. The arguments or input names must be pre-existing files. The input list may contain comments, which are blank lines or lines beginning with a '#' character.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> <i>dir</i>, <b>--directory</b>=<i>dir</i></dt> 
<dd>unpack into the directory <i>dir</i>. <p>The input file names are relative to the current directory when the program was started. This option tells <b>unshar</b> to insert a <b>cd &lt;dir&gt;</b> commad at the start of the <b>shar</b> text written to the shell.</p> </dd> 
<dt><b>-c</b>, <b>--overwrite</b></dt> 
<dd>overwrite any pre-existing files. <p>This option is passed through as an option to the shar file. Many shell archive scripts accept a <b>-c</b> argument to indicate that existing files should be overwritten.</p> </dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>This is an alias for the <i>--overwrite</i> option.</dd> 
<dt><b>-E</b> <i>split-mark</i>, <b>--split-at</b>=<i>split-mark</i></dt> 
<dd>split input on <b>split-mark</b> lines. The default <i>split-mark</i> for this option is: <br/> exit 0 <p>With this option, <b>unshar</b> isolates each different shell archive from the others which have been placed in the same file, unpacking each in turn, from the beginning of the file to the end. Its proper operation relies on the fact that many shar files are terminated by a readily identifiable string at the start of the last line.</p> <p>For example, noticing that most `.signatures' have a double hyphen (&quot;--&quot;) on a line right before them, one can then sometimes use <b>--split-at=--</b>. The signature will then be skipped, along with the headers of the following message.</p> </dd> 
<dt><b>-e</b>, <b>--exit-0</b></dt> 
<dd>split input on &quot;exit 0&quot; lines. This option must not appear in combination with any of the following options: split-at. <p>Most shell archives end with a line consisting of simply &quot;exit 0&quot;. This option is equivalent to (and conflicts with) <b>--split-at=&quot;exit 0&quot;</b>.</p> </dd> 
<dt><b>-D</b>, <b>--debug</b></dt> 
<dd>debug the shell code. <p>&quot;set -x&quot; will be emitted into the code the shell interprets.</p> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>-!</b>, <b>--more-help</b></dt> 
<dd>Pass the extended usage information through a pager.</dd> 
<dt><b>-R</b> [<i>cfgfile</i>], <b>--save-opts</b> [=<i>cfgfile</i>]</dt> 
<dd>Save the option state to <i>cfgfile</i>. The default is the <i>last</i> configuration file listed in the <b>OPTION PRESETS</b> section, below. The command will exit after updating the config file.</dd> 
<dt><b>-r</b> <i>cfgfile</i>, <b>--load-opts</b>=<i>cfgfile</i>, <b>--no-load-opts</b></dt> 
<dd>Load options from <i>cfgfile</i>. The <i>no-load-opts</i> form will disable the loading of earlier config/rc/ini files. <i>--no-load-opts</i> is handled early, out of order.</dd> 
<dt><b>-v</b> [{<i>v|c|n</i> <b>--version</b> [{<i>v|c|n</i>}]}]</dt> 
<dd>Output version of program and exit. The default mode is `v', a simple version. The `c' mode will print copyright information and `n' will print the full copyright notice.</dd>
</dl> <h2>OPTION PRESETS</h2>
<p>Any option that is not marked as <i>not presettable</i> may be preset by loading values from configuration (&quot;RC&quot; or &quot;.INI&quot;) file(s). The file &quot;<i>$HOME/.sharrc</i>&quot; will be used, if present.</p> <h2>FILES</h2>
<p>See <b>OPTION PRESETS</b> for configuration files.</p> <h2>EXIT STATUS</h2>
<p>One of the following exit values will be returned:</p>
<dl> 
<dt>0 (EXIT_SUCCESS)</dt> 
<dd>Successful program execution.</dd> 
<dt>1 (EXIT_FAILURE)</dt> 
<dd>There was an error in command usage.</dd> 
<dt>2 (EXIT_POPEN_PROBLEM)</dt> 
<dd>cannot spawn or write to a shell process</dd> 
<dt>3 (EXIT_CANNOT_CREATE)</dt> 
<dd>cannot create output file</dd> 
<dt>4 (EXIT_BAD_DIRECTORY)</dt> 
<dd>the working directory structure is invalid</dd> 
<dt>5 (EXIT_NOMEM)</dt> 
<dd>memory allocation failure</dd> 
<dt>6 (EXIT_INVALID)</dt> 
<dd>invalid input, does not contain a shar file</dd> 
<dt>66 (EX_NOINPUT)</dt> 
<dd>A specified configuration file could not be loaded.</dd> 
<dt>70 (EX_SOFTWARE)</dt> 
<dd>libopts had an internal operational error. Please report it to autogen-users@lists.sourceforge.net. Thank you.</dd>
</dl> <h2>SEE ALSO</h2>
<p>shar(1)</p> <h2>AUTHORS</h2>
<p>The <i>shar</i> and <i>unshar</i> programs is the collective work of many authors. Many people contributed by reporting problems, suggesting various improvements or submitting actual code. A list of these people is in the <i>THANKS</i> file in the sharutils distribution.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1994-2015 Free Software Foundation, Inc. all rights reserved. This program is released under the terms of the GNU General Public License, version 3 or later.</p> <h2>BUGS</h2>
<p>Please put <b>sharutils</b> in the subject line for emailed bug reports. It helps to spot the message.</p>

<p>Please send bug reports to: bug-gnu-utils@gnu.org</p> <h2>NOTES</h2>
<p>This manual page was <i>AutoGen</i>-erated from the <b>unshar</b> option definitions.</p>

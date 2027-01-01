---
title: "vlog(1)"
name: "vlog"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vlog/"
description: "vl – list version information"
---

<p>vl – list version information</p> <h2>SYNOPSIS</h2>
<p>vl [ version binding options ] [ options ] [ names .. ] vlog [ version binding options ] [ options ] [ names .. ]</p><dl> 
<dt><i>Options:</i></dt> 
<dd>[ <b>-?1aAcCdFghlLOqQrRStuvx</b> ] [ <b>-help</b> ] [ <b>-all</b> ] [ <b>-attr</b> <i>attribute</i> ] [ <b>-cache</b> ] [ <b>-expand</b> (or <b>-xpon</b>) ] [ <b>-fast</b> ] [ <b>-format</b> <i>format string</i> ] [ <b>-intent</b> ] [ <b>-locked</b> ] [ <b>-locker</b> ] [ <b>-log</b> ] [ <b>-noexpand</b> (or <b>-xpoff</b>) ] [ <b>-p</b> all|<i>attribute name</i> ] [ <b>-version</b> ]</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>vl</b> prints various information about an AtFS object repository. While its main operation is to list the contents of an object repository in a manner similar to <a href="/docs/linux/man/1-ls/">ls</a>(1), <b>vl</b> knows about many options that extract additional information about individual versions or version histories.</p>
<p>If <b>vl</b> is invoked without any name arguments, it simply prints the contents of the object repository, including files (<i>busy</i> <i>versions</i>) and directories in the current directory. Version objects in the object repository are represented as filenames with a bracketed <i>version identification extension</i>. Generally, <b>vl</b> tries to give the illusion, as were all the versions in the object repository regular files in the current directory. While busy versions - which are regular files - may be manipulated by all commands and tools that operate on files, version objects can only be manipulated by special tools (ShapeTools) that operate on the object repository. The tools that operate on the object repository, however, can also access regular files because these are also part of the object repository.</p>
<p>With the <b>-h</b> option given, vl prints out one information item per history rather than per version. Default output in this case is a list of history and directory names with the range(s) of available versions following in brackets.</p>
<p>If filenames are given as arguments to <b>vl</b>, similarly to <a href="/docs/linux/man/1-ls/">ls</a>(1) only information about these object histories will be printed. Object names may also be given in <i>bound version notation</i>, i.e. a notation that identifies a particular version of an object (e.g. mkattr.c[2.4]). It is also possible to use a previously assigned <i>symbolic name</i> rather than a numerical version identification (e.g. mkattr.c[tools-V4R3]). Make sure to escape the bracket symbols as these usually have meaning to the shell. For further version binding possibilities (the <i>version</i> <i>binding options</i>) see the vbind(1) manual page.</p>
<p>The program <b>vlog</b> prints the log-entry for specified objects. Log-entries usually describe the reason for a particular change to the design object that led to the creation of the specified revision(s).</p> <h2>OPTIONS</h2>
<p>All options also available in the <a href="/docs/linux/man/1-ls/">ls</a>(1) programs are marked on the following list.</p>
<dl> 
<dt><b>-?, -help</b></dt> 
<dd>Print short information about usage of this command.</dd> 
<dt><b>-1</b> (ls)</dt> 
<dd>Force single column output.</dd> 
<dt><b>-a</b> (ls)</dt> 
<dd>List all entries, even those with a name beginning with a '.' and the 'AtFS' entry. This option is default when vl is called by the super user.</dd> 
<dt><b>-all</b></dt> 
<dd>List all available information.</dd> 
<dt><b>-attr</b> <i>attribute</i></dt> 
<dd>Print only information about objects that have the specified attribute with the given values. The attribute value match is done without attribute expansion, even if -expand is set. <i>attribute</i> may also be a standard attribute. For a complete list of standard attributes names see the vadm(1) manual page.</dd> 
<dt><b>-A</b> (ls)</dt> 
<dd>Same as <b>-a</b>, but '.', '..', and 'AtFS' are not listed.</dd> 
<dt><b>-c</b> (ls)</dt> 
<dd>Sort the list of printed entries by the time of last status change.</dd> 
<dt><b>-cache</b></dt> 
<dd>List entries from the derived object cache too.</dd> 
<dt><b>-C</b> (ls)</dt> 
<dd>Force multi column output. This is default when printing just the entry names (no <b>-l</b> and no <b>-p</b> option) and output goes to a terminal.</dd> 
<dt><b>-d</b> (ls)</dt> 
<dd>With a directory name given as argument, list the directory itself rather than its contents.</dd> 
<dt><b>-expand, -xpon</b> </dt> 
<dd>Expand attribute values before printing. Attribute values may contain citations of other attributes, or they may start with a special character ('^', '!' or '*') indicating that they need some kind of processing to determine the real attribute value (see vattr(1) for details). With the <b>-expand</b> option given, all citations will be evaluated and the attribute will be evaluated if necessary.</dd> 
<dt><b>-fast</b></dt> 
<dd>Fast operation. Suppresses reader/writer synchronisation on AtFS archive files and ignores non-standard attributes. In combination with <i>-h</i> (histories), a short output is generated, that lists only the names of all histories and not their version ranges.</dd> 
<dt><b>-format</b> <i>format string</i></dt> 
<dd>Specify custom-format for information printed about objects. This is a simple report generation facility for the <i>shapeTools</i> toolkit. The <i>format string</i> can be any string, but typically contains <i>attribute citations</i> (see <b>retrv</b>). As <i>shapeTools</i> attribute citations use a syntax that contains dollar-characters, it is advisable, to specify <i>format strings</i> in single-quotes to prevent shell from trying to apply variable substitution.</dd>
</dl> <p><i>Format strings</i> can contain simple layout specifications (`\n<i>'</i> <i>for newline characters, and `\t</i>' for tabs. `\\<i>' is a single</i> <i>backslash.)</i></p>
<p>The format of the output of <b>vl -l</b> could for example be specified as follows:</p>
<p> <br/> vl -format ´$__mode$ $__state$$__author$ \ <br/> $__size$ $__mtime$ $__self$\n´<b></b> <br/>
</p>
<p>While the example only illustrates use of standard attributes, it is in fact possible to use any object attribute (i.e. user-defined attributes) in the format specification.</p> <dl> 
<dt><b>-F</b> (ls)</dt> 
<dd>Append a symbolic file type character to each name. Directories are marked with a `/', sockets with a `=', symbolic links with a `@', executable files with `*', and derived objects with a `$'. If the file is locked a `^' is additionally appended.</dd> 
<dt><b>-g</b> (ls)</dt> 
<dd>Print the group of the entry owner (...) .</dd> 
<dt><b>-h</b></dt> 
<dd>Print <i>histories</i> instead of versions. All versions with the same name are folded together to one printed entry. All version binding options (see vbind(1)) are ignored, when displaying histories.</dd> 
<dt><b>-intent</b></dt> 
<dd>Print message of intention for change. An intention message can be set while retrieving a version using <b>retrv</b> with option -lock.</dd> 
<dt><b>-l</b> (ls)</dt> 
<dd>List in long format, giving mode, version state, author, size in bytes, the save date, and version identification. For busy versions the date field will contain the time of last modification rather than the save date. The <i>status</i> of a version is printed as: <b>b</b> for busy, <b>s</b> for saved, <b>p</b> for proposed, <b>P</b> for published, <b>a</b> for accessed, <b>f</b> for frozen, and <b>$</b> for derived.</dd> 
<dt><b>-lll</b></dt> 
<dd>Same as <b>-l -locked -locker</b>.</dd> 
<dt><b>-locked</b></dt> 
<dd>Print only locked versions.</dd> 
<dt><b>-locker</b></dt> 
<dd>Print the locker instead of the author and last locking date instead of last modification or save date.</dd> 
<dt><b>-log</b></dt> 
<dd>Print the log entry for each version.</dd> 
<dt><b>-L</b> (ls)</dt> 
<dd>Follow symbolic links. If a given name is a symbolic link, list the object referenced by the link rather than the link itself.</dd> 
<dt><b>-noexpand, -xpoff</b> </dt> 
<dd>Do not expand attribute values. This is the default, except when the <b>-format</b> option is set. Check <b>-expand</b> or vattr(1) for more information on attribute expansion.</dd> 
<dt><b>-O</b></dt> 
<dd>Print the version owner instead of the author.</dd> 
<dt><b>-p</b> <i>&quot;all&quot;</i> | <i>attribute name</i></dt> 
<dd>Print the value of the given attribute. With the string 'all' given as argument to the <b>-p</b> option, print all non standard attributes.</dd> 
<dt><b>-q</b> (ls)</dt> 
<dd>Replace all non graphic character by '?' before printing. This is the default when output goes to a terminal.</dd> 
<dt><b>-Q</b></dt> 
<dd>Quiet Flag. Suppress any output to standard output. Only error messages will be printed to standard error.</dd> 
<dt><b>-r</b> (ls)</dt> 
<dd>Reverse the order of the entries printed.</dd> 
<dt><b>-R</b> (ls)</dt> 
<dd>Operate recursively visiting all subdirectories encountered.</dd> 
<dt><b>-S</b></dt> 
<dd>Print version states verbosely.</dd> 
<dt><b>-t</b> (ls)</dt> 
<dd>Sort the list of printed entries by the modification time.</dd> 
<dt><b>-u</b> (ls)</dt> 
<dd>Sort the list of printed entries by time of last access.</dd> 
<dt><b>-U</b></dt> 
<dd>Show user identifications as <i>user@domain</i> rather than just the user name.</dd> 
<dt><b>-v</b></dt> 
<dd>Print versions. This is the default (counterpart to</dd> 
<dt><b>-version</b></dt> 
<dd>Print only the version identification of this program.</dd> 
<dt><b>-x</b> (ls)</dt> 
<dd>Do multi-column output with the entries sorted across rather than down the page.</dd>
</dl> <h2>SEE ALSO</h2>
<p>vattr(1), vbind(1)</p> <h2>BUGS</h2>
<p>When using the version binding options <i>-since</i> and <i>-before</i>, the vl output may look confusing. <i>-since</i> and <i>-before</i> define a time interval for save dates but <i>vl</i> displays the date of last modification, which may be older than the save date.</p>
<p>'.' and '..' are always ignored when displaying versions.</p>
<p>Several Options are not available when displaying histories (<i>-h</i> option). These are: <i>-all</i>, <i>-attr</i>, <i>-c</i>, <i>-format</i>, <i>-intent</i>, <i>-locked</i>, <i>-log</i>, <i>-n</i>, <i>-p</i>, <i>-R</i>, <i>-t</i>, and <i>-u</i>.</p>
<p>The displayed group name (<i>-g</i> option) may be wrong for busy versions.</p>
<p>-noexpand does not work together with -format.</p>
<p><i>-q</i>, and <i>-F</i> are not implemented.</p> <h2>AUTHOR</h2>
<p>Original version by Uli.Pralle@cs.tu-berlin.de and Axel.Mahler@cs.tu-berlin.de. <br/> Totally reimplemented by Andreas.Lampen@cs.tu-berlin.de.</p>

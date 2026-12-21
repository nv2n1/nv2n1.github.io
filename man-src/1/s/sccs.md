---
title: "sccs(1)"
name: "sccs"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sccs/"
description: "sccs – front end for the SCCS subsystem (DEVELOPMENT)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>sccs – front end for the SCCS subsystem (<b>DEVELOPMENT</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>sccs [-r] [-d path] [-p path] command [options...] [operands...]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>sccs</i> utility is a front end to the SCCS programs. It also includes the capability to run set-user-id to another user to provide additional protection.</p>
<p>The <i>sccs</i> utility shall invoke the specified <i>command</i> with the specified <i>options</i> and <i>operands</i>. By default, each of the <i>operands</i> shall be modified by prefixing it with the string <b>&quot;SCCS/s.&quot;</b>.</p>
<p>The <i>command</i> can be the name of one of the SCCS utilities in this volume of POSIX.1‐2017 (<i>admin</i>, <i>delta</i>, <i>get</i>, <i>prs</i>, <i>rmdel</i>, <i>sact</i>, <i>unget</i>, <i>val</i>, or <i>what</i>) or one of the pseudo-utilities listed in the EXTENDED DESCRIPTION section.</p> <h2>OPTIONS</h2>
<p>The <i>sccs</i> utility shall conform to the Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>, except that <i>options</i> operands are actually options to be passed to the utility named by <i>command</i>. When the portion of the command:</p>
 <pre><i>command </i><b>[</b><i>options</i> ... <b>] [</b><i>operands</i> ... <b>]</b></pre> <p>is considered, all of the pseudo-utilities used as <i>command</i> shall support the Utility Syntax Guidelines. Any of the other SCCS utilities that can be invoked in this manner support the Guidelines to the extent indicated by their individual OPTIONS sections.</p>
<p>The following options shall be supported preceding the <i>command</i> operand:</p>
<dl> 
<dt><b>-d </b><i>path</i></dt> 
<dd>A pathname of a directory to be used as a root directory for the SCCS files. The default shall be the current directory. The <b>-d</b> option shall take precedence over the <i>PROJECTDIR</i> variable. See <b>-p</b>.</dd> 
<dt><b>-p </b><i>path</i></dt> 
<dd>A pathname of a directory in which the SCCS files are located. The default shall be the <b>SCCS</b> directory.</dd>
</dl> <p>The <b>-p</b> option differs from the <b>-d</b> option in that the <b>-d</b> option-argument shall be prefixed to the entire pathname and the <b>-p</b> option-argument shall be inserted before the final component of the pathname. For example:</p>
 <pre>sccs -d /x -p y get a/b</pre> <p>converts to:</p>
 <pre>get /x/a/y/s.b</pre> <p>This allows the creation of aliases such as:</p>
 <pre>alias syssccs=&quot;sccs -d /usr/src&quot;</pre> <p>which is used as:</p>
 <pre>syssccs get cmd/who.c</pre> <dl> 
<dt><b>-r</b></dt> 
<dd>Invoke <i>command</i> with the real user ID of the process, not any effective user ID that the <i>sccs</i> utility is set to. Certain commands (<i>admin</i>, <b>check</b>, <b>clean</b>, <b>diffs</b>, <b>info</b>, <i>rmdel</i>, and <b>tell</b>) cannot be run set-user-ID by all users, since this would allow anyone to change the authorizations. These commands are always run as the real user.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operands shall be supported:</p>
<dl> 
<dt><i>command</i></dt> 
<dd>An SCCS utility name or the name of one of the pseudo-utilities listed in the EXTENDED DESCRIPTION section.</dd> 
<dt><i>options</i></dt> 
<dd>An option or option-argument to be passed to <i>command</i>.</dd> 
<dt><i>operands</i></dt> 
<dd>An operand to be passed to <i>command</i>.</dd>
</dl> <h2>STDIN</h2>
<p>See the utility description for the specified <i>command</i>.</p> <h2>INPUT FILES</h2>
<p>See the utility description for the specified <i>command</i>.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>sccs</i>:</p>
<dl> 
<dt><i>LANG</i></dt> 
<dd>Provide a default value for the internationalization variables that are unset or null. (See the Base Definitions volume of POSIX.1‐2017, <i>Section 8.2</i>, <i>Internationalization Variables</i> for the precedence of internationalization variables used to determine the values of locale categories.)</dd> 
<dt><i>LC_ALL</i></dt> 
<dd>If set to a non-empty string value, override the values of all the other internationalization variables.</dd> 
<dt><i>LC_CTYPE</i></dt> 
<dd>Determine the locale for the interpretation of sequences of bytes of text data as characters (for example, single-byte as opposed to multi-byte characters in arguments and input files).</dd> 
<dt><i>LC_MESSAGES</i></dt> 
<dd>Determine the locale that should be used to affect the format and contents of diagnostic messages written to standard error.</dd> 
<dt><i>NLSPATH</i></dt> 
<dd>Determine the location of message catalogs for the processing of <i>LC_MESSAGES</i>.</dd> 
<dt><i>PROJECTDIR</i></dt> 
<dd>Provide a default value for the <b>-d</b> <i>path</i> option. If the value of <i>PROJECTDIR</i> begins with a &lt;slash&gt;, it shall be considered an absolute pathname; otherwise, the value of <i>PROJECTDIR</i> is treated as a user name and that user's initial working directory shall be examined for a subdirectory <b>src</b> or <b>source</b>. If such a directory is found, it shall be used. Otherwise, the value shall be used as a relative pathname.</dd>
</dl>
<p>Additional environment variable effects may be found in the utility description for the specified <i>command</i>.</p> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Default.</p> <h2>STDOUT</h2>
<p>See the utility description for the specified <i>command</i>.</p> <h2>STDERR</h2>
<p>See the utility description for the specified <i>command</i>.</p> <h2>OUTPUT FILES</h2>
<p>See the utility description for the specified <i>command</i>.</p> <h2>EXTENDED DESCRIPTION</h2>
<p>The following pseudo-utilities shall be supported as <i>command</i> operands. All options referred to in the following list are values given in the <i>options</i> operands following <i>command</i>.</p>
<dl> 
<dt><b>check</b></dt> 
<dd>Equivalent to <b>info</b>, except that nothing shall be printed if nothing is being edited, and a non-zero exit status shall be returned if anything is being edited. The intent is to have this included in an ``install'' entry in a makefile to ensure that everything is included into the SCCS file before a version is installed.</dd> 
<dt><b>clean</b></dt> 
<dd>Remove everything from the current directory that can be recreated from SCCS files, but do not remove any files being edited. If the <b>-b</b> option is given, branches shall be ignored in the determination of whether they are being edited; this is dangerous if branches are kept in the same directory.</dd> 
<dt><b>create</b></dt> 
<dd>Create an SCCS file, taking the initial contents from the file of the same name. Any options to <i>admin</i> are accepted. If the creation is successful, the original files shall be renamed by prefixing the basenames with a comma. These renamed files should be removed after it has been verified that the SCCS files have been created successfully.</dd> 
<dt><b>delget</b></dt> 
<dd>Perform a <i>delta</i> on the named files and then <i>get</i> new versions. The new versions shall have ID keywords expanded and shall not be editable. Any <b>-m</b>, <b>-p</b>, <b>-r</b>, <b>-s</b>, and <b>-y</b> options shall be passed to <i>delta</i>, and any <b>-b</b>, <b>-c</b>, <b>-e</b>, <b>-i</b>, <b>-k</b>, <b>-l</b>, <b>-s</b>, and <b>-x</b> options shall be passed to <i>get</i>.</dd> 
<dt><b>deledit</b></dt> 
<dd>Equivalent to <b>delget</b>, except that the <i>get</i> phase shall include the <b>-e</b> option. This option is useful for making a checkpoint of the current editing phase. The same options shall be passed to <i>delta</i> as described above, and all the options listed for <i>get</i> above except <b>-e</b> shall be passed to <b>edit</b>.</dd> 
<dt><b>diffs</b></dt> 
<dd>Write a difference listing between the current version of the files checked out for editing and the versions in SCCS format. Any <b>-r</b>, <b>-c</b>, <b>-i</b>, <b>-x</b>, and <b>-t</b> options shall be passed to <i>get</i>; any <b>-l</b>, <b>-s</b>, <b>-e</b>, <b>-f</b>, <b>-h</b>, and <b>-b</b> options shall be passed to <i>diff</i>. A <b>-C</b> option shall be passed to <i>diff</i> as <b>-c</b>.</dd> 
<dt><b>edit</b></dt> 
<dd>Equivalent to <i>get</i> <b>-e</b>.</dd> 
<dt><b>fix</b></dt> 
<dd>Remove the named delta, but leave a copy of the delta with the changes that were in it. It is useful for fixing small compiler bugs, and so on. The application shall ensure that it is followed by a <b>-r</b> <i>SID</i> option. Since <b>fix</b> does not leave audit trails, it should be used carefully.</dd> 
<dt><b>info</b></dt> 
<dd>Write a listing of all files being edited. If the <b>-b</b> option is given, branches (that is, SIDs with two or fewer components) shall be ignored. If a <b>-u</b> <i>user</i> option is given, then only files being edited by the named user shall be listed. A <b>-U</b> option shall be equivalent to <b>-u</b>&lt;<i>current user</i>&gt;.</dd> 
<dt><b>print</b></dt> 
<dd>Write out verbose information about the named files, equivalent to <i>sccs</i> <i>prs</i>.</dd> 
<dt><b>tell</b></dt> 
<dd>Write a &lt;newline&gt;-separated list of the files being edited to standard output. Takes the <b>-b</b>, <b>-u</b>, and <b>-U</b> options like <b>info</b> and <b>check</b>.</dd> 
<dt><b>unedit</b></dt> 
<dd>This is the opposite of an <b>edit</b> or a <i>get</i> <b>-e</b>. It should be used with caution, since any changes made since the <i>get</i> are lost.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The following exit values shall be returned:</p>
<dl> 
<dt> 0</dt> 
<dd>Successful completion.</dd> 
<dt>&gt;0</dt> 
<dd>An error occurred.</dd>
</dl> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>Many of the SCCS utilities take directory names as operands as well as specific filenames. The pseudo-utilities supported by <i>sccs</i> are not described as having this capability, but are not prohibited from doing so.</p> <h2>EXAMPLES</h2>
<dl> 
<dt> 1.</dt> 
<dd>To get a file for editing, edit it and produce a new delta:</dd>
</dl>  <pre>sccs get -e file.c
ex file.c
sccs delta file.c</pre> <dl> 
<dt> 2.</dt> 
<dd>To get a file from another directory:</dd>
</dl>  <pre>sccs -p /usr/src/sccs/s. get cc.c</pre> <p>or:</p>
 <pre>sccs get /usr/src/sccs/s.cc.c</pre> <dl> 
<dt> 3.</dt> 
<dd>To make a delta of a large number of files in the current directory:</dd>
</dl>  <pre>sccs delta *.c</pre> <dl> 
<dt> 4.</dt> 
<dd>To get a list of files being edited that are not on branches:</dd>
</dl>  <pre>sccs info -b</pre> <dl> 
<dt> 5.</dt> 
<dd>To delta everything being edited by the current user:</dd>
</dl>  <pre>sccs delta $(sccs tell -U)</pre> <dl> 
<dt> 6.</dt> 
<dd>In a makefile, to get source files from an SCCS file if it does not already exist:</dd>
</dl>  <pre>SRCS = &lt;<i>list of source files</i>&gt;
$(SRCS):
    sccs get $(REL) $@</pre> <h2>RATIONALE</h2>
<p><i>sccs</i> and its associated utilities are part of the XSI Development Utilities option within the XSI option.</p>
<p>SCCS is an abbreviation for Source Code Control System. It is a maintenance and enhancement tracking tool. When a file is put under SCCS, the source code control system maintains the file and, when changes are made, identifies and stores them in the file with the original source code and/or documentation. As other changes are made, they too are identified and retained in the file.</p>
<p>Retrieval of the original and any set of changes is possible. Any version of the file as it develops can be reconstructed for inspection or additional modification. History data can be stored with each version, documenting why the changes were made, who made them, and when they were made.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>admin</i></i>, <i><i>delta</i></i>, <i><i>get</i></i>, <i><i>make</i></i>, <i><i>prs</i></i>, <i><i>rmdel</i></i>, <i><i>sact</i></i>, <i><i>unget</i></i>, <i><i>val</i></i>, <i><i>what</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 8</i>, <i>Environment Variables</i>, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>

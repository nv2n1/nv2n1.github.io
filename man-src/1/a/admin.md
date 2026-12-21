---
title: "admin(1)"
name: "admin"
section: "1"
letter: "a"
url: "/docs/linux/man/1-admin/"
description: "admin – create and administer SCCS files (DEVELOPMENT)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>admin – create and administer SCCS files (<b>DEVELOPMENT</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>admin -i[name] [-n] [-a login] [-d flag] [-e login] [-f flag]
    [-m mrlist] [-r rel] [-t[name] [-y[comment]] newfile
admin -n [-a login] [-d flag] [-e login] [-f flag] [-m mrlist]
    [-t[name]] [-y[comment]] newfile...
admin [-a login] [-d flag] [-m mrlist] [-r rel] [-t[name]] file...
admin -h file...
admin -z file...</code></pre><h2>DESCRIPTION</h2>
<p>The <i>admin</i> utility shall create new SCCS files or change parameters of existing ones. If a named file does not exist, it shall be created, and its parameters shall be initialized according to the specified options. Parameters not initialized by an option shall be assigned a default value. If a named file does exist, parameters corresponding to specified options shall be changed, and other parameters shall be left as is.</p>
<p>All SCCS filenames supplied by the application shall be of the form s.<i>filename</i>. New SCCS files shall be given read-only permission mode. Write permission in the parent directory is required to create a file. All writing done by <i>admin</i> shall be to a temporary <i>x-file</i>, named x.<i>filename</i> (see <i><i>get</i></i>) created with read-only mode if <i>admin</i> is creating a new SCCS file, or created with the same mode as that of the SCCS file if the file already exists. After successful execution of <i>admin</i>, the SCCS file shall be removed (if it exists), and the <i>x-file</i> shall be renamed with the name of the SCCS file. This ensures that changes are made to the SCCS file only if no errors occur.</p>
<p>The <i>admin</i> utility shall also use a transient lock file (named z.<i>filename</i>), which is used to prevent simultaneous updates to the SCCS file; see <i><i>get</i></i>.</p> <h2>OPTIONS</h2>
<p>The <i>admin</i> utility shall conform to the Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>, except that the <b>-i</b>, <b>-t</b>, and <b>-y</b> options have optional option-arguments. These optional option-arguments shall not be presented as separate arguments. The following options are supported:</p>
<dl> 
<dt><b>-n</b></dt> 
<dd>Create a new SCCS file. When <b>-n</b> is used without <b>-i</b>, the SCCS file shall be created with control information but without any file data.</dd> 
<dt><b>-i[</b><i>name</i><b>]</b></dt> 
<dd>Specify the <i>name</i> of a file from which the text for a new SCCS file shall be taken. The text constitutes the first delta of the file (see the <b>-r</b> option for the delta numbering scheme). If the <b>-i</b> option is used, but the <i>name</i> option-argument is omitted, the text shall be obtained by reading the standard input. If this option is omitted, the SCCS file shall be created with control information but without any file data. The <b>-i</b> option implies the <b>-n</b> option.</dd> 
<dt><b>-r </b><i>SID</i></dt> 
<dd>Specify the SID of the initial delta to be inserted. This SID shall be a trunk SID; that is, the branch and sequence numbers shall be zero or missing. The level number is optional, and defaults to 1.</dd> 
<dt><b>-t[</b><i>name</i><b>]</b></dt> 
<dd>Specify the <i>name</i> of a file from which descriptive text for the SCCS file shall be taken. In the case of existing SCCS files (neither <b>-i</b> nor <b>-n</b> is specified):</dd>
</dl> <dl> 
<dt> *</dt> 
<dd>A <b>-t</b> option without a <i>name</i> option-argument shall cause the removal of descriptive text (if any) currently in the SCCS file.</dd> 
<dt> *</dt> 
<dd>A <b>-t</b> option with a <i>name</i> option-argument shall cause the text (if any) in the named file to replace the descriptive text (if any) currently in the SCCS file.</dd>
</dl> <dl> 
<dt><b>-f </b><i>flag</i></dt> 
<dd>Specify a <i>flag</i>, and, possibly, a value for the <i>flag</i>, to be placed in the SCCS file. Several <b>-f</b> options may be supplied on a single <i>admin</i> command line. Implementations shall recognize the following flags and associated values:</dd>
</dl> <dl> 
<dt><b>b</b></dt> 
<dd>Allow use of the <b>-b</b> option on a <i>get</i> command to create branch deltas.</dd> 
<dt><b>c</b><i>ceil</i></dt> 
<dd>Specify the highest release (that is, ceiling), a number less than or equal to 9999, which may be retrieved by a <i>get</i> command for editing. The default value for an unspecified <b>c</b> flag shall be 9999.</dd> 
<dt><b>f</b><i>floor</i></dt> 
<dd>Specify the lowest release (that is, floor), a number greater than 0 but less than 9999, which may be retrieved by a <i>get</i> command for editing. The default value for an unspecified <b>f</b> flag shall be 1.</dd> 
<dt><b>d</b><i>SID</i></dt> 
<dd>Specify the default delta number (SID) to be used by a <i>get</i> command.</dd> 
<dt><b>i</b><i>str</i></dt> 
<dd>Treat the ``No ID keywords'' message issued by <i>get</i> or <i>delta</i> as a fatal error. In the absence of this flag, the message is only a warning. The message is issued if no SCCS identification keywords (see <i><i>get</i></i>) are found in the text retrieved or stored in the SCCS file. If a value is supplied, the application shall ensure that the keywords exactly match the given string; however, the string shall contain a keyword, and no embedded &lt;newline&gt; characters.</dd> 
<dt><b>j</b></dt> 
<dd>Allow concurrent <i>get</i> commands for editing on the same SID of an SCCS file. This allows multiple concurrent updates to the same version of the SCCS file.</dd> 
<dt><b>l</b><i>list</i></dt> 
<dd>Specify a <i>list</i> of releases to which deltas can no longer be made (that is, <i>get</i> <b>-e</b> against one of these locked releases fails). Conforming applications shall use the following syntax to specify a <i>list</i>. Implementations may accept additional forms as an extension:</dd>
</dl>  <pre>&lt;list&gt; ::= a | &lt;range-list&gt;
&lt;range-list&gt; ::= &lt;range&gt; | &lt;range-list&gt;, &lt;range&gt;
&lt;range&gt; ::= &lt;SID&gt;</pre> <p>The character <i>a</i> in the <i>list</i> shall be equivalent to specifying all releases for the named SCCS file. The non-terminal &lt;<i>SID</i>&gt; in range shall be the delta number of an existing delta associated with the SCCS file.</p> <dl> 
<dt><b>n</b></dt> 
<dd>Cause <i>delta</i> to create a null delta in each of those releases (if any) being skipped when a delta is made in a new release (for example, in making delta 5.1 after delta 2.7, releases 3 and 4 are skipped). These null deltas shall serve as anchor points so that branch deltas may later be created from them. The absence of this flag shall cause skipped releases to be nonexistent in the SCCS file, preventing branch deltas from being created from them in the future. During the initial creation of an SCCS file, the <b>n</b> flag may be ignored; that is, if the <b>-r</b> option is used to set the release number of the initial SID to a value greater than 1, null deltas need not be created for the ``skipped'' releases.</dd> 
<dt><b>q</b><i>text</i></dt> 
<dd>Substitute user-definable <i>text</i> for all occurrences of the %<b>Q</b>% keyword in the SCCS file text retrieved by <i>get</i>.</dd> 
<dt><b>m</b><i>mod</i></dt> 
<dd>Specify the module name of the SCCS file substituted for all occurrences of the %<b>M</b>% keyword in the SCCS file text retrieved by <i>get</i>. If the <b>m</b> flag is not specified, the value assigned shall be the name of the SCCS file with the leading <b>'.'</b> removed.</dd> 
<dt><b>t</b><i>type</i></dt> 
<dd>Specify the <i>type</i> of module in the SCCS file substituted for all occurrences of the %<b>Y</b>% keyword in the SCCS file text retrieved by <i>get</i>.</dd> 
<dt><b>v</b><i>pgm</i></dt> 
<dd>Cause <i>delta</i> to prompt for modification request (MR) numbers as the reason for creating a delta. The optional value specifies the name of an MR number validation program. (If this flag is set when creating an SCCS file, the application shall ensure that the <b>m</b> option is also used even if its value is null.)</dd>
</dl> <dl> 
<dt><b>-d </b><i>flag</i></dt> 
<dd>Remove (delete) the specified <i>flag</i> from an SCCS file. Several <b>-d</b> options may be supplied on a single <i>admin</i> command. See the <b>-f</b> option for allowable <i>flag</i> names. (The <b>l</b><i>list</i> flag gives a <i>list</i> of releases to be unlocked. See the <b>-f</b> option for further description of the <b>l</b> flag and the syntax of a <i>list</i>.)</dd> 
<dt><b>-a </b><i>login</i></dt> 
<dd>Specify a <i>login</i> name, or numerical group ID, to be added to the list of users who may make deltas (changes) to the SCCS file. A group ID shall be equivalent to specifying all <i>login</i> names common to that group ID. Several <b>-a</b> options may be used on a single <i>admin</i> command line. As many <i>login</i>s, or numerical group IDs, as desired may be on the list simultaneously. If the list of users is empty, then anyone may add deltas. If <i>login</i> or group ID is preceded by a <b>'!'</b>, the users so specified shall be denied permission to make deltas.</dd> 
<dt><b>-e </b><i>login</i></dt> 
<dd>Specify a <i>login</i> name, or numerical group ID, to be erased from the list of users allowed to make deltas (changes) to the SCCS file. Specifying a group ID is equivalent to specifying all <i>login</i> names common to that group ID. Several <b>-e</b> options may be used on a single <i>admin</i> command line.</dd> 
<dt><b>-y[</b><i>comment</i><b>]</b></dt> 
<dd>Insert the <i>comment</i> text into the SCCS file as a comment for the initial delta in a manner identical to that of <i>delta</i>. In the POSIX locale, omission of the <b>-y</b> option shall result in a default comment line being inserted in the form:</dd>
</dl>  <pre>&quot;date and time created %s %s by %s&quot;, &lt;<i>date</i>&gt;, &lt;<i>time</i>&gt;, &lt;<i>login</i>&gt;</pre> <p>where &lt;<i>date</i>&gt; is expressed in the format of the <i>date</i> utility's <b>%y</b>/<b>%m</b>/<b>%d</b> conversion specification, &lt;<i>time</i>&gt; in the format of the <i>date</i> utility's <b>%T</b> conversion specification format, and &lt;<i>login</i>&gt; is the login name of the user creating the file.</p> <dl> 
<dt><b>-m </b><i>mrlist</i></dt> 
<dd>Insert the list of modification request (MR) numbers into the SCCS file as the reason for creating the initial delta in a manner identical to <i>delta</i>. The application shall ensure that the <b>v</b> flag is set and the MR numbers are validated if the <b>v</b> flag has a value (the name of an MR number validation program). A diagnostic message shall be written if the <b>v</b> flag is not set or MR validation fails.</dd> 
<dt><b>-h</b></dt> 
<dd>Check the structure of the SCCS file and compare the newly computed checksum with the checksum that is stored in the SCCS file. If the newly computed checksum does not match the checksum in the SCCS file, a diagnostic message shall be written.</dd> 
<dt><b>-z</b></dt> 
<dd>Recompute the SCCS file checksum and store it in the first line of the SCCS file (see the <b>-h</b> option above). Note that use of this option on a truly corrupted file may prevent future detection of the corruption.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operands shall be supported:</p>
<dl> 
<dt><i>file</i></dt> 
<dd>A pathname of an existing SCCS file or a directory. If <i>file</i> is a directory, the <i>admin</i> utility shall behave as though each file in the directory were specified as a named file, except that non-SCCS files (last component of the pathname does not begin with <b>s.</b>) and unreadable files shall be silently ignored.</dd> 
<dt><i>newfile</i></dt> 
<dd>A pathname of an SCCS file to be created.</dd>
</dl>
<p>If exactly one <i>file</i> or <i>newfile</i> operand appears, and it is <b>'-'</b>, the standard input shall be read; each line of the standard input shall be taken to be the name of an SCCS file to be processed. Non-SCCS files and unreadable files shall be silently ignored.</p> <h2>STDIN</h2>
<p>The standard input shall be a text file used only if <b>-i</b> is specified without an option-argument or if a <i>file</i> or <i>newfile</i> operand is specified as <b>'-'</b>. If the first character of any standard input line is &lt;SOH&gt; in the POSIX locale, the results are unspecified.</p> <h2>INPUT FILES</h2>
<p>The existing SCCS files shall be text files of an unspecified format.</p>
<p>The application shall ensure that the file named by the <b>-i</b> option's <i>name</i> option-argument shall be a text file; if the first character of any line in this file is &lt;SOH&gt; in the POSIX locale, the results are unspecified. If this file contains more than 99999 lines, the number of lines recorded in the header for this file shall be 99999 for this delta.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>admin</i>:</p>
<dl> 
<dt><i>LANG</i></dt> 
<dd>Provide a default value for the internationalization variables that are unset or null. (See the Base Definitions volume of POSIX.1‐2017, <i>Section 8.2</i>, <i>Internationalization Variables</i> for the precedence of internationalization variables used to determine the values of locale categories.)</dd> 
<dt><i>LC_ALL</i></dt> 
<dd>If set to a non-empty string value, override the values of all the other internationalization variables.</dd> 
<dt><i>LC_CTYPE</i></dt> 
<dd>Determine the locale for the interpretation of sequences of bytes of text data as characters (for example, single-byte as opposed to multi-byte characters in arguments and input files).</dd> 
<dt><i>LC_MESSAGES</i></dt> 
<dd>Determine the locale that should be used to affect the format and contents of diagnostic messages written to standard error and the contents of the default <b>-y</b> comment.</dd> 
<dt><i>NLSPATH</i></dt> 
<dd>Determine the location of message catalogs for the processing of <i>LC_MESSAGES</i>.</dd>
</dl> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Default.</p> <h2>STDOUT</h2>
<p>Not used.</p> <h2>STDERR</h2>
<p>The standard error shall be used only for diagnostic messages.</p> <h2>OUTPUT FILES</h2>
<p>Any SCCS files created shall be text files of an unspecified format. During processing of a <i>file</i>, a locking <i>z-file</i>, as described in <i><i>get</i></i>, may be created and deleted.</p> <h2>EXTENDED DESCRIPTION</h2>
<p>None.</p> <h2>EXIT STATUS</h2>
<p>The following exit values shall be returned:</p>
<dl> 
<dt> 0</dt> 
<dd>Successful completion.</dd> 
<dt>&gt;0</dt> 
<dd>An error occurred.</dd>
</dl> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>It is recommended that directories containing SCCS files be writable by the owner only, and that SCCS files themselves be read-only. The mode of the directories should allow only the owner to modify SCCS files contained in the directories. The mode of the SCCS files prevents any modification at all except by SCCS commands.</p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>delta</i></i>, <i><i>get</i></i>, <i><i>prs</i></i>, <i><i>what</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 8</i>, <i>Environment Variables</i>, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>

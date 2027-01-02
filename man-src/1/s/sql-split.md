---
title: "sql-split(1)"
name: "sql-split"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sql-split/"
description: "sql-split – SQL splitting command line utility"
---

<p>sql-split – SQL splitting command line utility</p> <h2>SYNOPSIS</h2>
<pre><code>    sql-split [ OPTIONS ] [ FILE(S) ]
    sql-split --man</code></pre><h2>DESCRIPTION</h2>
<p>This program tries to split any SQL code (even containing non-standard and/or procedural extensions, at least the ones from the most popular DBMSs) into the atomic statements it is composed of.</p>
<p>The given FILES are read and split one by one, and the resulting statements are printed to the standard output, separated by a customizable string (see below). Each given file must contain only full SQL statements, that is, no single atomic statement can span multiple files.</p>
<p>If no file is given, or if one of the file names is a &quot;-&quot; (dash), the SQL code is read from STDIN, so that this program can be used as a <i>filter</i> or even interactively.</p>
<p>Consider however that this is by no means a validating parser, so that errors in SQL code will not be detected (and can even lead to incorrect splitting).</p> <h2>OPTIONS</h2> <h3>-t, --terminators</h3>
<p>It causes the trailing terminator tokens to be kept in the returned atomic statements (by default they are discarded instead).</p>
<p>The strings currently recognized as terminators (depending on the context) are:</p>
<ul> <li>&quot;;&quot; (the <i>semicolon</i> character);</li> <li>any string defined by the MySQL &quot;DELIMITER&quot; command;</li> <li>an &quot;;&quot; followed by an &quot;/&quot; (<i>forward-slash</i> character) on its own line;</li> <li>an &quot;;&quot; followed by an &quot;.&quot; (<i>dot</i> character) on its own line, followed by an &quot;/&quot; on its own line;</li> <li>an &quot;/&quot; on its own line regardless of the preceding characters (only if the &quot;slash_terminates&quot; option, explained below, is set).</li>
</ul>
<p>The multi-line terminators above are always treated as a single token, that is they are discarded (or returned) as a whole (regardless of the &quot;--no-slash-terminates&quot; option value).</p> <h3>-x, --spaces, --extra-spaces</h3>
<p>It causes the space characters around the statements, if any, to be kept in the returned atomic statements (by default they are trimmed instead). A mnemonic for the short version is &quot;X-tra spaces&quot;.</p> <h3>-c, --comments</h3>
<p>It causes the comments, if any, to be kept in the returned atomic statements (by default any comment is discarded instead).</p>
<p>Both SQL and multi-line C-style comments are recognized.</p> <h3>-m, --empty, --empty-statements</h3>
<p>It causes the empty statements to be returned (by default, they are discarded instead).</p>
<p>A statement is considered empty when it contains no characters other than the terminator and space characters. A statement composed solely of comments is not recognized as empty and it is therefore returned, if the &quot;--comments&quot; option is used. Note instead that an empty statement is recognized as such regardless of the use of the &quot;--terminators&quot; and &quot;--extra-spaces&quot; options.</p>
<p>A mnemonic for this option is keep &quot;M-ty&quot; statements.</p> <h3>--no-slash, --no-slash-terminates</h3>
<p>By default a &quot;/&quot; (<i>forward-slash</i>) on its own line, even without a preceding semicolon, is admitted as a candidate terminator.</p>
<p>When this option is used instead, a forward-slash on its own line is treated as a statement terminator only if preceded by a semicolon or by a dot and a semicolon.</p>
<p>If you are dealing with Oracle's SQL, you should not use this option, since a slash (alone, without a preceding semicolon) is often used as a terminator, as it is permitted by SQL*Plus (on non-<i>block</i> statements).</p>
<p>With SQL dialects other than Oracle, there is the (theoretical) possibility that a slash on its own line could pass the additional checks and be considered a terminator (while it shouldn't). This chance should be really tiny (it has never been observed in real world code indeed). Though negligible, this option will anyway rule out that risk.</p> <h3>-s, --oss, --output-statement-separator <i>string</i></h3>
<p>The string which will be printed between every pair of returned atomic statements. By default, it is a &quot;--&quot; (<i>double dash</i>) on its own line.</p>
<p>To use special characters (such as newlines) when passing such string, please consult your shell docs (for example, in Bash the above mentioned default separator could be defined as &quot;$'\n--\n'&quot;).</p>
<p>Note that the last returned statement (for each processed file) will not be followed by such separator.</p> <h3>-f, --ofs, --output-file-separator <i>string</i></h3>
<p>The string which will be printed between the groups of statements coming from different files. By default it is the &quot;-- &gt;&gt;&gt;*&lt;&lt;&lt; --&quot; string on its own line.</p>
<p>Similarly to the statement separator, the file separator will not be printed after the last file.</p> <h3>-e, --error, --on-error <i>value</i></h3>
<p>It controls the program behavior in case one of the given files is not accessible.</p>
<p>It can take the following values:</p>
<ul> <li>&quot;stop&quot; or 0, which causes the program to die at the first file which can not be opened, but it prints all the statements split that far (this is the default);</li> <li>&quot;continue&quot; or 1, which causes the program, when it encounters a file error, to just emit a warning (on STDERR) and continue with the next file;</li> <li>&quot;no-output&quot; or 2, which, just like &quot;stop&quot;, causes the program to die at the first file error, but in this case it does not print any statement, not even those coming from the previous (already read) files; in other words, the statements are printed out only if (and after) all of the given files have been successfully read.</li>
</ul>
<p>The above listed string values are case-insensitive.</p> <h3>-h, -?, --help</h3>
<p>It prints a brief help message and exits.</p> <h3>--man</h3>
<p>It shows the full man page.</p> <h3>--version</h3>
<p>It prints the program version and exits.</p> <h2>SUPPORTED DBMSs</h2>
<p>sql-split aims to cover the widest possible range of DBMSs, SQL dialects and extensions (even proprietary), in a (nearly) fully transparent way for the user.</p>
<p>Currently it has been tested mainly on SQLite, PostgreSQL, MySQL and Oracle.</p> <h3>Procedural Extensions</h3>
<p>Procedural code is by far the most complex to handle.</p>
<p>Currently any block of code which start with &quot;FUNCTION&quot;, &quot;PROCEDURE&quot;, &quot;DECLARE&quot;, &quot;CREATE&quot; or &quot;CALL&quot; is correctly recognized, as well as <i>anonymous</i> &quot;BEGIN ... END&quot; blocks, <i>dollar quoted</i> blocks and blocks delimited by a &quot;DELIMITER&quot;-defined <i>custom terminator</i>, therefore a wide range of procedural extensions should be handled correctly. However, only PL/SQL, PL/PgSQL and MySQL code has been tested so far.</p> <h2>LIMITATIONS</h2>
<p>None currently known (other than the lack of tests on SQL dialects different from the ones described above).</p> <h3>Non-limitations</h3>
<p>To be split correctly, the given input must, in general, be syntactically valid SQL. For example, an unbalanced &quot;BEGIN&quot; or a misspelled keyword could, under certain circumstances, confuse the parser and make it trip over the next statement terminator, thus returning non-split statements. This should not be a problem though, as the original (invalid) SQL code would have been unusable anyway (remember that this is NOT a validating parser!)</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>SQL::SplitStatement (perldoc SQL::SplitStatement)</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2011 <i>Emanuele Zeppieri</i> &lt;emazep@cpan.org&gt;.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p> <h2>NO WARRANTY</h2>
<p>This program comes with NO WARRANTIES of any kind. It not only may cause loss of data and hardware damaging, but it may also cause several bad diseases to nearby people, including, but not limited to, diarrhoea, gonorrhea and dysmenorrhea. Don't say you haven't been warned.</p>

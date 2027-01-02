---
title: "rush.rc(5)"
name: "rush-rc"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rush-rc/"
description: "rush.rc – configuration rules for remote user shell"
---

<p>rush.rc – configuration rules for remote user shell</p> <h2>DESCRIPTION</h2>
<p>The file <b>/etc/rush.rc</b> contains a set of rules that the <b>rush</b>(8) shell uses in order to determine whether the user is allowed to execute the requested command and to set up the environment for its execution.</p>
<p>Empty lines are ignored. Lines beginning with a pound sign are comments and are ignored as well.</p>
<p>Except for comments and empty lines, each line of the configuration file consists of the keyword and optional value, and constitutes a <i>statement</i>. Exceedingly long lines may be split across multiple physical lines, by ending each line with a backslash immediately followed by a newline. Statements fall into two major classes: <i>section</i> and <i>regular</i> statements. A <i>section</i> statement serves as a container for one or more regular statements that pursue the same goal, thus playing the role of a chapter in a book. A <i>regular</i> statement modifies a certain aspect of the program's behavior.</p>
<p>The overall file structure is as follows:</p>
<pre>
<b>rush 2.0</b>
<b>global</b>
  <i>keyword</i> <i>value</i>
  ...
<b>rule <i>A</i><b></b></b>
<b>  </b><i>keyword</i> <i>value</i>
  ...
  
<b>rule <i>B</i><b></b></b>
<b>  </b><i>keyword</i> <i>value</i>
  ...
</pre>

<p>A configuration file must begin with a <b>rush</b> statement indicating the version of the syntax this file uses. Current versions of <b>rush</b> implement syntax version 2.0. In the absence of the initial <b>rush</b> statement, the program will treat the configuration file as written in legacy configuration syntax (see <b>http://www.gnu.org.ua/software/rush/manual/1.x</b> for details).</p>
<p>There are two section statements: <b>global</b> and <b>rule</b>. The <b>global</b> section contains statements configuring the behavior of the program in general. There can be as many <b>global</b> statements in the configuration as you consider necessary, each of them affecting the material up to the next <b>global</b> statement, or end of the file, whichever occurs first.</p>
<p>Examples of statements that can be used in a <b>global</b> section are: <b>debug</b>, which sets the debug verbosity level, <b>message</b>, which configures error messages, etc. See the <b>global</b> section for the full list.</p>
<p>One or more <b>rule</b> statements constitute the core of the configuration. Each <b>rule</b> statement provides a recipe for serving a specific class of input commands. When <b>rush</b> is invoked with a specific command, it will scan the configuration file looking for a rule that matches the requested command line. If such a rule is found, it will be applied. Commands that don't match any rule will be rejected.</p>
<p>A <b>rule</b> statement may be followed by a <i>tag</i>, an arbitrary sequence of non-whitespace characters serving as a label for this rule. This sequence will be used in diagnostic messages to identify this rule. In the absence of user-supplied tag, the default one will be generated, consisting of the <b>#</b> symbol followed by the ordinal number of the rule in the configuration file (started with 1).</p>
<p>To match a particular command, each rule should contain the <b>match</b> statement. Its argument is a conditional expression that can contain comparison and boolean operators. The operands can refer to the command line using shell-like variables: <b>$command</b> to refer to the entire command line, <b>$#</b>, referring to the number of arguments in the command line (the command itself being counted as one of the arguments), <b>$0</b> meaning the command name, and <b>$1</b>, <b>$2</b>, etc., referring to the particular command line arguments (arguments past the ninth one can be accessed as, e.g. <b>${10}</b>). For example, the following rule:</p>
<pre>
rule
  match $command == &quot;ls&quot;
</pre>
<p>will match only the <b>ls</b> command without arguments.</p>
<p>The <b>~</b> (tilde) operator denotes regular expression matching. For example, the following rule matches <b>ls</b> command, optionally preceded with any path prefix:</p>
<pre>
rule
  match $0 ~ &quot;^(.*/)?ls$&quot;
</pre>
<p><b>Match</b> expressions can contain terms of arbitrary complexity. Consider the following example:</p>
<pre>
rule
  match $0 ~ &quot;^(.*/)?ls$&quot; &amp;&amp; $# == 2 \
        &amp;&amp; $1 !~ &quot;^(/|/etc)$&quot;
</pre>
<p>This rule will match any <b>ls</b> command having exactly one argument, unless that argument is <b>/</b> or <b>/etc</b>. Notice the use of the <b>!~</b> operator to denote the negated regular expression matching, and the use of backslash to split a single expression across two physical lines.</p>
<p>Variables are referenced using the same syntax as in shell. For example, <b>${1:-/bin}</b> expands to the value of the first parameter, if it is supplied, or to the string &quot;/bin&quot; otherwise. For details. see the section <b>REFERENCE: VARIABLE EXPANSION</b>.</p>
<p>Although important, the <b>match</b> statement is not mandatory in a <b>rule</b> statement. If it is absent, the rule will match any command line. This is normally used in <i>fall-through</i> rules. A fall-through rule applies modifications to the command environment. After applying such rule, the scanning resumes at the rule that follows it. Fall-through rules are marked with the <b>fall-through</b> statement.</p> <h3>set</h3>
<p>A rule can modify the command line and environment in which it will be executed. The <b>set</b> statement is provided for altering the command line or its parts. It takes three arguments: the variable name or index, the operator and the value. For example, the statement:</p>
<pre>
set command = &quot;/bin/sftp-server -u 002&quot;
</pre>
<p>replaces the entire command line. To replace particular arguments, use the <b>[</b><i>N</i>] syntax, where <i>N</i> is the index of the argument in the command line. For example, to set the first argument:</p>
<pre>
set [1] = &quot;/tmp&quot;
</pre>
<p>The part to the right of the equals sign can contain a transformation, i.e. a string followed by the <b>~</b> operand and a <i>s-expression</i> of the form <b>s/</b><i>regexp</i><b>/</b><i>replacement</i><b>/</b>[<i>flags</i>]. Parenthesized groups in <i>regexp</i> can be referred to in <i>replacement</i> using the backreference construct <b>\</b><i>N</i>, where <i>N</i> is the 1-based ordinal number of the group. For example, the following statement sets the second argument to the directory part of the first one:</p>
<pre>
set [2] = &quot;$1&quot; ~ &quot;s/(.*)\\//\\1/&quot;
</pre>
<p>Two points are worth noticing. First, the left operand of <b>~</b> undergoes variable expansion. Secondly, the right-hand side operand is quoted and therefore each backslash in it has to be escaped.</p>
<p>The special operator <b>=~</b> is used if the resulted value is assigned to the same variable that served as its argument. For example, the two statements below are equivalent:</p>
<pre>
set [1] =~ &quot;s/(.*)\\//\\1/&quot;
set [1] = &quot;$1&quot; ~ &quot;s/(.*)\\//\\1/&quot;
</pre>
<p>Parenthesized groups matched by the most recent <b>set</b> statement remain available for use in the statements that follow it in the rule. To refer to the group from the recent matching, use the following construct: <b>%</b><i>N</i>. For example, the following two statements set the first argument to the directory part, and second argument to the base name of the original <b>$1</b> value:</p>
<pre>
set [1] =~ &quot;s/(.*)\\/(.*)/\\1/&quot;
set [2] = %2
</pre>
<p>The <b>set</b> statement operates not only on positional arguments and built-in variables, but also on arbitrary user-defined variables. A user-defined variable springs into existence when it first appears as a left-hand side argument to the <b>set</b> statement. The name of the variable must follow the usual rules for variable names: it must begin with an alphabetical character or underscore and contain only letters, digits and underscores. References to user-defined variables follow the same syntax as for built-in ones.</p>
<p>The following example uses temporary variable <b>temp</b> to swap two arguments:</p>
<pre>
set temp = $1
set [1] = $2
set [2] = $temp
</pre>
 <h3>unset</h3>
<p>Variable definitions can be removed using the <b>unset</b> statement. It takes variable name or positional argument index as its argument:</p>
<pre>
unset temp
</pre>
<p>When index is given, the corresponding positional argument is removed and all arguments to the right of it are shifted one position left to occupy the released slot. For example, given the command line</p>
<pre>
scp -d -v -t /incoming
</pre>
<p>the statement</p>
<pre>
unset 1
</pre>
<p>will reduce it to</p>
<pre>
scp -v -t /incoming
</pre>
 <h3>delete</h3>
<p>The <b>delete</b> statement provides a generalization of <b>unset</b> for positional arguments. It takes one or two argument indexes as arguments. When used with one index, it provides the same functionality as <b>unset</b>. When two indices are given, it deletes all arguments between those indices (inclusive). For example, the statement</p>
<pre>
delete 1 2
</pre>
<p>will change the command line from the above example to</p>
<pre>
scp -t /incoming
</pre>
<p>Using negative indices, one can indicate arguments counting from right to left. Thus, the following will delete all arguments starting from the third:</p>
<pre>
delete 3 -1
</pre>
 <h3>remopt</h3>
<p>Whereas <b>delete</b> and <b>unset</b> remove arguments at given positions, the <b>remopt</b> statement allows you to remove specific <i>command line options</i> from the command line. This is useful to ensure no potentially harmful options can be passed by the user. The statement takes one or two arguments. First argument supplies the short option letter. For example, the following removes all occurrences of the <b>-A</b> option:</p>
<pre>
remopt A
</pre>
<p>If there is a long-option equivalent, it can be supplied as the second argument. For example, if <b>--all</b> is an alias for <b>-A</b>, the above statement would be rewritten as:</p>
<pre>
remopt A all
</pre>
<p>Notice, that the initial dash or double-dash is omitted from both the short and long option designation.</p>
<p>When looking for long option in the command line, <b>remopt</b> will recognize its possible abbreviations. In the example above, eventual occurrences of <b>--al</b> will be removed as well.</p>
<p>If the option takes an argument, follow the first argument by a colon. For example, to remove occurrences of the options <b>-r</b> along with its arguments write</p>
<pre>
remopt r:
</pre>
<p>The long option equivalent can be specified as well, e.g.:</p>
<pre>
remopt r: root
</pre>
<p>This will recognize all possible ways of option usage in the command line, such as: <b>-r ARG</b>, <b>-rARG</b>, <b>--root=ARG</b>, or <b>--root ARG</b>. <b>-afr ARG</b> In each case, both the option and its argument will be removed, so that the modified command line will remain valid. Short option appearing in a cluster will be recognized, .e.g <b>-afr ARG</b> will be replaced by <b>-af</b>. Finally, if the option takes an optional argument, follow its short letter by two colons, as in:</p>
<pre>
remopt r:: root
</pre>
 <h3>insert</h3>
<p>Arguments can also be inserted at arbitrary positions. The <b>insert</b> statement is provided for this purpose. Its syntax is similar to <b>set</b>:</p>
<pre>
<b>insert [</b><i>N</i><b>] = </b><i>value</i>
</pre>
<p>and</p>
<pre>
<b>insert [</b><i>N</i><b>] = </b><i>value</i><b> ~ s/</b><i>regex</i><b>/</b><i>replace</i><b>/</b>
</pre>
<p>where <i>N</i> is the position where to insert the new argument. All arguments starting from <i>N</i>th will be shifted one position to the right, and the <i>value</i> will be stored in the <i>N</i>th slot. In the second form, the value to be inserted is computed by applying the replacement expression to <i>value</i>.</p> <h2>REFERENCE: LEXICAL STRUCTURE</h2>
<p>A <i>statement</i> consists of a keyword and arguments, separated by any amount of whitespace. Arguments can be one of the following:</p>
<dl> 
<dt><i>Identifiers</i></dt> 
<dd>Identifiers begin with a letter and consist of letters, digits, underscores and dashes. They serve as keywords and variable names.</dd> 
<dt><i>Decimal numbers</i></dt> 
<dd>A sequence of decimal digits, optionally preceded by a minus or plus sign.</dd> 
<dt><i>Unquoted strings</i></dt> 
<dd>An unquoted string is any contiguous sequence of any characters, except newlines, whitespace and the following special characters: <b>\</b>, <b>&quot;</b>, <b>!</b>, <b>=</b>, <b>&lt;</b>, <b>&gt;</b>, <b>(</b>, <b>)</b>, <b>{</b>, <b>}</b>, <b>[</b>, <b>]</b>, <b>$</b>, <b>%</b>, <b>&amp;</b>, <b>|</b>, <b>~</b>, <b>#</b>.</dd> 
<dt><i>Quoted strings</i></dt> 
<dd>A quoted string is a sequence of characters enclosed in double-quotes. Quoted strings are subject to backslash interpretation, backreference interpretation and variable expansion. <p>During <i>backslash interpretation</i>, the <i>escape sequences</i> are recognized and replaced as per table below:</p>  <pre>	Sequence	Replaced with
	\a	Audible bell character (ASCII 7)
	\b	Backspace character (ASCII 8)
	\f	Form-feed character (ASCII 12)
	\n	Newline character (ASCII 10)
	\r	Carriage return character (ASCII 13)
	\t	Horizontal tabulation character (ASCII 9)
	\v	Vertical tabulation character (ASCII 11)
	\\	A single backslash
	\&quot;	A double-quote.
	\%	Percent sign</pre> <p>In addition, the sequence <b>\</b><i>newline</i> is removed from the string. This allows splitting long strings over several physical lines.</p> <p>During the <i>backreference interpretation</i>, references to parenthesized groups in regular expression are replaced with the actual content of the corresponding group in the most recently matched string. A reference is <b>%{</b><i>N</i><b>}</b> where <i>N</i> is a decimal number. If <i>N</i> is one digit, curly braces can be omitted: <b>%</b><i>N</i> If the <b>%</b> character resulted from previous backslash interpretation, no backreference interpretation occurs.</p> <p>Strings used in the left-hand side of a comparison expression are subject to variable expansion. This is discussed later.</p> </dd> 
<dt><i>Backreferences</i></dt> 
<dd>The construct <b>%{</b><i>N</i><b>}</b> is replaced with the substring that matched the <i>N</i>th parenthesized subgroup in a most recently performed regular expression match. If <i>N</i> is one digit, curly braces can be omitted.</dd> 
<dt><i>Variable references</i></dt> 
<dd>Variable references consist of a <b>$</b> sign, followed by the positional argument number or variable name, optionally enclosed in curly braces. Positional arguments greater than 9 must be enclosed in curly braces. The variable name must follow the rules for valid identifiers: it must begin with a letter and consist of letters, digits and underscores. Variable name in curly braces can be followed by <b>-</b>, <b>=</b>, <b>?</b>, or <b>+</b>, optionally preceded by <b>:</b> as summarized in the table below:  <pre>	Reference	Meaning
	${<i>VAR</i>:-<i>WORD</i>}	Use Default Values
	${<i>VAR</i>:=<i>WORD</i>}	Assign Default Values
	${<i>VAR</i>:?<i>WORD</i>}	Display Error if Null or Unset
	${<i>VAR</i>:+<i>WORD</i>}	Use Alternate Value</pre> <p>where <i>WORD</i> stands for any valid token as described in this section. See the section <b>REFERENCE: VARIABLE EXPANSION</b>, for a detailed discussion of these forms and their meaning.</p> </dd> 
<dt><i>Comparison and boolean operators</i></dt> 
<dd>  <pre>	&amp;&amp;	Boolean AND
	||	Boolean OR
	!	Boolean negation
	==	Equality (string or numeric)
	!=	Inequality (string or numeric)
	&lt;	Less than
	&lt;=	Less than or equal to
	&gt;	Greater than
	&gt;=	Greater than or equal to
	~	Regexp matching
	!~	Negated regexp matching
	in	Membership in set of strings
	group	Membership in UNIX group
	=	Assignment
	=~	Regular expression substitution</pre>  </dd>
</dl> <h2>REFERENCE: VARIABLE EXPANSION</h2>
<p>Most statements in the configuration file undergo variable expansion prior to their use. During variable expansion, references to variables in the string are replaced with their actual values. A variable reference has two basic forms:</p>
<pre>
$V
${V}
</pre>
<p>where <i>V</i> is either the name of the variable (request, environment, or user-defined), or the index of the positional variable. The notation in curly braces serves several purposes. First, it is obligatory if <i>V</i> is an index of the positional variable that is negative or greater than 9. Secondly, it should be used if the variable reference is immediately followed by an alphanumeric symbol, which will otherwise be considered part of it (as in <b>${home}dir</b>). Finally, this form allows for specifying the action to take if the variable is undefined or expands to an empty value.</p>
<p>The following special forms are recognized:</p>
<dl> 
<dt><b>${</b><i>VARIABLE</i><b>:-</b><i>WORD</i><b>}</b></dt> 
<dd><i>Use Default Values</i>. If <i>VARIABLE</i> is unset or null, the expansion of <i>WORD</i> is substituted. Otherwise, the value of <i>VARIABLE</i> is substituted.</dd> 
<dt><b>${</b><i>VARIABLE</i><b>:=</b><i>WORD</i><b>}</b></dt> 
<dd><i>Assign Default Values</i>. If <i>VARIABLE</i> is unset or null, the expansion of <i>WORD</i> is assigned to the variable. The value of <i>VARIABLE</i> is then substituted.</dd> 
<dt><b>${</b><i>VARIABLE</i><b>:?</b><i>WORD</i><b>}</b></dt> 
<dd><i>Display Error if Null or Unset</i>. If <i>VARIABLE</i> is null or unset, the expansion of <i>WORD</i> (or a message to that effect if <i>WORD</i> is not present) is output to the current logging channel. Otherwise, the value of <i>VARIABLE</i> is substituted.</dd> 
<dt><b>${</b><i>VARIABLE</i><b>:+</b><i>WORD</i><b>}</b></dt> 
<dd><i>Use Alternate Value</i>. If <i>VARIABLE</i> is null or unset, nothing is substituted, otherwise the expansion of <i>WORD</i> is substituted.</dd>
</dl> <h2>REFERENCE: STATEMENTS</h2>
<p>There are three global statements, two of which can contain multiple substatements:</p>
<dl> 
<dt><b>rush 2.0</b></dt> 
<dd>Declares the version of the syntax this configuration file is written in. This must be the first statement in the configuration file. If this statement is missing, the configuration file will be treated as <i>legacy configuration file</i> from previous versions of <b>GNU rush</b>. For the discussion of the legacy configuration file, please refer to <b>http://www.gnu.org.ua/software/rush/manual/1.x</b>.</dd> 
<dt><b>global</b></dt> 
<dd>Defines global settings.</dd> 
<dt><b>rule</b> [<i>TAG</i>]</dt> 
<dd>Contains a set of rules for a certain class of input command lines.</dd>
</dl> <h3>global</h3>
<p>Introduces global settings. This statement is followed by one or more substatements. Global settings end at the nearest <b>rule</b> statement that follows. They remain in effect until the next <b>global</b> statement is encountered which alters them.</p>
<p>The following statements may appear in this section.</p>
<dl> 
<dt><b>expand-undefined</b> <i>BOOL</i></dt> 
<dd>Controls how undefined variables are expanded. If <i>BOOL</i> is <b>true</b>, references to undefined variables are replaced with empty values. If it is <b>false</b> (the default), an error message is issued and program terminates. <p>Any of the following values can be used as a synonym for <b>true</b>: <b>yes</b>, <b>on</b>, <b>t</b>, <b>1</b>.</p> <p>The following values can be used as synonyms for <b>false</b>: <b>no</b>, <b>off</b>, <b>nil</b>, <b>0</b>.</p> </dd> 
<dt><b>debug</b> <i>NUM</i></dt> 
<dd>Set debugging level. The bigger <i>NUM</i> is, the more verbose is the logging. The debugging information is reported via <b>syslog</b> at facility <b>authpriv</b>, priority <b>debug</b>.</dd> 
<dt><b>sleep-time</b> <i>NUM</i></dt> 
<dd>Set the time in seconds to sleep before exiting on error. This statement is intended as a measure against brute-force attacks. Default sleep time is 5 seconds.</dd> 
<dt><b>message</b> <i>CLASS</i> <i>TEXT</i></dt> 
<dd>Define a textual message which is returned to the remote party if an error of the given <i>CLASS</i> occurs. Valid classes are:</dd>
</dl> <dl> 
<dt><b>usage-error</b></dt> 
<dd>This error is reported when <b>rush</b> has been invoked improperly. The default text is: <p><b>&quot;You are not permitted to execute this command.&quot;</b></p> </dd> 
<dt><b>nologin-error</b></dt> 
<dd>A message which is returned if there is no such user name in the password database. Defaults to: <p><b>&quot;You are not permitted to execute this command.&quot;</b></p> </dd> 
<dt><b>config-error</b></dt> 
<dd>Define a textual message which is returned if the configuration file contained errors. Default is: <p><b>&quot;Local configuration error occurred.&quot;</b></p> </dd> 
<dt><b>system-error</b></dt> 
<dd>Define a textual message which is returned if a system error occurs. Default is: <p><b>&quot;A system error occurred while attempting to execute command.&quot;</b></p> </dd>
</dl> <dl> 
<dt><b>regexp</b> <i>FLAG</i> [<i>FLAG</i>...]</dt> 
<dd>Configure the type of regular expressions to be used by subsequent <b>match</b>, <b>set</b>, and <b>insert</b> statements. Each <i>FLAG</i> is a word specifying a regular expression feature. It can be preceded by a plus sing to enable this feature (this is the default), or by the minus sign to disable it. Valid flags are:</dd>
</dl> <dl> 
<dt><b>extended</b></dt> 
<dd>Use POSIX Extended Regular Expression syntax when interpreting regex. This is the default.</dd> 
<dt><b>basic</b></dt> 
<dd>Use basic regular expressions. Equivalent to <b>-extended</b>.</dd> 
<dt><b>icase</b> or <b>ignore-case</b></dt> 
<dd>Do not differentiate case. Subsequent regex matches will be case insensitive.</dd>
</dl> <dl> 
<dt><b>include-security</b> <i>FLAG</i> [<i>FLAG</i>...]</dt> 
<dd>Configure the security checks for include files. Valid flags are:</dd>
</dl> <dl> 
<dt><b>all</b></dt> 
<dd>Enable all checks.</dd> 
<dt><b>owner</b></dt> 
<dd>The file must be owned by root.</dd> 
<dt><b>iwgrp</b> or <b>groupwritablefile</b></dt> 
<dd>Forbid group writable files.</dd> 
<dt><b>iwoth</b> or <b>worldwritablefile</b></dt> 
<dd>Forbid world writable files.</dd> 
<dt><b>dir_iwgrp</b> or <b>groupwritabledir</b></dt> 
<dd>Forbid files that reside in group writable directories.</dd> 
<dt><b>dir_iwoth</b> or <b>worldwritabledir</b></dt> 
<dd>Forbid files that reside in world writable directories.</dd> 
<dt><b>link</b></dt> 
<dd>Forbid symbolic links to files residing in group or world writable directories.</dd>
</dl> <p>Each of the above keywords can be prefixed by <b>no</b>, which reverses its meaning. The special keyword <b>none</b> disables all checks.</p>
<dl> 
<dt><b>acct-umask</b> <i>MASK</i></dt> 
<dd>Set umask used when accessing accounting database files. Default value is 022.</dd> 
<dt><b>acct-dir-mode</b> <i>MODE</i></dt> 
<dd>Set mode bits for the accounting directory. The argument is the mode in octal.</dd> 
<dt><b>acct-file-mode</b> <i>MODE</i></dt> 
<dd>Set mode bits for the <b>wtmp</b> and <b>utmp</b> files.</dd>
</dl> <h3>rule</h3>
<p>Defines a rule. This is a block statement, which means that all statements located between it and the next <b>rule</b> statement (or end of file, whichever occurs first) modify the definition of that rule.</p>
<p>The syntax is:</p>
<pre>
rule <b>TAG</b>
</pre>
<p>Optional <b>TAG</b> argument supplies the identifier for that rule. It is used in diagnostic messages. If tag is missing, <b>rush</b> will supply a default one, which is constructed by concatenating the <b>#</b> character and the ordinal number of rule in the configuration file, in decimal notation. Rule numbering starts from 1.</p>
<p>A rule can contain the following statements:</p>
<dl> 
<dt><b>match</b> <i>EXPR</i></dt> 
<dd>Defines conditions that decide whether the rule matches the particular request. The <i>EXPR</i> argument is a comparison expression. It can be a simple comparison expression or a boolean expression involving several other expressions. <p>A simple expression is either a comparison or a membership test. A comparison has the general syntax</p> <pre>
<i>lhs op rhs</i>
    </pre> <p>where <i>lhs</i> and <i>rhs</i> are operands and <i>op</i> is the operation. The <i>lhs</i> is either a string (quoted or unquoted), or a variable reference. The <i>rhs</i> is a string or number. Prior to evaluating simple expression, its <i>LHS</i> undergoes variable expansion. In contrast, the <i>RHS</i> operand is always treated verbatim.</p> <p>The comparison operator <i>OP</i> is one of the following:</p>  <pre>	==	Equality (string or numeric)
	!=	Inequality (string or numeric)
	&lt;	Less than
	&lt;=	Less than or equal to
	&gt;	Greater than
	&gt;=	Greater than or equal to
	~	Regexp matching
	!~	Negated regexp matching</pre> <p>Two membership tests are available. The <b>in</b> test has the form</p> <pre>
<i>LHS</i> <b>in</b> ( <i>STRING</i> ... )
    </pre> <p>and evaluates to true if <i>LHS</i> matches one of the strings in parentheses. <i>LHS</i> undergoes variable expansion and backreference interpretation prior to comparison.</p> <p>The <b>group</b> test has the following syntax:</p> <pre>
<b>group</b> <i>GRP</i>
    </pre> <p>It returns true if the requesting user is a member of the group <i>GRP</i>. Several groups can be given in parentheses:</p> <pre>
<b>group (</b><i>GRP</i> ...<b>)</b>
    </pre> <p>in which case the test return true if the user is a member of at least one of the mentioned groups.</p> <p>Compound boolean expression combine one or more expressions using logical operators</p>  <pre>	&amp;&amp;	Boolean AND
	||	Boolean OR
	!	Boolean negation</pre>  </dd> 
<dt><b>set</b> <i>NAME</i> <b>=</b> <i>VALUE</i></dt> 
<dd>Sets the variable <i>NAME</i> to <i>VALUE</i>, which undergoes backreference interpretation and variable expansion.</dd> 
<dt><b>set [</b><i>N</i><b>] = </b><i>VALUE</i></dt> 
<dd>Sets the command line argument <i>N</i> to <i>VALUE</i></dd> 
<dt><b>set </b><i>NAME</i><b> = </b><i>VALUE</i><b> ~ </b><i>S-EXPR</i><b></b></dt> 
<dd>Applies the <b><a href="/docs/linux/man/1-sed/">sed</a></b>(1)-like search-and-replace expression <b>S-EXPR</b> to <i>VALUE</i> and assigns the result to the variable <b>NAME</b>. Both <b>VALUE</b> and <b>S-EXPR</b> are subject to variable expansion and backreference interpretation.</dd> 
<dt><b>set [</b><i>N</i><b>] = </b><i>VALUE</i><b> ~ </b><i>S-EXPR</i><b></b></dt> 
<dd>Similar to the above, but assigns the result to the <i>N</i>th command line argument.</dd> 
<dt><b>set </b><i>NAME</i><b> =~ </b><i>S-EXPR</i></dt> 
<dd>This is a shortcut for <pre>
<b>set </b><i>NAME</i><b> = </b><b>$</b><i>NAME</i><b> ~ </b><i>S-EXPR</i>
    </pre> <p>i.e. it applies the search-and-replace expression <i>S-EXPR</i> to the current value of the variable <i>NAME</i> and stores the resulting string as its new value.</p> </dd> 
<dt><b>set [</b><i>N</i><b>] =~ </b><i>S-EXPR</i></dt> 
<dd>A shortcut for <pre>
<b>set [</b><i>N</i><b>] = </b><b>$</b><i>N</i><b> ~ </b><i>S-EXPR</i><b></b>
    </pre>  </dd>
</dl>
<p>The <i>S-EXPR</i>, is a sed replace expression of the form:</p>
<pre>
<b>s/</b><i>REGEXP</i><b>/</b><i>REPLACE</i><b>/</b>[<i>FLAGS</i>]
</pre>
<p>where <b>REGEXP</b> is a regular expression, <i>REPLACE</i> is a replacement for each part of the input that matches <i>REGEXP</i> and optional <i>FLAGS</i> are flag letters that control the substitution. Both <i>REGEXP</i> and <i>REPLACE</i> are described in <b><a href="/docs/linux/man/1-sed/">sed</a></b>(1)<b>.</b></p>
<p>As in <b>sed</b>, you can give several replace expressions, separated by semicolons.</p>
<p>The supported <i>FLAGS</i> are:</p>
<dl> 
<dt><b>g</b></dt> 
<dd>Apply the replacement to all matches to the <i>REGEXP</i>, not just the first.</dd> 
<dt><b>i</b></dt> 
<dd>Use case-insensitive matching.</dd> 
<dt><b>x</b></dt> 
<dd><i>REGEXP</i> is an extended regular expression.</dd> 
<dt><i>NUMBER</i></dt> 
<dd>Only replace the <i>NUMBER</i>th match of the <i>REGEXP</i>.</dd>
</dl>
<p>Notice, that the POSIX standard does not specify what should happen when you mix the <b>g</b> and <i>NUMBER</i> modifiers. <b>Rush</b> follows the GNU <b>sed</b> implementation in this regard, so the interaction is defined to be: ignore matches before the <i>NUMBER</i>th, and then match and replace all matches from the <i>NUMBER</i>th on.</p>
<p>Also notice, that usually <i>S-EXPR</i> is a quoted string, and as such it is subject to backslash interpretation. It is therefore important to properly escape backslashes, especially in the <i>REPLACE</i> part. E.g.</p>
<pre>
set bindir = $program ~ &quot;s/(.*)\\//\\1/&quot;
</pre>

<dl> 
<dt><b>insert [</b><i>N</i><b>] = </b><i>VALUE</i></dt> 
<dd>Shift command line arguments starting from the <i>N</i>th one position to the right and store <i>VALUE</i> in the <i>N</i>th slot. <i>VALUE</i> is subject to variable expansion and backreference interpretation.</dd> 
<dt><b>insert [</b><i>N</i><b>] = </b><i>VALUE</i><b> ~ </b><i>S-EXPR</i></dt> 
<dd>Shift command line arguments starting from the <i>N</i>th one position to the right, apply <i>S-EXPR</i> to <i>VALUE</i> and store the result in the <i>N</i>th slot. Both <i>S-EXPR</i> and <i>VALUE</i> are subject to variable expansion and backreference interpretation.</dd> 
<dt><b>unset </b><i>NAME</i></dt> 
<dd>Unset the variable <i>NAME</i>.</dd> 
<dt><b>unset </b><i>N</i></dt> 
<dd>Unset the positional argument <i>N</i> (an integer number greater than 0), shifting the remaining arguments one position left. This is the same as <b>delete </b><i>N</i>.</dd> 
<dt><b>remopt </b><i>SOPT</i></dt> 
<dd>Remove from the command line all occurrences of the short option described by <i>SOPT</i>. The <i>SOPT</i> argument is the short option letter, optionally followed by a colon if that option takes a mandatory argument, or by two colons if it takes an optional argument.</dd> 
<dt><b>remopt </b><i>SOPT LOPT</i></dt> 
<dd>Same as the above. <i>LOPT</i> supplies the long option equivalent for the short option described by <i>SOPT</i>.</dd> 
<dt><b>delete </b><i>N</i></dt> 
<dd>Delete <b>N</b>th argument.</dd> 
<dt><b>delete </b><i>I J</i></dt> 
<dd>Delete arguments between <i>I</i> and <i>J</i>, inclusive.</dd> 
<dt><b>map </b><i>NAME FILE DELIM KEY KN VN</i></dt> 
<dd>This statement uses file lookup to find a new value for the variable <i>NAME</i>. The <i>FILE</i> argument supplies the name of the <i>map file</i>. It must begin with <b>/</b> or <b>~/</b>. Before use, the file permissions and ownership are checked using the criteria supplied in the <b>include-security</b> statement (see the <b>global</b> section). <p>The map file consists of <i>records</i>, separated by newline characters. Each record, in turn, consists of fields, separated by characters listed in the <i>DELIM</i> argument. If it contains a space character, then fields may be delimited by any amount of whitespace characters (spaces and/or tabulations). Otherwise, exactly one character delimits fields. Fields within a record are numbered starting from 1.</p> <p>The <b>map</b> action operates as follows. First, variable expansion and backreference interpretation is performed on the <i>KEY</i> argument. The result will be used as actual lookup key. Then, <i>FILE</i> is scanned for a record whose <i>KN</i>th field matches the lookup key. If such a record is found, the value of its <i>VN</i>th field is assigned to the variable. Otherwise, if <i>DEFAULT</i> is supplied, it is assigned to the variable. Otherwise, the variable remains unchanged.</p> </dd> 
<dt><b>map [</b><i>N</i><b>] </b><i>FILE DELIM KEY KN VN DEFAULT</i></dt> 
<dd>Same as above, but the result of the lookup is assigned to <i>N</i>th argument.</dd>
</dl>
<p>The following statements modify command execution environment:</p>
<dl> 
<dt><b>clrenv</b></dt> 
<dd>Clear the environment.</dd> 
<dt><b>keepenv </b><i>NAME</i> ...</dt> 
<dd>Retain the listed variables. This statement should be used in conjunction with <b>clrenv</b>. <p>Argument is a whitespace delimited list of variables to retain. Each element in the list can be either a variable name, or a shell-style globbing pattern, in which case all variables matching that pattern will be retained, or a variable name followed by an equals sign and a value, in which case it will be retained only if its actual value equals the supplied one. For example, to retain only variables with names beginning with 'LC_':</p> <pre>
keepenv &quot;LC_*&quot;
    </pre>  </dd> 
<dt><b>setenv </b><i>NAME</i><b> = </b><i>VALUE</i></dt> 
<dd>Set the environment variable <i>NAME</i>. The <i>VALUE</i> argument is subject to variable expansion and backreference interpretation. <p>For example, to modify the 'PATH' value:</p> <pre>
setenv PATH = &quot;$PATH:/opt/bin&quot;
    </pre>  </dd> 
<dt><b>unsetenv </b><i>NAME</i> ...</dt> 
<dd>Unset environment variables. See <b>keepenv</b> for a discussion of arguments.</dd> 
<dt><b>evalenv </b><i>STRING</i></dt> 
<dd>Performs backslash interpretation, backreference interpretation and variable expansion on <i>STRING</i> and discards the result. This statement is similar to the shell's &quot;colon&quot; statement.</dd>
</dl>
<p>The following statements are <i>system actions</i>. They provide interface to the operating system.</p>
<dl> 
<dt><b>umask </b><i>MASK</i></dt> 
<dd>Set the umask. The <i>MASK</i> must be an octal value not greater than 0777. The default umask is 022.</dd> 
<dt><b>newgrp </b><i>GROUP-ID</i></dt> 
<dd>Change the current group ID to <i>GROUP-ID</i>, which is either a numeric value or a name of an existing group.</dd> 
<dt><b>newgroup </b><i>GROUP-ID</i></dt> 
<dd>Alias to the above.</dd> 
<dt><b>chroot </b><i>DIR</i></dt> 
<dd>Change the root directory to <i>DIR</i>. The argument is subject to tilde and variable expansions and backreference interpretation. During tilde expansion, a tilde at the start of string is replaced with the absolute pathname of the user's home directory.</dd> 
<dt><b>chdir </b><i>DIR</i></dt> 
<dd>Change to the directory <i>DIR</i>. The argument is subject to tilde and variable expansions and backreference interpretation. If both <b>chdir</b> and <b>chroot</b> are specified, <b>chroot</b> is applied first.</dd> 
<dt><b>limits </b><i>RES</i></dt> 
<dd>Impose limits on system resources, as defined by <i>RES</i>. The argument consists of <i>commands</i>, optionally separated by any amount of whitespace. A command is a single command letter followed by a number, that specifies the limit. The command letters are case-insensitive and coincide with those used by the shell <b>ulimit</b> utility:</dd>
</dl> <dl> 
<dt><b>A</b></dt> 
<dd>max address space (KB)</dd> 
<dt><b>C</b></dt> 
<dd>max core file size (KB)</dd> 
<dt><b>D</b></dt> 
<dd>max data size (KB)</dd> 
<dt><b>F</b></dt> 
<dd>maximum file size (KB)</dd> 
<dt><b>M</b></dt> 
<dd>max locked-in-memory address space (KB)</dd> 
<dt><b>N</b></dt> 
<dd>max number of open files</dd> 
<dt><b>R</b></dt> 
<dd>max resident set size (KB)</dd> 
<dt><b>S</b></dt> 
<dd>max stack size (KB)</dd> 
<dt><b>T</b></dt> 
<dd>max CPU time (MIN)</dd> 
<dt><b>U</b></dt> 
<dd>max number of processes</dd> 
<dt><b>L</b></dt> 
<dd>max number of logins for this user (see below)</dd> 
<dt><b>P</b></dt> 
<dd>process priority -20..20 (negative = high priority)</dd>
</dl> <p>If some limit cannot be set, execution of the rule aborts. In particular, the <b>L</b> limit can be regarded as a condition, rather than an action. Setting <b>limit L5</b> succeeds only if no more than 5 <b>rush</b> instances are simultaneously running for the same user. This can be used to limit the number of simultaneously open sessions.</p>
<p>The use of <b>L</b> resource automatically enables <i>forked mode</i>. See the subsection <b>Accounting and forked mode</b> for details.</p>
<dl> 
<dt><b>fall-through</b> or <b>fallthrough</b></dt> 
<dd>Declare a fall-through rule. After evaluating such a rule, <b>rush</b> continues rule matching process from the next rule in the configuration. Any modifications to the request found in the fall-through rule take effect immediately, which means that subsequent rules will see modified command line and environment. Execution of any other actions found in the fall-through rule is delayed until a matching rule is found. <p>Fall-through rules are often used to set default values for subsequent rules.</p> </dd>
</dl> <h3>Accounting and forked mode</h3>
<p>GNU <b>rush</b> is able to operate in two modes, which we call default and forked. When operating in the default mode, the process image of <b>rush</b> itself is overwritten by the command being executed. Thus, when it comes to launching the requested command, the running instance of <b>rush</b> ceases to exist.</p>
<p>There is also another operation mode, which we call <i>forked mode</i>. When running in this mode, <b>rush</b> executes the requested command in a subprocess, and remains in memory supervising its execution. Once the command terminates, <b>rush</b> exits.</p>
<p>One advantage of the forked mode is that it allows you to keep <i>accounting</i>, i.e. to note who is doing what and to keep a history of invocations. The accounting, in turn, can be used to limit simultaneous executions of commands, as requested by the <b>L</b> command to <b>limit</b> statement (see above).</p>
<dl> 
<dt><b>acct </b><i>BOOL</i></dt> 
<dd>Turn accounting mode on or off, depending on <i>BOOL</i>. The argument can be one of the following: <b>yes</b>, <b>on</b>, <b>t</b>, <b>true</b>, or <b>1</b>, to enable accounting, and <b>no</b>, <b>off</b>, <b>nil</b>, <b>false</b>, <b>0</b>, to disable it.</dd> 
<dt><b>fork </b><i>BOOL</i></dt> 
<dd>Enable or disable forked mode. See <b>acct</b> for a description of <i>BOOL</i>. Enabling accounting turns the fork mode as well. This statement is mainly designed as a way of disabling the forked mode for a given rule.</dd>
</dl> <h3>Post-process notification</h3>
<p><b>Rush</b> can be configured to send a <i>notification</i> over INET or UNIX sockets, after completing user request. It is done using the following statement:</p>
<dl> 
<dt><b>post-socket </b><i>URL</i></dt> 
<dd>Notify <i>URL</i> about completing the user request. This statement implies forked mode.</dd>
</dl>
<p>Allowed formats for <i>URL</i> are:</p>
<dl> 
<dt><b>inet://</b><i>HOSTNAME</i>[<b>:</b><i>PORT</i>]</dt> 
<dd>Connect to remote host <i>HOSTNAME</i> using TCP/IP. <i>HOSTNAME</i> is the host name or IP address of the remote machine. Optional <i>PORT</i> specifies the port number to connect to. It can be either a decimal port number or a service name from <b>/etc/services</b>. If <i>PORT</i> is absent, <b>tcpmux</b> (port 1) is assumed.</dd> 
<dt><b>unix://</b><i>FILENAME</i> or <b>local://</b><i>FILENAME</i></dt> 
<dd>Connect to a UNIX socket <i>FILENAME</i>.</dd>
</dl>
<p>The notification protocol is based on TCPMUX (RFC 1078). After establishing connection, <b>rush</b> sends the rule tag followed by a CRLF pair. The rule tag acts as a service name. The remote party replies with a single character indicating positive (<b>+</b>) or negative (<b>-</b>) acknowledgment, optionally followed by a message of explanation, and terminated with a CRLF.</p>
<p>If positive acknowledgment is received, <b>rush</b> sends a single line, consisting of the user name and the executed command line, separated by a single space character. The line is terminated with a CRLF.</p>
<p>After sending this line, <b>rush</b> closes the connection.</p>
<p>The post-process notification feature can be used to schedule execution of some actions after certain rules.</p> <h3>Exit rule</h3>
<dl> 
<dt><b>exit </b><i>FD TEXT</i></dt> 
<dd>Write textual message <i>TEXT</i> to file descriptor <i>FD</i>.</dd> 
<dt><b>exit </b><i>TEXT</i></dt> 
<dd>Write textual message <i>TEXT</i> to standard error. Similar to <pre>
<b>exit 2 </b><i>TEXT</i>
    </pre> <p>In both cases the <i>TEXT</i> argument can be either a quoted string, or an identifier.</p> </dd>
</dl>
<p>If it is a quoted string, it is subject to backreference interpretation and variable expansion.</p>
<p>If <i>TEXT</i> is an identifier, it must be the name of a predefined error message (see the list in the discussion of the <b>message</b> statement in <b>global</b> section, above).</p> <h3>Interactive access</h3>
<p>Sometimes it may be necessary to allow some group of users limited access to interactive shells. GNU <b>rush</b> contains provisions for such usage. When it is invoked without '-c' it assumes interactive usage. In this case only rules explicitly marked as interactive are considered, the rest of rules is ignored.</p>
<dl> 
<dt><b>interactive </b><i>BOOL</i></dt> 
<dd>If BOOL is true (see the <b>acct</b> statement above for allowed values), this statement marks the rule it appears in as interactive. This rule will match only if <b>rush</b> is invoked without command line arguments.</dd>
</dl>
<p>Unless command line transformations are applied, interactive rule finishes by executing <b>/bin/sh</b>. The first word in the command line (<b>argv[0]</b>) is normally set to the base name of the command being executed prefixed by a minus character.</p>
<p>An example</p>
<pre>
rule login
  interactive true
  group rshell
  map program /etc/rush.shell : ${user} 1 2
  set [0] = ${program} ~ &quot;s|^.*/||;s,^,-r,&quot;
rule nologin
  interactive true
  exit You don't have interactive access to this machine.
</pre>
<p>The <b>login</b> rule will match interactive user requests if the user is a member of the group <b>rshell</b>. It looks up the shell to use for this in the file <b>/etc/rush.shell</b>. This map file consists of two fields, separated by a colon. If the shell is found, its base name, prefixed with <b>-r</b>, will be used as <b>argv[0]</b> (this indicates a restricted login shell). Otherwise, the trap rule <b>nologin</b> will be matched, which will output the given diagnostics message and terminate <b>rush</b>.</p> <h3>Localization</h3>
<p>The following statement allow you to provide translations (localizations) for the messages in your <b>rush</b> configuration:</p>
<dl> 
<dt><b>locale </b><i>NAME</i></dt> 
<dd>Set the locale name. To specify empty locale, use &quot;&quot; as <i>NAME</i> (recall that empty locale name means to use the value of the environment variable 'LC_ALL' as locale name).</dd> 
<dt><b>locale-dir </b><i>NAME</i></dt> 
<dd>Set the name of the locale directory.</dd> 
<dt><b>text-domain </b><i>NAME</i></dt> 
<dd>Set the textual domain name.</dd>
</dl>
<p>An example:</p>
<pre>
rule l10n
  locale &quot;pl_PL&quot;
  text-domain &quot;rush-config&quot;
  fall-through
</pre>
 <h3>include</h3>
<p>The <b>include</b> statement forces inclusion of the named file in that file location:</p>
<dl> 
<dt><b>include </b><i>FILE</i></dt> 

</dl>
<p>The statement is evaluated when parsing the configuration file, which means that <i>FILE</i> undergoes only tilde expansion: the two characters <b>~/</b> appearing at the beginning of file name are replaced with the full path name of the current user's home directory.</p>
<p>If <i>FILE</i> is a directory, that directory is searched for a file whose name coincides with the current user name. If such a file is found, it is included.</p>
<p>In any case, if the named file does not exist, no error is reported, and parsing of the configuration file continues.</p>
<p>Before including the file <b>rush</b> checks if it is secure, using the criteria set in the <b>include-security</b> statement. See its description in the <b>global</b> section, above.</p>
<p>The <b>include</b> statement can be used only within a rule. The included file may not contain <b>rule</b> and <b>global</b> statements.</p> <h2>SEE ALSO</h2>
<p><b>rush</b>(8), <b>rushlast</b>(1), <b>rushwho</b>(1).</p> <h2>AUTHORS</h2>
<p>Sergey Poznyakoff</p> <h2>BUG REPORTS</h2>
<p>Report bugs to &lt;bug-rush@gnu.org.ua&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016-2019 Sergey Poznyakoff <br/> License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>

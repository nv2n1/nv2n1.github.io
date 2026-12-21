---
title: "qsub(1)"
name: "qsub"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qsub/"
description: "qsub – submit a script"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>qsub – submit a script</p> <h2>SYNOPSIS</h2>
<pre><code>qsub [-a date_time] [-A account_string] [-c interval]
    [-C directive_prefix] [-e path_name] [-h] [-j join_list]
    [-k keep_list] [-m mail_options] [-M mail_list] [-N name]
    [-o path_name] [-p priority] [-q destination] [-r y|n]
    [-S path_name_list] [-u user_list] [-v variable_list] [-V]
    [-z] [script]</code></pre><h2>DESCRIPTION</h2>
<p>To submit a script is to create a batch job that executes the script. A script is submitted by a request to a batch server. The <i>qsub</i> utility is a user-accessible batch client that submits a script.</p>
<p>Upon successful completion, the <i>qsub</i> utility shall have created a batch job that will execute the submitted script.</p>
<p>The <i>qsub</i> utility shall submit a script by sending a <i>Queue Job Request</i> to a batch server.</p>
<p>The <i>qsub</i> utility shall place the value of the following environment variables in the <i>Variable_List</i> attribute of the batch job: <i>HOME</i>, <i>LANG</i>, <i>LOGNAME</i>, <i>PATH</i>, <i>MAIL</i>, <i>SHELL</i>, and <i>TZ</i>. The name of the environment variable shall be the current name prefixed with the string PBS_O_.</p>
<dl> 
<dt><b>Note:</b></dt> 
<dd>If the current value of the <i>HOME</i> variable in the environment space of the <i>qsub</i> utility is <b>/aa/bb/cc</b>, then <i>qsub</i> shall place <i>PBS_O_HOME</i>=<b>/aa/bb/cc</b> in the <i>Variable_List</i> attribute of the batch job.</dd>
</dl>
<p>In addition to the variables described above, the <i>qsub</i> utility shall add the following variables with the indicated values to the variable list:</p>
<dl> 
<dt><i>PBS_O_WORKDIR</i></dt> 
<dd>The absolute path of the current working directory of the <i>qsub</i> utility process.</dd> 
<dt><i>PBS_O_HOST</i></dt> 
<dd>The name of the host on which the <i>qsub</i> utility is running.</dd>
</dl> <h2>OPTIONS</h2>
<p>The <i>qsub</i> utility shall conform to the Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>.</p>
<p>The following options shall be supported by the implementation:</p>
<dl> 
<dt><b>-a </b><i>date_time</i></dt> 
<dd>Define the time at which a batch job becomes eligible for execution.</dd>
</dl> <p>The <i>qsub</i> utility shall accept an option-argument that conforms to the syntax of the <i>time</i> operand of the <i>touch</i> utility.</p>
<p> <br/> <b>Table 4-19: Environment Variable Values (Utilities)</b> <br/>
</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>Variable Name</b></td> <td style="text-align: center;"><b>Value at qsub Time</b></td> </tr> <tr> <td style="border-right-style: solid;"><i>PBS_O_HOME</i></td> <td><i>HOME</i></td> </tr> <tr> <td style="border-right-style: solid;"><i>PBS_O_HOST</i></td> <td><i></i>Client host name<i></i></td> </tr> <tr> <td style="border-right-style: solid;"><i>PBS_O_LANG</i></td> <td><i>LANG</i></td> </tr> <tr> <td style="border-right-style: solid;"><i>PBS_O_LOGNAME</i></td> <td><i>LOGNAME</i></td> </tr> <tr> <td style="border-right-style: solid;"><i>PBS_O_PATH</i></td> <td><i>PATH</i></td> </tr> <tr> <td style="border-right-style: solid;"><i>PBS_O_MAIL</i></td> <td><i>MAIL</i></td> </tr> <tr> <td style="border-right-style: solid;"><i>PBS_O_SHELL</i></td> <td><i>SHELL</i></td> </tr> <tr> <td style="border-right-style: solid;"><i>PBS_O_TZ</i></td> <td><i>TZ</i></td> </tr> <tr> <td style="border-right-style: solid;"><i>PBS_O_WORKDIR</i></td> <td><i></i>Current working directory<i></i></td> </tr>
</table>
<dl> 
<dt><b>Note:</b></dt> 
<dd>The server that initiates execution of the batch job will add other variables to the batch job's environment; see <i>Section 3.2.2.1</i>, <i>Batch Job Execution</i>.</dd>
</dl>
<p>The <i>qsub</i> utility shall set the <i>Execution_Time</i> attribute of the batch job to the number of seconds since the Epoch that is equivalent to the local time expressed by the value of the <i>date_time</i> option-argument. The Epoch is defined in the Base Definitions volume of POSIX.1‐2017, <i>Section 3.150</i>, <i>Epoch</i>.</p>
<p>If the <b>-a</b> option is not presented to the <i>qsub</i> utility, the utility shall set the <i>Execution_Time</i> attribute of the batch job to a time (number of seconds since the Epoch) that is earlier than the time at which the utility exits.</p> <dl> 
<dt><b>-A </b><i>account_string</i></dt> 
<dd>Define the account to which the resource consumption of the batch job should be charged.</dd>
</dl> <p>The syntax of the <i>account_string</i> option-argument is unspecified.</p>
<p>The <i>qsub</i> utility shall set the <i>Account_Name</i> attribute of the batch job to the value of the <i>account_string</i> option-argument.</p>
<p>If the <b>-A</b> option is not presented to the <i>qsub</i> utility, the utility shall omit the <i>Account_Name</i> attribute from the attributes of the batch job.</p> <dl> 
<dt><b>-c </b><i>interval</i></dt> 
<dd>Define whether the batch job should be checkpointed, and if so, how often.</dd>
</dl> <p>The <i>qsub</i> utility shall accept a value for the interval option-argument that is one of the following:</p>
<dl> 
<dt>n</dt> 
<dd>No checkpointing shall be performed on the batch job (NO_CHECKPOINT).</dd> 
<dt>s</dt> 
<dd>Checkpointing shall be performed only when the batch server is shut down (CHECKPOINT_AT_SHUTDOWN).</dd> 
<dt>c</dt> 
<dd>Automatic periodic checkpointing shall be performed at the <i>Minimum_Cpu_Interval</i> attribute of the batch queue, in units of CPU minutes (CHECKPOINT_AT_MIN_CPU_INTERVAL).</dd> 
<dt>c=<i>minutes</i></dt> 
<dd>Automatic periodic checkpointing shall be performed every <i>minutes</i> of CPU time, or every <i>Minimum_Cpu_Interval</i> minutes, whichever is greater. The <i>minutes</i> argument shall conform to the syntax for unsigned integers and shall be greater than zero.</dd>
</dl>
<p>The <i>qsub</i> utility shall set the <i>Checkpoint</i> attribute of the batch job to the value of the <i>interval</i> option-argument.</p>
<p>If the <b>-c</b> option is not presented to the <i>qsub</i> utility, the utility shall set the <i>Checkpoint</i> attribute of the batch job to the single character <b>'u'</b> (CHECKPOINT_UNSPECIFIED).</p> <dl> 
<dt><b>-C </b><i>directive_prefix</i></dt> 
<dd>Define the prefix that declares a directive to the <i>qsub</i> utility within the script.</dd>
</dl> <p>The <i>directive_prefix</i> is not a batch job attribute; it affects the behavior of the <i>qsub</i> utility.</p>
<p>If the <b>-C</b> option is presented to the <i>qsub</i> utility, and the value of the <i>directive_prefix</i> option-argument is the null string, the utility shall not scan the script file for directives. If the <b>-C</b> option is not presented to the <i>qsub</i> utility, then the value of the <i>PBS_DPREFIX</i> environment variable is used. If the environment variable is not defined, then #PBS encoded in the portable character set is the default.</p> <dl> 
<dt><b>-e </b><i>path_name</i></dt> 
<dd>Define the path to be used for the standard error stream of the batch job.</dd>
</dl> <p>The <i>qsub</i> utility shall accept a <i>path_name</i> option-argument which can be preceded by a host name element of the form <i>hostname</i>:.</p>
<p>If the <i>path_name</i> option-argument constitutes an absolute pathname, the <i>qsub</i> utility shall set the <i>Error_Path</i> attribute of the batch job to the value of the <i>path_name</i> option-argument.</p>
<p>If the <i>path_name</i> option-argument constitutes a relative pathname and no host name element is specified, the <i>qsub</i> utility shall set the <i>Error_Path</i> attribute of the batch job to the value of the absolute pathname derived by expanding the <i>path_name</i> option-argument relative to the current directory of the process executing <i>qsub</i>.</p>
<p>If the <i>path_name</i> option-argument constitutes a relative pathname and a host name element is specified, the <i>qsub</i> utility shall set the <i>Error_Path</i> attribute of the batch job to the value of the <i>path_name</i> option-argument without expansion. The host name element shall be included.</p>
<p>If the <i>path_name</i> option-argument does not include a host name element, the <i>qsub</i> utility shall prefix the pathname with <i>hostname</i>:, where <i>hostname</i> is the name of the host upon which the <i>qsub</i> utility is being executed.</p>
<p>If the <b>-e</b> option is not presented to the <i>qsub</i> utility, the utility shall set the <i>Error_Path</i> attribute of the batch job to the host name and path of the current directory of the submitting process and the default filename.</p>
<p>The default filename for standard error has the following format:</p>
 <pre><i>job_name</i>.e<i>sequence_number</i></pre> <dl> 
<dt><b>-h</b></dt> 
<dd>Specify that a USER hold is applied to the batch job.</dd>
</dl> <p>The <i>qsub</i> utility shall set the value of the <i>Hold_Types</i> attribute of the batch job to the value USER.</p>
<p>If the <b>-h</b> option is not presented to the <i>qsub</i> utility, the utility shall set the <i>Hold_Types</i> attribute of the batch job to the value NO_HOLD.</p> <dl> 
<dt><b>-j </b><i>join_list</i></dt> 
<dd>Define which streams of the batch job are to be merged. The <i>qsub</i> <b>-j</b> option shall accept a value for the <i>join_list</i> option-argument that is a string of alphanumeric characters in the portable character set (see the Base Definitions volume of POSIX.1‐2017, <i>Section 6.1</i>, <i>Portable Character Set</i>).</dd>
</dl> <p>The <i>qsub</i> utility shall accept a <i>join_list</i> option-argument that consists of one or more of the characters <b>'e'</b> and <b>'o'</b>, or the single character <b>'n'</b>.</p>
<p>All of the other batch job output streams specified will be merged into the output stream represented by the character listed first in the <i>join_list</i> option-argument.</p>
<p>For each unique character in the <i>join_list</i> option-argument, the <i>qsub</i> utility shall add a value to the <i>Join_Path</i> attribute of the batch job as follows, each representing a different batch job stream to join:</p>
<dl> 
<dt>e</dt> 
<dd>The standard error of the batch job (JOIN_STD_ERROR).</dd> 
<dt>o</dt> 
<dd>The standard output of the batch job (JOIN_STD_OUTPUT).</dd>
</dl>
<p>An existing <i>Join_Path</i> attribute can be cleared by the following join type:</p>
<dl> 
<dt>n</dt> 
<dd>NO_JOIN</dd>
</dl>
<p>If <b>'n'</b> is specified, then no files are joined. The <i>qsub</i> utility shall consider it an error if any join type other than <b>'n'</b> is combined with join type <b>'n'</b>.</p>
<p>Strictly conforming applications shall not repeat any of the characters <b>'e'</b>, <b>'o'</b>, or <b>'n'</b> within the <i>join_list</i> option-argument. The <i>qsub</i> utility shall permit the repetition of characters, but shall not assign additional meaning to the repeated characters.</p>
<p>An implementation may define other join types. The conformance document for an implementation shall describe any additional batch job streams, how they are specified, their internal behavior, and how they affect the behavior of the utility.</p>
<p>If the <b>-j</b> option is not presented to the <i>qsub</i> utility, the utility shall set the value of the <i>Join_Path</i> attribute of the batch job to NO_JOIN.</p> <dl> 
<dt><b>-k </b><i>keep_list</i></dt> 
<dd>Define which output of the batch job to retain on the execution host.</dd>
</dl> <p>The <i>qsub</i> <b>-k</b> option shall accept a value for the <i>keep_list</i> option-argument that is a string of alphanumeric characters in the portable character set (see the Base Definitions volume of POSIX.1‐2017, <i>Section 6.1</i>, <i>Portable Character Set</i>).</p>
<p>The <i>qsub</i> utility shall accept a <i>keep_list</i> option-argument that consists of one or more of the characters <b>'e'</b> and <b>'o'</b>, or the single character <b>'n'</b>.</p>
<p>For each unique character in the <i>keep_list</i> option-argument, the <i>qsub</i> utility shall add a value to the <i>Keep_Files</i> attribute of the batch job as follows, each representing a different batch job stream to keep:</p>
<dl> 
<dt>e</dt> 
<dd>The standard error of the batch job (KEEP_STD_ERROR).</dd> 
<dt>o</dt> 
<dd>The standard output of the batch job (KEEP_STD_OUTPUT).</dd>
</dl>
<p>If both <b>'e'</b> and <b>'o'</b> are specified, then both files are retained. An existing <i>Keep_Files</i> attribute can be cleared by the following keep type:</p>
<dl> 
<dt>n</dt> 
<dd>NO_KEEP</dd>
</dl>
<p>If <b>'n'</b> is specified, then no files are retained. The <i>qsub</i> utility shall consider it an error if any keep type other than <b>'n'</b> is combined with keep type <b>'n'</b>.</p>
<p>Strictly conforming applications shall not repeat any of the characters <b>'e'</b>, <b>'o'</b>, or <b>'n'</b> within the <i>keep_list</i> option-argument. The <i>qsub</i> utility shall permit the repetition of characters, but shall not assign additional meaning to the repeated characters.</p>
<p>An implementation may define other keep types. The conformance document for an implementation shall describe any additional keep types, how they are specified, their internal behavior, and how they affect the behavior of the utility. If the <b>-k</b> option is not presented to the <i>qsub</i> utility, the utility shall set the <i>Keep_Files</i> attribute of the batch job to the value NO_KEEP.</p> <dl> 
<dt><b>-m </b><i>mail_options</i></dt> 
<dd>Define the points in the execution of the batch job at which the batch server that manages the batch job shall send mail about a change in the state of the batch job.</dd>
</dl> <p>The <i>qsub</i> <b>-m</b> option shall accept a value for the <i>mail_options</i> option-argument that is a string of alphanumeric characters in the portable character set (see the Base Definitions volume of POSIX.1‐2017, <i>Section 6.1</i>, <i>Portable Character Set</i>).</p>
<p>The <i>qsub</i> utility shall accept a value for the <i>mail_options</i> option-argument that is a string of one or more of the characters <b>'e'</b>, <b>'b'</b>, and <b>'a'</b>, or the single character <b>'n'</b>.</p>
<p>For each unique character in the <i>mail_options</i> option-argument, the <i>qsub</i> utility shall add a value to the <i>Mail_Users</i> attribute of the batch job as follows, each representing a different time during the life of a batch job at which to send mail:</p>
<dl> 
<dt>e</dt> 
<dd>MAIL_AT_EXIT</dd> 
<dt>b</dt> 
<dd>MAIL_AT_BEGINNING</dd> 
<dt>a</dt> 
<dd>MAIL_AT_ABORT</dd>
</dl>
<p>If any of these characters are duplicated in the <i>mail_options</i> option-argument, the duplicates shall be ignored.</p>
<p>An existing <i>Mail_Points</i> attribute can be cleared by the following mail type:</p>
<dl> 
<dt>n</dt> 
<dd>NO_MAIL</dd>
</dl>
<p>If <b>'n'</b> is specified, then mail is not sent. The <i>qsub</i> utility shall consider it an error if any mail type other than <b>'n'</b> is combined with mail type <b>'n'</b>.</p>
<p>Strictly conforming applications shall not repeat any of the characters <b>'e'</b>, <b>'b'</b>, <b>'a'</b>, or <b>'n'</b> within the <i>mail_options</i> option-argument.</p>
<p>The <i>qsub</i> utility shall permit the repetition of characters, but shall not assign additional meaning to the repeated characters. An implementation may define other mail types. The conformance document for an implementation shall describe any additional mail types, how they are specified, their internal behavior, and how they affect the behavior of the utility.</p>
<p>If the <b>-m</b> option is not presented to the <i>qsub</i> utility, the utility shall set the <i>Mail_Points</i> attribute to the value MAIL_AT_ABORT.</p> <dl> 
<dt><b>-M </b><i>mail_list</i></dt> 
<dd>Define the list of users to which a batch server that executes the batch job shall send mail, if the server sends mail about the batch job.</dd>
</dl> <p>The syntax of the <i>mail_list</i> option-argument is unspecified.</p>
<p>If the implementation of the <i>qsub</i> utility uses a name service to locate users, the utility should accept the syntax used by the name service.</p>
<p>If the implementation of the <i>qsub</i> utility does not use a name service to locate users, the implementation should accept the following syntax for user names:</p>
 <pre><i>mail_address</i><b>[</b>,,<i>mail_address</i>,, ...<b>]</b></pre> <p>The interpretation of <i>mail_address</i> is implementation-defined.</p>
<p>The <i>qsub</i> utility shall set the <i>Mail_Users</i> attribute of the batch job to the value of the <i>mail_list</i> option-argument.</p>
<p>If the <b>-M</b> option is not presented to the <i>qsub</i> utility, the utility shall place only the user name and host name for the current process in the <i>Mail_Users</i> attribute of the batch job.</p> <dl> 
<dt><b>-N </b><i>name</i></dt> 
<dd>Define the name of the batch job.</dd>
</dl> <p>The <i>qsub</i> <b>-N</b> option shall accept a value for the <i>name</i> option-argument that is a string of up to 15 alphanumeric characters in the portable character set (see the Base Definitions volume of POSIX.1‐2017, <i>Section 6.1</i>, <i>Portable Character Set</i>) where the first character is alphabetic.</p>
<p>The <i>qsub</i> utility shall set the value of the <i>Job_Name</i> attribute of the batch job to the value of the <i>name</i> option-argument.</p>
<p>If the <b>-N</b> option is not presented to the <i>qsub</i> utility, the utility shall set the <i>Job_Name</i> attribute of the batch job to the name of the <i>script</i> argument from which the directory specification if any, has been removed.</p>
<p>If the <b>-N</b> option is not presented to the <i>qsub</i> utility, and the script is read from standard input, the utility shall set the <i>Job_Name</i> attribute of the batch job to the value STDIN.</p> <dl> 
<dt><b>-o </b><i>path_name</i></dt> 
<dd>Define the path for the standard output of the batch job.</dd>
</dl> <p>The <i>qsub</i> utility shall accept a <i>path_name</i> option-argument that conforms to the syntax of the <i>path_name</i> element defined in the System Interfaces volume of POSIX.1‐2017, which can be preceded by a host name element of the form <i>hostname</i>:.</p>
<p>If the <i>path_name</i> option-argument constitutes an absolute pathname, the <i>qsub</i> utility shall set the <i>Output_Path</i> attribute of the batch job to the value of the <i>path_name</i> option-argument without expansion.</p>
<p>If the <i>path_name</i> option-argument constitutes a relative pathname and no host name element is specified, the <i>qsub</i> utility shall set the <i>Output_Path</i> attribute of the batch job to the pathname derived by expanding the value of the <i>path_name</i> option-argument relative to the current directory of the process executing the <i>qsub</i>.</p>
<p>If the <i>path_name</i> option-argument constitutes a relative pathname and a host name element is specified, the <i>qsub</i> utility shall set the <i>Output_Path</i> attribute of the batch job to the value of the <i>path_name</i> option-argument without expansion.</p>
<p>If the <i>path_name</i> option-argument does not specify a host name element, the <i>qsub</i> utility shall prefix the pathname with <i>hostname</i>:, where <i>hostname</i> is the name of the host upon which the <i>qsub</i> utility is executing.</p>
<p>If the <b>-o</b> option is not presented to the <i>qsub</i> utility, the utility shall set the <i>Output_Path</i> attribute of the batch job to the host name and path of the current directory of the submitting process and the default filename.</p>
<p>The default filename for standard output has the following format:</p>
 <pre><i>job_name</i>.o<i>sequence_number</i></pre> <dl> 
<dt><b>-p </b><i>priority</i></dt> 
<dd>Define the priority the batch job should have relative to other batch jobs owned by the batch server.</dd>
</dl> <p>The <i>qsub</i> utility shall set the <i>Priority</i> attribute of the batch job to the value of the <i>priority</i> option-argument.</p>
<p>If the <b>-p</b> option is not presented to the <i>qsub</i> utility, the value of the <i>Priority</i> attribute is implementation-defined.</p>
<p>The <i>qsub</i> utility shall accept a value for the <i>priority</i> option-argument that conforms to the syntax for signed decimal integers, and which is not less than -1024 and not greater than 1023.</p> <dl> 
<dt><b>-q </b><i>destination</i></dt> 
<dd>Define the destination of the batch job.</dd>
</dl> <p>The destination is not a batch job attribute; it determines the batch server, and possibly the batch queue, to which the <i>qsub</i> utility batch queues the batch job.</p>
<p>The <i>qsub</i> utility shall submit the script to the batch server named by the <i>destination</i> option-argument or the server that owns the batch queue named in the <i>destination</i> option-argument.</p>
<p>The <i>qsub</i> utility shall accept an option-argument for the <b>-q</b> option that conforms to the syntax for a destination (see <i>Section 3.3.2</i>, <i>Destination</i>).</p>
<p>If the <b>-q</b> option is not presented to the <i>qsub</i> utility, the <i>qsub</i> utility shall submit the batch job to the default destination. The mechanism for determining the default destination is implementation-defined.</p> <dl> 
<dt><b>-r </b><i>y</i>|<i>n</i></dt> 
<dd>Define whether the batch job is rerunnable.</dd>
</dl> <p>If the value of the option-argument is <i>y</i>, the <i>qsub</i> utility shall set the <i>Rerunable</i> attribute of the batch job to TRUE.</p>
<p>If the value of the option-argument is <i>n</i>, the <i>qsub</i> utility shall set the <i>Rerunable</i> attribute of the batch job to FALSE.</p>
<p>If the <b>-r</b> option is not presented to the <i>qsub</i> utility, the utility shall set the <i>Rerunable</i> attribute of the batch job to TRUE.</p> <dl> 
<dt><b>-S </b><i>path_name_list</i></dt> 
<dd>Define the pathname to the shell under which the batch job is to execute.</dd>
</dl> <p>The <i>qsub</i> utility shall accept a <i>path_name_list</i> option-argument that conforms to the following syntax:</p>
 <pre><i>pathname</i><b>[</b>@<i>host</i><b>][</b>,,<i>pathname</i><b>[</b>@<i>host</i><b>]</b>,, ...<b>]</b></pre> <p>The <i>qsub</i> utility shall allow only one pathname for a given host name. The <i>qsub</i> utility shall allow only one pathname that is missing a corresponding host name.</p>
<p>The <i>qsub</i> utility shall add a value to the <i>Shell_Path_List</i> attribute of the batch job for each entry in the <i>path_name_list</i> option-argument.</p>
<p>If the <b>-S</b> option is not presented to the <i>qsub</i> utility, the utility shall set the <i>Shell_Path_List</i> attribute of the batch job to the null string.</p>
<p>The conformance document for an implementation shall describe the mechanism used to set the default shell and determine the current value of the default shell. An implementation shall provide a means for the installation to set the default shell to the login shell of the user under which the batch job is to execute. See <i>Section 3.3.3</i>, <i>Multiple Keyword-Value Pairs</i> for a means of removing <i>keyword</i>=<i>value</i> (and <i>value</i>@<i>keyword</i>) pairs and other general rules for list-oriented batch job attributes.</p> <dl> 
<dt><b>-u </b><i>user_list</i></dt> 
<dd>Define the user name under which the batch job is to execute.</dd>
</dl> <p>The <i>qsub</i> utility shall accept a <i>user_list</i> option-argument that conforms to the following syntax:</p>
 <pre><i>username</i><b>[</b>@<i>host</i><b>][</b>,,<i>username</i><b>[</b>@<i>host</i><b>]</b>,, ...<b>]</b></pre> <p>The <i>qsub</i> utility shall accept only one user name that is missing a corresponding host name. The <i>qsub</i> utility shall accept only one user name per named host.</p>
<p>The <i>qsub</i> utility shall add a value to the <i>User_List</i> attribute of the batch job for each entry in the <i>user_list</i> option-argument.</p>
<p>If the <b>-u</b> option is not presented to the <i>qsub</i> utility, the utility shall set the <i>User_List</i> attribute of the batch job to the user name from which the utility is executing. See <i>Section 3.3.3</i>, <i>Multiple Keyword-Value Pairs</i> for a means of removing <i>keyword</i>=<i>value</i> (and <i>value</i>@<i>keyword</i>) pairs and other general rules for list-oriented batch job attributes.</p> <dl> 
<dt><b>-v </b><i>variable_list</i></dt> 
<dd>Add to the list of variables that are exported to the session leader of the batch job.</dd>
</dl> <p>A <i>variable_list</i> is a set of strings of either the form &lt;<i>variable</i>&gt; or &lt;<i>variable</i>=<i>value</i>&gt;, delimited by &lt;comma&gt; characters.</p>
<p>If the <b>-v</b> option is presented to the <i>qsub</i> utility, the utility shall also add, to the environment <i>Variable_List</i> attribute of the batch job, every variable named in the environment <i>variable_list</i> option-argument and, optionally, values of specified variables.</p>
<p>If a value is not provided on the command line, the <i>qsub</i> utility shall set the value of each variable in the environment <i>Variable_List</i> attribute of the batch job to the value of the corresponding environment variable for the process in which the utility is executing; see <i>Table 4-19, Environment Variable Values (Utilities)</i>.</p>
<p>A conforming application shall not repeat a variable in the environment <i>variable_list</i> option-argument.</p>
<p>The <i>qsub</i> utility shall not repeat a variable in the environment <i>Variable_List</i> attribute of the batch job. See <i>Section 3.3.3</i>, <i>Multiple Keyword-Value Pairs</i> for a means of removing <i>keyword</i>=<i>value</i> (and <i>value</i>@<i>keyword</i>) pairs and other general rules for list-oriented batch job attributes.</p> <dl> 
<dt><b>-V</b></dt> 
<dd>Specify that all of the environment variables of the process are exported to the context of the batch job.</dd>
</dl> <p>The <i>qsub</i> utility shall place every environment variable in the process in which the utility is executing in the list and shall set the value of each variable in the attribute to the value of that variable in the process.</p> <dl> 
<dt><b>-z</b></dt> 
<dd>Specify that the utility does not write the batch <i>job_identifier</i> of the created batch job to standard output.</dd>
</dl> <p>If the <b>-z</b> option is presented to the <i>qsub</i> utility, the utility shall not write the batch <i>job_identifier</i> of the created batch job to standard output.</p>
<p>If the <b>-z</b> option is not presented to the <i>qsub</i> utility, the utility shall write the identifier of the created batch job to standard output.</p> <h2>OPERANDS</h2>
<p>The <i>qsub</i> utility shall accept a <i>script</i> operand that indicates the path to the script of the batch job.</p>
<p>If the <i>script</i> operand is not presented to the <i>qsub</i> utility, or if the operand is the single-character string <b>'-'</b>, the utility shall read the script from standard input.</p>
<p>If the script represents a partial path, the <i>qsub</i> utility shall expand the path relative to the current directory of the process executing the utility.</p> <h2>STDIN</h2>
<p>The <i>qsub</i> utility reads the script of the batch job from standard input if the script operand is omitted or is the single character <b>'-'</b>.</p> <h2>INPUT FILES</h2>
<p>In addition to binding the file indicated by the <i>script</i> operand to the batch job, the <i>qsub</i> utility reads the script file and acts on directives in the script.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>qsub</i>:</p>
<dl> 
<dt><i>LANG</i></dt> 
<dd>Provide a default value for the internationalization variables that are unset or null. (See the Base Definitions volume of POSIX.1‐2017, <i>Section 8.2</i>, <i>Internationalization Variables</i> the precedence of internationalization variables used to determine the values of locale categories.)</dd> 
<dt><i>LC_ALL</i></dt> 
<dd>If set to a non-empty string value, override the values of all the other internationalization variables.</dd> 
<dt><i>LC_CTYPE</i></dt> 
<dd>Determine the locale for the interpretation of sequences of bytes of text data as characters (for example, single-byte as opposed to multi-byte characters in arguments).</dd> 
<dt><i>LC_MESSAGES</i></dt> 
<dd>Determine the locale that should be used to affect the format and contents of diagnostic messages written to standard error.</dd> 
<dt><i>LOGNAME</i></dt> 
<dd>Determine the login name of the user.</dd> 
<dt><i>PBS_DPREFIX</i></dt> 
<dd>Determine the default prefix for directives within the script.</dd> 
<dt><i>SHELL</i></dt> 
<dd>Determine the pathname of the preferred command language interpreter of the user.</dd> 
<dt><i>TZ</i></dt> 
<dd>Determine the timezone used to interpret the <i>date-time</i> option-argument. If <i>TZ</i> is unset or null, an unspecified default timezone shall be used.</dd>
</dl> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Once created, a batch job exists until it exits, aborts, or is deleted.</p>
<p>After a batch job is created by the <i>qsub</i> utility, batch servers might route, execute, modify, or delete the batch job.</p> <h2>STDOUT</h2>
<p>The <i>qsub</i> utility writes the batch <i>job_identifier</i> assigned to the batch job to standard output, unless the <b>-z</b> option is specified.</p> <h2>STDERR</h2>
<p>The standard error shall be used only for diagnostic messages.</p> <h2>OUTPUT FILES</h2>
<p>None.</p> <h2>EXTENDED DESCRIPTION</h2> <h3>Script Preservation</h3>
<p>The <i>qsub</i> utility shall make the script available to the server executing the batch job in such a way that the server executes the script as it exists at the time of submission.</p>
<p>The <i>qsub</i> utility can send a copy of the script to the server with the <i>Queue Job Request</i> or store a temporary copy of the script in a location specified to the server.</p> <h3>Option Specification</h3>
<p>A script can contain directives to the <i>qsub</i> utility.</p>
<p>The <i>qsub</i> utility shall scan the lines of the script for directives, skipping blank lines, until the first line that begins with a string other than the directive string; if directives occur on subsequent lines, the utility shall ignore those directives.</p>
<p>Lines are separated by a &lt;newline&gt;. If the first line of the script begins with <b>&quot;#!&quot;</b> or a &lt;colon&gt; (<b>':'</b>), then it is skipped. The <i>qsub</i> utility shall process a line in the script as a directive if and only if the string of characters from the first non-white-space character on the line until the first &lt;space&gt; or &lt;tab&gt; on the line match the directive prefix. If a line in the script contains a directive and the final characters of the line are &lt;backslash&gt; and &lt;newline&gt;, then the next line shall be interpreted as a continuation of that directive.</p>
<p>The <i>qsub</i> utility shall process the options and option-arguments contained on the directive prefix line using the same syntax as if the options were input on the <i>qsub</i> utility.</p>
<p>The <i>qsub</i> utility shall continue to process a directive prefix line until after a &lt;newline&gt; is encountered. An implementation may ignore lines which, according to the syntax of the shell that will interpret the script, are comments. An implementation shall describe in the conformance document the format of any shell comments that it will recognize.</p>
<p>If an option is present in both a directive and the arguments to the <i>qsub</i> utility, the utility shall ignore the option and the corresponding option-argument, if any, in the directive.</p>
<p>If an option that is present in the directive is not present in the arguments to the <i>qsub</i> utility, the utility shall process the option and the option-argument, if any.</p>
<p>In order of preference, the <i>qsub</i> utility shall select the directive prefix from one of the following sources:</p>
<dl> 
<dt> *</dt> 
<dd>If the <b>-C</b> option is presented to the utility, the value of the <i>directive_prefix</i> option-argument</dd> 
<dt> *</dt> 
<dd>If the environment variable <i>PBS_DPREFIX</i> is defined, the value of that variable</dd> 
<dt> *</dt> 
<dd>The four-character string <b>&quot;#PBS&quot;</b> encoded in the portable character set</dd>
</dl>
<p>If the <b>-C</b> option is present in the script file it shall be ignored.</p> <h2>EXIT STATUS</h2>
<p>The following exit values shall be returned:</p>
<dl> 
<dt> 0</dt> 
<dd>Successful completion.</dd> 
<dt>&gt;0</dt> 
<dd>An error occurred.</dd>
</dl> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>The <i>qsub</i> utility allows users to create a batch job that will process the script specified as the operand of the utility.</p>
<p>The options of the <i>qsub</i> utility allow users to control many aspects of the queuing and execution of a batch job.</p>
<p>The <b>-a</b> option allows users to designate the time after which the batch job will become eligible to run. By specifying an execution time, users can take advantage of resources at off-peak hours, synchronize jobs with chronologically predictable events, and perhaps take advantage of off-peak pricing of computing time. For these reasons and others, a timing option is existing practice on the part of almost every batch system, including NQS.</p>
<p>The <b>-A</b> option allows users to specify the account that will be charged for the batch job. Support for account is not mandatory for conforming batch servers.</p>
<p>The <b>-C</b> option allows users to prescribe the prefix for directives within the script file. The default prefix <b>&quot;#PBS&quot;</b> may be inappropriate if the script will be interpreted with an alternate shell, as specified by the <b>-S</b> option.</p>
<p>The <b>-c</b> option allows users to establish the checkpointing interval for their jobs. A checkpointing system, which is not defined by this volume of POSIX.1‐2017, allows recovery of a batch job at the most recent checkpoint in the event of a crash. Checkpointing is typically used for jobs that consume expensive computing time or must meet a critical schedule. Users should be allowed to make the tradeoff between the overhead of checkpointing and the risk to the timely completion of the batch job; therefore, this volume of POSIX.1‐2017 provides the checkpointing interval option. Support for checkpointing is optional for batch servers.</p>
<p>The <b>-e</b> option allows users to redirect the standard error streams of their jobs to a non-default path. For example, if the submitted script generally produces a great deal of useless error output, a user might redirect the standard error output to the null device. Or, if the file system holding the default location (the home directory of the user) has too little free space, the user might redirect the standard error stream to a file in another file system.</p>
<p>The <b>-h</b> option allows users to create a batch job that is held until explicitly released. The ability to create a held job is useful when some external event must complete before the batch job can execute. For example, the user might submit a held job and release it when the system load has dropped.</p>
<p>The <b>-j</b> option allows users to merge the standard error of a batch job into its standard output stream, which has the advantage of showing the sequential relationship between output and error messages.</p>
<p>The <b>-m</b> option allows users to designate those points in the execution of a batch job at which mail will be sent to the submitting user, or to the account(s) indicated by the <b>-M</b> option. By requesting mail notification at points of interest in the life of a job, the submitting user, or other designated users, can track the progress of a batch job.</p>
<p>The <b>-N</b> option allows users to associate a name with the batch job. The job name in no way affects the processing of the batch job, but rather serves as a mnemonic handle for users. For example, the batch job name can help the user distinguish between multiple jobs listed by the <i>qstat</i> utility.</p>
<p>The <b>-o</b> option allows users to redirect the standard output stream. A user might, for example, wish to redirect to the null device the standard output stream of a job that produces copious yet superfluous output.</p>
<p>The <b>-P</b> option allows users to designate the relative priority of a batch job for selection from a queue.</p>
<p>The <b>-q</b> option allows users to specify an initial queue for the batch job. If the user specifies a routing queue, the batch server routes the batch job to another queue for execution or further routing. If the user specifies a non-routing queue, the batch server of the queue eventually executes the batch job.</p>
<p>The <b>-r</b> option allows users to control whether the submitted job will be rerun if the controlling batch node fails during execution of the batch job. The <b>-r</b> option likewise allows users to indicate whether or not the batch job is eligible to be rerun by the <i>qrerun</i> utility. Some jobs cannot be correctly rerun because of changes they make in the state of databases or other aspects of their environment. This volume of POSIX.1‐2017 specifies that the default, if the <b>-r</b> option is not presented to the utility, will be that the batch job cannot be rerun, since the result of rerunning a non-rerunnable job might be catastrophic.</p>
<p>The <b>-S</b> option allows users to specify the program (usually a shell) that will be invoked to process the script of the batch job. This option has been modified to allow a list of shell names and locations associated with different hosts.</p>
<p>The <b>-u</b> option is useful when the submitting user is authorized to use more than one account on a given host, in which case the <b>-u</b> option allows the user to select from among those accounts. The option-argument is a list of user-host pairs, so that the submitting user can provide different user identifiers for different nodes in the event the batch job is routed. The <b>-u</b> option provides a lot of flexibility to accommodate sites with complex account structures. Users that have the same user identifier on all the hosts they are authorized to use will not need to use the <b>-u</b> option.</p>
<p>The <b>-V</b> option allows users to export all their current environment variables, as of the time the batch job is submitted, to the context of the processes of the batch job.</p>
<p>The <b>-v</b> option allows users to export specific environment variables from their current process to the processes of the batch job.</p>
<p>The <b>-z</b> option allows users to suppress the writing of the batch job identifier to standard output. The <b>-z</b> option is an existing NQS practice that has been standardized.</p>
<p>Historically, the <i>qsub</i> utility has served the batch job-submission function in the NQS system, the existing practice on which it is based. Some changes and additions have been made to the <i>qsub</i> utility in this volume of POSIX.1‐2017, <i>vis-a-vis</i> NQS, as a result of the growing pool of experience with distributed batch systems.</p>
<p>The set of features of the <i>qsub</i> utility as defined in this volume of POSIX.1‐2017 appears to incorporate all the common existing practice on potentially conforming platforms.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The <i>qsub</i> utility may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i>Chapter 3</i>, <i>Batch Environment Services</i>, <i><i>qrerun</i></i>, <i><i>qstat</i></i>, <i><i>touch</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 3.150</i>, <i>Epoch</i>, <i>Section 6.1</i>, <i>Portable Character Set</i>, <i>Chapter 8</i>, <i>Environment Variables</i>, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>

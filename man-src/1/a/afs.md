---
title: "afs(1)"
name: "afs"
section: "1"
letter: "a"
url: "/docs/linux/man/1-afs/"
description: "afs – Introduction to AFS commands"
---

<p>afs – Introduction to AFS commands</p> <h2>DESCRIPTION</h2>
<p>AFS provides many commands that enable users and system administrators to use and customize its features. Many of the commands belong to the following categories, called <i>command suites</i>.</p>
<dl> 
<dt>backup</dt> 
<dd>Interface for configuring and operating the AFS Backup System.</dd> 
<dt>bos</dt> 
<dd>Interface to the Basic Overseer (BOS) Server for administering server processes and configuration files.</dd> 
<dt>fs</dt> 
<dd>Interface for administering access control lists (ACLs), the Cache Manager, and other miscellaneous file system functions.</dd> 
<dt>fstrace</dt> 
<dd>Interface for tracing Cache Manager operations when debugging problems.</dd> 
<dt>kas</dt> 
<dd>Interface to the Authentication Server for administering security and authentication information. This aspect of OpenAFS has been deprecated.</dd> 
<dt>pts</dt> 
<dd>Interface to the Protection Server for administering AFS ID and group membership information.</dd> 
<dt>uss</dt> 
<dd>Interface for automated administration of user accounts. Deprecated, may be removed from a future version of OpenAFS. See <b>uss</b> man page for more detail.</dd> 
<dt>vos</dt> 
<dd>Interface to the Volume Server and Volume Location (VL) Server for administering volumes.</dd>
</dl>
<p>In addition, there are several commands that do not belong to suites.</p> <h3>AFS Command Syntax</h3>
<p>AFS commands that belong to suites have the following structure:</p>
<p><i>command_suite</i> <i>operation_code</i> <b>-switch</b> &lt;<i>value</i>&gt;[+] [<b>-flag</b>]</p>
<p><i>Command Names</i></p>
<p>Together, the <i>command_suite</i> and <i>operation_code</i> make up the <i>command</i> <i>name</i>.</p>
<p>The <i>command_suite</i> specifies the group of related commands to which the command belongs, and indicates which command interpreter and server process perform the command. AFS has several command suites, including <b>bos</b>, <b>fs</b>, <b>kas</b>, <b>pts</b>, <b>uss</b> (deprecated) and <b>vos</b>. Some of these suites have an interactive mode in which the issuer omits the <i>operation_code</i> portion of the command name.</p>
<p>The <i>operation_code</i> tells the command interpreter and server process which action to perform. Most command suites include several operation codes. The man pages for each command name describe each operation code in detail, and the <i>OpenAFS Administration Guide</i> describes how to use them in the context of performing administrative tasks.</p>
<p>Several AFS commands do not belong to a suite and so their names do not have a <i>command_suite</i> portion. Their structure is otherwise similar to the commands in the suites.</p>
<p><i>Options</i></p>
<p>The term <i>option</i> refers to both arguments and flags, which are described in the following sections.</p>
<p><i>Arguments</i></p>
<p>One or more arguments can follow the command name. Arguments specify the entities on which to act while performing the command (for example, which server machine, server process, or file). To minimize the potential for error, provide a command's arguments in the order prescribed in its syntax definition.</p>
<p>Each argument has two parts, which appear in the indicated order:</p>
<ul> <li>The <i>switch</i> specifies the argument's type and is preceded by a hyphen (<b>-</b>). For instance, the switch <b>-server</b> usually indicates that the argument names a server machine. Switches can often be omitted, subject to the rules outlined in &quot;Conditions for Omitting Switches&quot;.</li> <li>The <i>value</i> names a particular entity of the type specified by the preceding switch. For example, the proper value for a <b>-server</b> switch is a server machine name like &quot;fs3.example.com&quot;. Unlike switches (which have a required form), values vary depending on what the issuer wants to accomplish. Values appear surrounded by angle brackets (&quot;&lt;&gt;&quot;) in command descriptions and the online help to show that they are user-supplied variable information.</li>
</ul>
<p>Some arguments accept multiple values, as indicated by trailing plus sign (&quot;+&quot;) in the command descriptions and online help. How many of a command's arguments take multiple values, and their ordering with respect to other arguments, determine when it is acceptable to omit switches. See &quot;Conditions for Omitting Switches&quot;.</p>
<p>Some commands have optional as well as required arguments; the command descriptions and online help show optional arguments in square brackets (&quot;[]&quot;).</p>
<p><i>Flags</i></p>
<p>Some commands have one or more flags, which specify the manner in which the command interpreter and server process perform the command, or what kind of output it produces. Flags are preceded by hyphens like switches, but they take no values. Although the command descriptions and online help generally list a command's flags after its arguments, there is no prescribed order for flags. They can appear anywhere on the command line following the operation code, except in between the parts of an argument. Flags are always optional.</p>
<p><i>An Example Command</i></p>
<p>The following example illustrates the different parts of a command that belongs to an AFS command suite.</p>

<pre>   % bos getdate -server fs1.example.com -file ptserver kaserver
</pre>
<p>where</p>
<ul> <li><b>bos</b> is the command suite. The BOS Server executes most of the commands in this suite.</li> <li><b>getdate</b> is the operation code. It tells the BOS Server on the specified server machine (in this case &quot;fs1.example.com&quot;) to report the modification dates of binary files in the local <i>/usr/lib/openafs</i> directory.</li> <li>&quot;-server fs1.example.com&quot; is one argument, with <b>-server</b> as the switch and &quot;fs1.example.com&quot; as the value. This argument specifies the server machine on which BOS Server is to collect and report binary dates.</li> <li>&quot;-file ptserver kaserver&quot; is an argument that takes multiple values. The switch is <b>-file</b> and the values are &quot;ptserver&quot; and &quot;kaserver&quot;. This argument tells the BOS Server to report the modification dates on the files <i>/usr/lib/openafs/kaserver</i> and <i>/usr/lib/openafs/ptserver</i>.</li>
</ul>
<p><i>Rules for Entering AFS Commands</i></p>
<p>Enter each AFS command on a single line (press &lt;Return&gt; only at the end of the command). Some commands in this document appear broken across multiple lines, but that is for legibility only.</p>
<p>Use a space to separate each element on a command line from its neighbors. Spaces rather than commas also separate multiple values of an argument.</p>
<p>In many cases, the issuer of a command can reduce the amount of typing necessary by using one or both of the following methods:</p>
<ul> <li>Omitting switches.</li> <li>Using accepted abbreviations for operation codes, switches (if they are included at all), and some types of values.</li>
</ul>
<p>The following sections explain the conditions for omitting or shortening parts of the command line. It is always acceptable to type a command in full, with all of its switches and no abbreviations.</p>
<p>Conditions for Omitting Switches</p>
<p>It is always acceptable to type the switch part of an argument, but in many cases it is not necessary. Specifically, switches can be omitted if the following conditions are met.</p>
<ul> <li>All of the command's required arguments appear in the order prescribed by the syntax statement.</li> <li>No switch is provided for any argument.</li> <li>There is only one value for each argument (but note the important exception discussed in the following paragraph).</li>
</ul>
<p>Omitting switches is possible only because there is a prescribed order for each command's arguments. When the issuer does not include switches, the command interpreter relies instead on the order of arguments; it assumes that the first element after the operation code is the command's first argument, the next element is the command's second argument, and so on. The important exception is when a command's final required argument accepts multiple values. In this case, the command interpreter assumes that the issuer has correctly provided one value for each argument up through the final one, so any additional values at the end belong to the final argument.</p>
<p>The following list describes the rules for omitting switches from the opposite perspective: an argument's switch must be provided when any of the following conditions apply.</p>
<ul> <li>The command's arguments do not appear in the prescribed order.</li> <li>An optional argument is omitted but a subsequent optional argument is provided.</li> <li>A switch is provided for a preceding argument.</li> <li>More than one value is supplied for a preceding argument (which must take multiple values, of course); without a switch on the current argument, the command interpreter assumes that the current argument is another value for the preceding argument.</li>
</ul>
<p>An Example of Omitting Switches</p>
<p>Consider again the example command from &quot;An Example Command&quot;.</p>

<pre>   % bos getdate -server fs1.example.com -file ptserver kaserver
</pre>
<p>This command has two required arguments: the server machine name (identified by the <b>-server</b> switch) and binary file name (identified by the <b>-file</b> switch). The second argument accepts multiple values. By complying with all three conditions, the issuer can omit the switches:</p>

<pre>   % bos getdate fs1.example.com ptserver kaserver
</pre>
<p>Because there are no switches, the bos command interpreter relies on the order of arguments. It assumes that the first element following the operation code, &quot;fs1.example.com&quot;, is the server machine name, and that the next argument, &quot;ptserver&quot;, is a binary file name. Then, because the command's second (and last) argument accepts multiple values, the command interpreter correctly interprets &quot;kaserver&quot; as an additional value for it.</p>
<p>On the other hand, the following is not acceptable because it violates the first two conditions in &quot;Conditions for Omitting Switches&quot;: even though there is only one value per argument, the arguments do not appear in the prescribed order, and a switch is provided for one argument but not the other.</p>

<pre>   % bos getdate ptserver -server fs1.example.com
</pre>
<p><i>Rules for Using Abbreviations and Aliases</i></p>
<p>This section explains how to abbreviate operation codes, option names, server machine names, partition names, and cell names. It is not possible to abbreviate other types of values.</p>
<p>Abbreviating Operation Codes</p>
<p>It is acceptable to abbreviate an operation code to the shortest form that still distinguishes it from the other operation codes in its suite.</p>
<p>For example, it is acceptable to shorten <b>bos install</b> to <b>bos i</b> because there are no other operation codes in the <b>bos</b> command suite that begin with the letter &quot;i&quot;. In contrast, there are several <b>bos</b> operation codes that start with the letter &quot;s&quot;, so the abbreviations must be longer to remain unambiguous:</p>
<dl> 
<dt><b>bos sa</b> for bos salvage</dt> 
 
<dt><b>bos seta</b> for bos setauth</dt> 
 
<dt><b>bos setc</b> for bos setcellname</dt> 
 
<dt><b>bos setr</b> for bos setrestart</dt> 
 
<dt><b>bos sh</b> for bos shutdown</dt> 
 
<dt><b>bos start</b> for bos start</dt> 
 
<dt><b>bos startu</b> for bos startup</dt> 
 
<dt><b>bos stat</b> for bos status</dt> 
 
<dt><b>bos sto</b> for bos stop</dt> 

</dl>
<p>In addition to abbreviations, some operation codes have an <i>alias</i>, a short form that is not derived by abbreviating the operation code to its shortest unambiguous form. For example, the alias for the <b>fs setacl</b> command is <b>fs sa</b>, whereas the shortest unambiguous abbreviation is <b>fs</b> <b>seta</b>.</p>
<p>There are two usual reasons an operation code has an alias:</p>
<ul> <li>Because the command is frequently issued, it is convenient to have a form shorter than the one derived by abbreviating. The <b>fs setacl</b> command is an example.</li> <li>Because the command's name has changed, but users of previous versions of AFS know the former name. For example, <b>bos listhosts</b> has the alias <b>bos getcell</b>, its former name. It is acceptable to abbreviate aliases to their shortest unambiguous form (for example, <b>bos getcell</b> to <b>bos</b> <b>getc</b>).</li>
</ul>
<p>Even if an operation code has an alias, it is still acceptable to use the shortest unambiguous form. Thus, the <b>fs setacl</b> command has three acceptable forms: <b>fs setacl</b> (the full form), <b>fs seta</b> (the shortest abbreviation), and <b>fs sa</b> (the alias).</p>
<p>Abbreviating Switches and Flags</p>
<p>It is acceptable to shorten a switch or flag to the shortest form that distinguishes it from the other switches and flags for its operation code. It is often possible to omit switches entirely, subject to the conditions listed in &quot;Conditions for Omitting Switches&quot;.</p>
<p>Abbreviating Server Machine Names</p>
<p>AFS server machines must have fully-qualified Internet-style host names (for example, &quot;fs1.example.com&quot;), but it is not always necessary to type the full name on the command line. AFS commands accept unambiguous shortened forms, but depend on the cell's name service (such as the Domain Name Service) or a local host table to resolve a shortened name to the fully-qualified equivalent when the command is issued.</p>
<p>Most commands also accept the dotted decimal form of the machine's IP address as an identifier.</p>
<p>Abbreviating Partition Names</p>
<p>Partitions that house AFS volumes must have names of the form <i>/vicepx</i> or <i>/vicepxx</i>, where the variable final portion is one or two lowercase letters. By convention, the first server partition created on a file server machine is called <i>/vicepa</i>, the second <i>/vicepb</i>, and so on. The <i>OpenAFS QuickStart Guide</i> explains how to configure and name a file server machine's partitions in preparation for storing AFS volumes on them.</p>
<p>When issuing AFS commands, you can abbreviate a partition name using any of the following forms:</p>

<pre>   /vicepa     =     vicepa      =      a      =      0
   /vicepb     =     vicepb      =      b      =      1
</pre>
<p>After /vicepz (for which the index is 25) comes</p>

<pre>   /vicepaa    =     vicepaa     =      aa     =      26
   /vicepab    =     vicepab     =      ab     =      27
</pre>
<p>and so on through</p>

<pre>   /vicepiv    =     vicepiv     =      iv     =      255
</pre>
<p><i>/vicepiv</i> is the last permissible AFS partition name. In practice it will not work well; stopping with <i>/vicepiu</i> is highly recommended.</p>
<p>Abbreviating Cell Names</p>
<p>A cell's full name usually matches its Internet domain name (such as <b>example.org</b> for the Example Organization or &quot;example.com&quot; for Example Corporation). Some AFS commands accept unambiguous shortened forms, usually with respect to the local <i>/etc/openafs/CellServDB file</i> but sometimes depending on the ability of the local name service to resolve the corresponding domain name.</p>
<p><i>Displaying Online Help for AFS Commands</i></p>
<p>To display online help for AFS commands that belong to suites, use the <b>help</b> and <b>apropos</b> operation codes. A <b>-help</b> flag is also available on every almost every AFS command.</p>
<p>The online help entry for a command consists of two or three lines:</p>
<ul> <li>The first line names the command and briefly describes what it does.</li> <li>If the command has aliases, they appear on the next line.</li> <li>The final line, which begins with the string &quot;Usage:&quot;, lists the command's options in the prescribed order; online help entries use the same typographical symbols (brackets and so on) as this documentation.</li>
</ul>
<p>If no operation code is specified, the <b>help</b> operation code displays the first line (short description) for every operation code in the suite:</p>

<pre>   % &lt;command_suite&gt; help
</pre>
<p>If the issuer specifies one or more operation codes, the <b>help</b> operation code displays each command's complete online entry (short description, alias if any, and syntax):</p>

<pre>   % &lt;command_suite&gt; help &lt;operation_code&gt;+
</pre>
<p>The <b>-help</b> flag displays a command's syntax but not the short description or alias:</p>

<pre>   % &lt;command_name&gt; -help
</pre>
<p>The apropos operation code displays the short description of any command in a suite whose operation code or short description includes the specified keyword:</p>

<pre>   % &lt;command_suite&gt; apropos &quot;&lt;help string&gt;&quot;
</pre>
<p>The following example command displays the complete online help entry for the <b>fs setacl</b> command:</p>

<pre>   % fs help setacl
   fs setacl: set access control list
   aliases: sa
   Usage: fs setacl -dir &lt;directory&gt;+ -acl &lt;access list entries&gt;+
   [-clear] [-negative] [-id] [-if] [-help]
</pre>
<p>To see only the syntax statement, use the <b>-help</b> flag:</p>

<pre>   % fs setacl -help
   Usage: fs setacl -dir &lt;directory&gt;+ -acl &lt;access list entries&gt;+
   [-clear] [-negative] [-id] [-if] [-help]
</pre>
<p>In the following example, a user wants to display the quota for her home volume. She knows that the relevant command belongs to the <b>fs</b> suite, but cannot remember the operation code. She uses <b>quota</b> as the keyword:</p>

<pre>   % fs apropos quota
   listquota: list volume quota
   quota: show volume quota usage
   setquota: set volume quota
</pre>
<p>The following illustrates the error message that results if no command name or short description contains the keyword:</p>

<pre>   % fs apropos &quot;list quota&quot;
   Sorry, no commands found
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>Many AFS commands require one or more types of administrative privilege. See the reference page for each command.</p> <h2>SEE ALSO</h2>
<p><b>afsd</b>(8), <b>afsmonitor</b>(1), <b>backup</b>(8), <b>bos</b>(8), <b>bosserver</b>(8), <b>buserver</b>(8), <b>butc</b>(8), <b>dlog</b>(1), <b>dpass</b>(1), <b>fileserver</b>(8), <b>fms</b>(8), <b>fs</b>(1), <b>fstrace</b>(8), <b>kadb_check</b>(8), <b>kas</b>(8), <b>kaserver</b>(8), <b>kdb</b>(8), <b>klog</b>(1), <b>knfs</b>(1), <b><a href="/docs/linux/man/1-kpasswd/">kpasswd</a></b>(1), <b>kpwvalid</b>(8), <b><a href="/docs/linux/man/1-pagsh/">pagsh</a></b>(1), <b>prdb_check</b>(8), <b>pts</b>(1), <b>ptserver</b>(8), <b>rxdebug</b>(1), <b>salvager</b>(8), <b>scout</b>(1), <b>sys</b>(1), <b>tokens</b>(1), <b>translate_et</b>(1), <b>unlog</b>(1), <b>up</b>(1), <b>upclient</b>(8), <b>upserver</b>(8), <b>uss</b>(8), <b>vldb_check</b>(8), <b>vlserver</b>(8), <b>volinfo</b>(8), <b>volscan</b>(8), <b>volserver</b>(8), <b>vos</b>(1), <b>xfs_size_check</b>(8), <b>xstat_cm_test</b>(1), <b>xstat_fs_test</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>

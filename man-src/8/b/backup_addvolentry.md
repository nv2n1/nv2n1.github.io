---
title: "backup_addvolentry(8)"
name: "backup_addvolentry"
section: "8"
letter: "b"
url: "/docs/linux/man/8-backup_addvolentry/"
description: "backup_addvolentry – Defines a volume entry in a volume set"
---

<p>backup_addvolentry – Defines a volume entry in a volume set</p> <h2>SYNOPSIS</h2>
<p>backup addvolentry -name &lt;volume set name&gt; -server &lt;machine name&gt; -partition &lt;partition name&gt; -volumes &lt;volume name (regular expression)&gt; [-localauth] [-cell &lt;cell name&gt;] [-help]</p><p>backup addvole -n &lt;volume set name&gt; -s &lt;machine name&gt; -p &lt;partition name&gt; -v &lt;volume name (regular expression)&gt; [-l] [-c &lt;cell name&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>backup addvolentry</b> command adds a volume entry definition to the existing volume set named by the <b>-name</b> argument. A volume entry definition can match one or more volumes, depending on the combination of the <b>-server</b>, <b>-partition</b>, and <b>-volumes</b> arguments.</p>
<p>For the <b>-server</b> and <b>-partition</b> arguments, provide either</p>
<ul> <li>The name of one machine or partition.</li> <li>The metacharacter expression .* (period and asterisk), which matches every machine name or partition name in the Volume Location Database (VLDB).</li>
</ul>
<p>For the <b>-volumes</b> argument, specify a combination of alphanumeric characters and one or more metacharacters to wildcard part or all of the volume name. &quot;OPTIONS&quot; lists the acceptable metacharacters.</p> <h2>CAUTIONS</h2>
<p>It is best to issue this command in interactive mode. If issuing it at the shell prompt, enclose any strings containing metacharacters in double quotes, or escape the metacharacters with other delimiters, to prevent the shell from interpreting them. Adding volume entries to a temporary volume set is possible only within the interactive session in which the volume set was created.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-name</b> &lt;<i>volume set name</i>&gt;</dt> 
<dd>Names the volume set to which to add this volume entry definition. The volume set must already exist (use the <b>backup addvolset</b> command to create it).</dd> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Defines the set of one or more file server machines that house the volumes in the volume entry. Provide either one fully-qualified hostname (such as &quot;fs1.example.com&quot;) or the metacharacter expression &quot;.*&quot; (period and asterisk), which matches all machine names in the VLDB.</dd> 
<dt><b>-partition</b> &lt;<i>partition name</i>&gt;</dt> 
<dd>Defines the set of one or more partitions that house the volumes in the volume entry. Provide either one complete partition name (such as &quot;/vicepa&quot;) or the metacharacter expression &quot;.*&quot; (period and asterisk), which matches all partition names.</dd> 
<dt><b>-volumes</b> &lt;<i>volume name</i>&gt;</dt> 
<dd>Defines the set of one or more volumes included in the volume entry. Specify the volumes by name, by using any combination of regular alphanumeric characters and one or more of the following metacharacter expressions:</dd>
</dl> <dl> 
<dt>&quot;.&quot;</dt> 
<dd>The period matches any single character.</dd> 
<dt>&quot;*&quot;</dt> 
<dd>The asterisk matches zero or more instances of the preceding character. Combine it with any other alphanumeric character or metacharacter.</dd> 
<dt>&quot;[ ]&quot;</dt> 
<dd>Square brackets around a list of characters match a single instance of any of the characters, but no other characters; for example, &quot;[abc]&quot; matches a single &quot;a&quot; or &quot;b&quot; or &quot;c&quot;, but not &quot;d&quot; or &quot;A&quot;. This expression can be combined with the asterisk.</dd> 
<dt>&quot;^&quot;</dt> 
<dd>The caret, when used as the first character in a square-bracketed set, designates a match with any single character <i>except</i> the characters that follow it; for example, &quot;[^a]&quot; matches any single character except lowercase &quot;a&quot;. This expression can be combined with the asterisk.</dd> 
<dt>&quot;\&quot;</dt> 
<dd>A backslash preceding any of the metacharacters in this list makes it match its literal value only. For example, the expression &quot;\.&quot; (backslash and period) matches a single period, &quot;\*&quot; a single asterisk, and &quot;\\&quot; a single backslash. Such expressions can be combined with the asterisk (for example, &quot;\.*&quot; matches any number of periods).</dd>
</dl> <p>Perhaps the most common metacharacter expression is the period followed by an asterisk (&quot;.*&quot;). This expression matches any string of any length, because the period matches any character and the asterisk means any number of that character. As mentioned, it is the only acceptable metacharacter expression for the <b>-server</b> and <b>-partition</b> arguments. In a volume definition it can stand alone (in which case it matches every volume listed in the VLDB), or can combine with regular characters. The following example matches any volume name that begins with the string &quot;user&quot; and ends with &quot;backup&quot;:</p>

<pre>   user.*backup
</pre> <dl> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. The <b>backup</b> command interpreter presents it to the Backup Server, Volume Server and VL Server during mutual authentication. Do not combine this flag with the <b>-cell</b> argument. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command adds a volume entry to the volume set called &quot;sys&quot;. The entry matches all volumes on any machine or partition whose names begin with the string &quot;sun4x_56&quot; followed by a period:</p>

<pre>   backup&gt; addvolentry sys .* .* sun4x_56\..*
</pre>
<p>The following command adds a volume entry to the volume set called &quot;fs2&quot;, to match all volumes on the <i>/vicepb</i> partition of file server machine &quot;fs2.example.com&quot;. Because it is issued at the shell prompt, double quotes surround the metacharacters in the <b>-volumes</b> argument. (The command is shown here on two lines only for legibility reasons.)</p>

<pre>   % backup addvolentry -name fs2 -server fs2.example.com \
                        -partition /vicepb -volumes &quot;.*&quot;
</pre>
<p>The chapter in the <i>OpenAFS Administration Guide</i> about configuring the AFS Backup System presents additional examples as well as advice on grouping volumes.</p> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on every machine where the Backup Server is running, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>backup</b>(8), <b>backup_addvolset</b>(8), <b>backup_delvolentry</b>(8), <b>backup_delvolset</b>(8), <b>backup_listvolsets</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>

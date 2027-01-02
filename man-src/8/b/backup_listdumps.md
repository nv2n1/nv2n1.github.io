---
title: "backup_listdumps(8)"
name: "backup_listdumps"
section: "8"
letter: "b"
url: "/docs/linux/man/8-backup_listdumps/"
description: "backup_listdumps – Displays the dump hierarchy from the Backup Database"
---

<p>backup_listdumps – Displays the dump hierarchy from the Backup Database</p> <h2>SYNOPSIS</h2>
<p>backup listdumps [-localauth] [-cell &lt;cell name&gt;] [-help]</p><p>backup listd [-l] [-c &lt;cell name&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>backup listdumps</b> command displays the dump hierarchy from the Backup Database.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. The <b>backup</b> command interpreter presents it to the Backup Server, Volume Server and VL Server during mutual authentication. Do not combine this flag with the <b>-cell</b> argument. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The output displays the complete dump hierarchy and indicates the relationship between full and incremental dump levels. Full dump levels appear at the left margin. The hierarchy can include more than one full dump level; each one defines a subhierarchy of dump levels that can be used for dumping different volume sets.</p>
<p>Incremental dump levels appear below and indented to the right of their parent dump levels, which can be either full or incremental. Since multiple incremental dump levels can share the same parent, an incremental dump level is not always directly below its parent; the amount of indentation indicates the parent/child relationship.</p>
<p>If a dump level has an associated expiration date, it appears along with the level name. Absolute expiration dates appear in the format</p>

<pre>   &lt;dump_level&gt; expires at &lt;day month date time year&gt;
</pre>
<p>and relative expiration dates in the format</p>

<pre>   &lt;dump_level&gt; expires in {&lt;years&gt;y | &lt;months&gt;m | &lt;days&gt;d}
</pre>
<p>to indicate the number of years, months, days, or combination of the three after creation a dump expires when created at this level.</p> <h2>EXAMPLES</h2>
<p>The following example depicts six dump hierarchies. The expiration date for all incremental dump levels is 13 days so that the corresponding tapes can be recycled two weeks after their creation. The expiration dates for all full dump levels is 27 days so that the corresponding tapes can be recycled four weeks after their creation.</p>

<pre>   % backup listdumps
   /week1  expires in  27d
         /tuesday  expires in  13d
                 /thursday  expires in  13d
         /sunday  expires in  13d
                /tuesday expires in  13d
                        /thursday expires in  13d
   /week3  expires in  27d
         /tuesday  expires in  13d
                 /thursday  expires in  13d
         /sunday  expires in  13d
                /tuesday  expires in  13d
                        /thursday  expires in  13d
   /sunday1  expires in  27d
           /monday1  expires in  13d
           /tuesday1  expires in  13d
           /wednesday1  expires in  13d
           /thursday1  expires in  13d
           /friday1  expires in  13d
   /sunday2  expires in  27d
           /monday2  expires in  13d
           /tuesday2  expires in  13d
           /wednesday2  expires in  13d
           /thursday2  expires in  13d
           /friday2  expires in  13d
   /sunday3  expires in  27d
           /monday1  expires in  13d
           /tuesday1  expires in  13d
           /wednesday1  expires in  13d
           /thursday1  expires in  13d
           /friday1  expires in  13d
   /sunday4  expires in  27d
           /monday2  expires in  13d
           /tuesday2  expires in  13d
           /wednesday2  expires in  13d
           /thursday2  expires in  13d
           /friday2  expires in  13d
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on every machine where the Backup Server is running, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>backup</b>(8), <b>backup_adddump</b>(8), <b>backup_deldump</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>

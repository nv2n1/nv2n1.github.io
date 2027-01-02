---
title: "bos_create(8)"
name: "bos_create"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bos_create/"
description: "bos_create – Defines a new process in the BosConfig file and starts it"
---

<p>bos_create – Defines a new process in the BosConfig file and starts it</p> <h2>SYNOPSIS</h2>
<p>bos create -server &lt;machine name&gt; -instance &lt;server process name&gt; -type &lt;server type&gt; -cmd &lt;command lines&gt;+ [-notifier &lt;notifier program&gt;] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-help]</p><p>bos c -s &lt;machine name&gt; -i &lt;server process name&gt; -t &lt;server type&gt; -cm &lt;command lines&gt;+ [-not &lt;notifier program&gt;] [-ce &lt;cell name&gt;] [-noa] [-l] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>bos create</b> command creates a server process entry in the <i>/etc/openafs/BosConfig</i> file on the server machine named by the <b>-server</b> argument, sets the process's status to &quot;Run&quot; in the <i>BosConfig</i> file and in memory, and starts the process.</p>
<p>A server process's entry in the <i>BosConfig</i> file defines its name, its type, the command that initializes it, and optionally, the name of a notifier program that runs when the process terminates.</p> <h2>CAUTIONS</h2>
<p>A server process entry of type <b>fs</b> as described below will not work with a demand-attach File Server, and a server process entry of type <b>dafs</b> for a demand-attach File Server will not work with a traditional File Server. When switching from one File Server implementation to another, remove the existing server process entry and create a new one. See &quot;EXAMPLES&quot; below for an example of switching from a traditional File Server to a demand-attach File Server.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Indicates the server machine on which to define and start the new process. Identify the machine by IP address or its host name (either fully-qualified or abbreviated unambiguously). For details, see <b>bos</b>(8).</dd> 
<dt><b>-instance</b> &lt;<i>server process name</i>&gt;</dt> 
<dd>Names the process to define and start. Any name is acceptable, but for the sake of simplicity it is best to use the last element of the process's binary file pathname (or the instance type for <b>fs</b> and <b>dafs</b>), and to use the same name on every server machine. The conventional names, as used in all AFS documentation, are:</dd>
</dl> <dl> 
<dt>buserver</dt> 
<dd>The Backup Server process.</dd> 
<dt>dafs</dt> 
<dd>The process that combines the Demand Attach File Server, Volume Server, Salvageserver and Salvager processes (<b>dafileserver</b>, <b>davolserver</b>, <b>salvageserver</b>, and <b>dasalvager</b>).</dd> 
<dt>fs</dt> 
<dd>The process that combines the File Server, Volume Server, and Salvager processes (<b>fileserver</b>, <b>volserver</b>, and <b>salvager</b>).</dd> 
<dt>kaserver</dt> 
<dd>The Authentication Server process.</dd> 
<dt>ptserver</dt> 
<dd>The Protection Server process.</dd> 
<dt>upclientbin</dt> 
<dd>The client portion of the Update Server process that retrieves binary files from the <i>/usr/lib/openafs</i> directory of the binary distribution machine for this machine's CPU/operating system type. (The name of the binary is <b>upclient</b>, but the &quot;bin&quot; suffix distinguishes this process from &quot;upclientetc&quot;.)</dd> 
<dt>upclientetc</dt> 
<dd>The client portion of the Update Server process that retrieves configuration files from the <i>/etc/openafs/server</i> directory of the system control machine. (The name of the binary is <b>upclient</b>, but the &quot;etc&quot; suffix distinguishes this process from &quot;upclientbin&quot;.)</dd> 
<dt>upserver</dt> 
<dd>The server portion of the Update Server process.</dd> 
<dt>vlserver</dt> 
<dd>The Volume Location (VL) Server process.</dd>
</dl> 
<dl> 
<dt><b>-type</b> &lt;<i>server type</i>&gt;</dt> 
<dd>Specifies the process's type. The acceptable values are:</dd>
</dl> <dl> 
<dt>cron</dt> 
<dd>Use this value for cron-type processes that the BOS Server starts only at a defined daily or weekly time, rather than whenever it detects that the process has terminated. AFS does not define any such processes by default, but makes this value available for administrator use. Define the time for command execution as part of the <b>-cmd</b> argument to the <b>bos create</b> command.</dd> 
<dt>dafs</dt> 
<dd>Use this value only for the dafs process, which combines the File Server, Volume Server, Salvage Server, and Salvager processes in order to operate as a Demand Attach File Server. If one of the component processes terminates, the BOS Server shuts down and restarts the process in the appropriate order.</dd> 
<dt>fs</dt> 
<dd>Use this value only for the fs process, which combines the File Server, Volume Server and Salvager processes. If one of the component processes terminates, the BOS Server shuts down and restarts the processes in the appropriate order.</dd> 
<dt>simple</dt> 
<dd>Use this value for all processes listed as acceptable values to the <b>-instance</b> argument, except for the <b>fs</b> and <b>dafs</b> processes. There are no interdependencies between simple processes, so the BOS Server can stop and start them independently as necessary.</dd>
</dl> 
<dl> 
<dt><b>-cmd</b> &lt;<i>command lines</i>&gt;+</dt> 
<dd>Specifies each command the BOS Server runs to start the process. Specify no more than six commands (which can include the command's options, in which case the entire string is surrounded by double quotes); any additional commands are ignored. <p>For a simple process, provide the complete pathname of the process's binary file on the local disk (for example, <i>/usr/lib/openafs/ptserver</i> for the Protection Server). If including any of the initialization command's options, surround the entire command in double quotes (&quot;&quot;). The <b>upclient</b> process has a required argument, and the commands for all other processes take optional arguments.</p> <p>For the <b>fs</b> process, provide the complete pathname of the local disk binary file for each of the component processes: <b>fileserver</b>, <b>volserver</b>, and <b>salvager</b>, in that order. The standard binary directory is <i>/usr/lib/openafs</i>. If including any of an initialization command's options, surround the entire command in double quotes (&quot;&quot;).</p> <p>For the <b>dafs</b> process, provide the complete pathname of the local disk binary file for each of the component processes: <b>dafileserver</b>, <b>davolserver</b>, <b>salvageserver</b>, and <b>dasalvager</b>, in that order. The standard binary directory is <i>/usr/lib/openafs</i>. If including any of an initialization command's options, surround the entire command in double quotes (&quot;&quot;).</p> <p>For a cron process, provide two parameters:</p> </dd>
</dl> <ul> <li>The complete local disk pathname of either an executable file or a command from one of the AFS suites (complete with all of the necessary arguments). Surround this parameter with double quotes (&quot;&quot;) if it contains spaces.</li> <li>A specification of when the BOS Server executes the file or command indicated by the first parameter. There are three acceptable values:</li>
</ul> <ul> <li>The string &quot;now&quot;, which directs the BOS Server to execute the file or command immediately and only once. It is usually simpler to issue the command directly or issue the <b>bos exec</b> command.</li> <li>A time of day. The BOS Server executes the file or command daily at the indicated time. Separate the hours and minutes with a colon (<i>hh:MM</i>), and use either 24-hour format, or a value in the range from &quot;1:00&quot; through &quot;12:59&quot; with the addition of &quot;am&quot; or &quot;pm&quot;. For example, both &quot;14:30&quot; and &quot;2:30 pm&quot; indicate 2:30 in the afternoon. Surround this parameter with double quotes (&quot;&quot;) if it contains a space.</li> <li>A day of the week and time of day, separated by a space and surrounded with double quotes (&quot;&quot;). The BOS Server executes the file or command weekly at the indicated day and time. For the day, provide either the whole name or the first three letters, all in lowercase letters (&quot;sunday&quot; or &quot;sun&quot;, &quot;thursday&quot; or &quot;thu&quot;, and so on). For the time, use the same format as when specifying the time alone.</li>
</ul>  
<dl> 
<dt><b>-notifier</b> &lt;<i>notifier program</i>&gt;</dt> 
<dd>Specifies the complete pathname on the local disk of a program that the BOS Server invokes when the process terminates. The AFS distribution does not include any notifier programs, but this argument is available for administrator use. See &quot;NOTES&quot;.</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-noauth</b></dt> 
<dd>Assigns the unprivileged identity &quot;anonymous&quot; to the issuer. Do not combine this flag with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> or <i>/etc/openafs/server/KeyFileExt</i> file. The <b>bos</b> command interpreter presents the ticket to the BOS Server during mutual authentication. Do not combine this flag with the <b>-cell</b> or <b>-noauth</b> options. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command defines and starts the simple process &quot;ptserver&quot; on the machine &quot;fs3.example.com&quot;:</p>

<pre>   % bos create -server fs3.example.com -instance ptserver -type simple \
                -cmd /usr/lib/openafs/ptserver
</pre>
<p>The following command defines and starts the simple process &quot;upclientbin&quot; on the machine &quot;fs4.example.com&quot;. It references &quot;fs1.example.com&quot; as the source for updates to binary files, checking for changes to the <i>/usr/lib/openafs</i> directory every 120 seconds.</p>

<pre>   % bos create -server fs4.example.com -instance upclientbin -type simple \
                -cmd &quot;/usr/lib/openafs/upclient fs1.example.com -clear -t 120 \
                /usr/lib/openafs&quot;
</pre>
<p>The following command creates the <b>fs</b> process &quot;fs&quot; on the machine &quot;fs4.example.com&quot; (a traditional File Server with associated processes). Type the command on a single line.</p>

<pre>   % bos create -server fs4.example.com -instance fs -type fs \
                -cmd /usr/lib/openafs/fileserver /usr/lib/openafs/volserver \
                /usr/lib/openafs/salvager
</pre>
<p>The following command creates the <b>dafs</b> process &quot;dafs&quot; on the machine &quot;fs4.example.com&quot; (a demand-attach File Server with associated processes). Type the command on a single line.</p>

<pre>   % bos create -server fs4.example.com -instance dafs -type dafs \
                -cmd /usr/lib/openafs/dafileserver \
                /usr/lib/openafs/davolserver \
                /usr/lib/openafs/salvageserver /usr/lib/openafs/dasalvager
</pre>
<p>The following command creates a cron process called &quot;userbackup&quot; on the machine &quot;fs5.example.com&quot;, so that the BOS Server issues the indicated <b>vos</b> <b>backupsys</b> command each day at 3:00 a.m. (the command creates a backup version of every volume in the file system whose name begins with &quot;user&quot;). Note that the issuer provides the complete pathname to the <b>vos</b> command, includes the <b>-localauth</b> flag on it, and types the entire <b>bos create</b> command on one line.</p>

<pre>   % bos create -server fs5.example.com -instance userbackup -type cron  \
       -cmd &quot;/usr/lib/openafs/vos backupsys -prefix user -localauth&quot; 03:00
</pre>
<p>To switch from a traditional File Server to a demand-attach File Server, run:</p>

<pre>   % bos status localhost -instance fs -long
</pre>
<p>to see the current <b>fileserver</b> and <b>volserver</b> flags for an existing traditional File Server configuration. (Substitute the &quot;dafs&quot; instance for an existing demand-attach File Server.) Then, run:</p>

<pre>   % bos stop localhost fs -localauth
   % bos delete localhost fs -localauth
   % bos create localhost dafs dafs \
       &quot;/usr/lib/openafs/dafileserver &lt;fileserver-flags&gt;&quot; \
       &quot;/usr/lib/openafs/davolserver &lt;volserver-flags&gt;&quot; \
       /usr/lib/openafs/salvageserver /usr/lib/openafs/dasalvager
</pre>
<p>replacing &lt;fileserver-flags&gt; and &lt;volserver-flags&gt; with the flags from the previous configuration. This will stop the traditional File Server and start a demand-attach File Server. The binaries at the paths provided must already be updated to binaries built with demand-attach enabled.</p> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine named by the <b>-server</b> argument, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p>
<p>The <b>bos create</b> command cannot be run against servers which are in restricted mode.</p> <h2>NOTES</h2>
<p>If the <b>-notifier</b> argument is included when this command is used to define and start a process, the BOS Server invokes the indicated <i>notifier program</i> when the process exits. The intended use of a notifier program is to inform administrators when a process exits unexpectedly, but it can be used to perform any appropriate actions. The following paragraphs describe the bnode and bnode_proc structures in which the BOS Server records information about the exiting process.</p>
<p>The BOS Server constructs and sends on the standard output stream one bnode and one bnode_proc structure for each exiting process associated with the notifier program. It brackets each structure with appropriate &quot;BEGIN&quot; and &quot;END&quot; statements (&quot;BEGIN bnode&quot; and &quot;END bnode&quot;, &quot;BEGIN bnode_proc&quot; and &quot;END bnode_proc&quot;), which immediately follow the preceding newline character with no intervening spaces or other characters. If the notifier program does not need information from a structure, it can scan ahead in the input stream for the &quot;END&quot; statement.</p>
<p>In general, each field in a structure is a string of ASCII text terminated by the newline character. The format of the information within a structure possibly varies slightly depending on the type of process associated with the notifier program.</p>
<p>The C code for the bnode and bnode_proc structures follows. Note that the structures sent by the BOS Server do not necessarily include all of the fields described here, because some are used only for internal record keeping. The notifier process must robustly handle the absence of expected fields, as well as the presence of unexpected fields, on the standard input stream.</p>
<p>For proper performance, the notifier program must continue processing the input stream until it detects the end-of-file (EOF). The BOS Server closes the standard input file descriptor to the notifier process when it has completed delivery of the data, and it is the responsibility of the notifier process to terminate properly.</p>
<p>struct bnode contents:</p>

<pre>   struct bnode {
      struct bnode *next;      /* next pointer in top-level's list */
      char *name;              /* instance name */
      long nextTimeout;        /* next time this guy should be awakened */
      long period;             /* period between calls */
      long rsTime;             /* time we started counting restarts */
      long rsCount;            /* count of restarts since rsTime */
      struct bnode_type *type; /* type object */
      struct bnode_ops *ops;   /* functions implementing bnode class */
      long procStartTime;      /* last time a process was started */
      long procStarts;         /* number of process starts */
      long lastAnyExit;        /* last time a process exited for any reason */
      long lastErrorExit;      /* last time a process exited unexpectedly */
      long errorCode;          /* last exit return code */
      long errorSignal;        /* last proc terminating signal */
      char *lastErrorName;     /* name of proc that failed last */
      short refCount;          /* reference count */
      short flags;             /* random flags */
      char goal;               /* 1=running or 0=not running */
      char fileGoal;           /* same, but to be stored in file */
};
</pre>
<p>Format of struct bnode explosion:</p>

<pre>   printf(&quot;name: %s\n&quot;,tp-&gt;name);
   printf(&quot;rsTime: %ld\n&quot;, tp-&gt;rsTime);
   printf(&quot;rsCount: %ld\n&quot;, tp-&gt;rsCount);
   printf(&quot;procStartTime: %ld\n&quot;, tp-&gt;procStartTime);
   printf(&quot;procStarts: %ld\n&quot;, tp-&gt;procStarts);
   printf(&quot;lastAnyExit: %ld\n&quot;, tp-&gt;lastAnyExit);
   printf(&quot;lastErrorExit: %ld\n&quot;, tp-&gt;lastErrorExit);
   printf(&quot;errorCode: %ld\n&quot;, tp-&gt;errorCode);
   printf(&quot;errorSignal: %ld\n&quot;, tp-&gt;errorSignal);
   printf(&quot;lastErrorName: %s\n&quot;, tp-&gt;lastErrorName);
   printf(&quot;goal: %d\n&quot;, tp-&gt;goal);
</pre>
<p>struct bnode_proc contents:</p>

<pre>   struct bnode_proc {
      struct bnode_proc *next; /* next guy in top-level's list */
      struct bnode *bnode;     /* bnode creating this process */
      char *comLine;           /* command line used to start this process */
      char *coreName;          /* optional core file component name */
      long pid;                /* pid if created */
      long lastExit;           /* last termination code */
      long lastSignal;         /* last signal that killed this guy */
      long flags;              /* flags giving process state */
};
</pre>
<p>Format of struct bnode_proc explosion:</p>

<pre>   printf(&quot;comLine: %s\n&quot;, tp-&gt;comLine);
   printf(&quot;coreName: %s\n&quot;, tp-&gt;coreName);
   printf(&quot;pid: %ld\n&quot;, tp-&gt;pid);
   printf(&quot;lastExit: %ld\n&quot;, tp-&gt;lastExit);
   printf(&quot;lastSignal: %ld\n&quot;, tp-&gt;lastSignal);
</pre> <h2>SEE ALSO</h2>
<p><b>BosConfig</b>(5), <b>KeyFile</b>(5), <b>KeyFileExt</b>(5), <b>UserList</b>(5), <b>bos</b>(8), <b>buserver</b>(8), <b>dafileserver</b>(8), <b>dasalvager</b>(8), <b>davolserver</b>(8), <b>fileserver</b>(8), <b>kaserver</b>(8), <b>ptserver</b>(8), <b>salvager</b>(8), <b>salvageserver</b>(8), <b>upclient</b>(8), <b>upserver</b>(8), <b>vlserver</b>(8), <b>volserver</b>(8), <b>vos_backupsys</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>

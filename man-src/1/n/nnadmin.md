---
title: "nnadmin(1)"
name: "nnadmin"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nnadmin/"
description: "nnadmin – nn database administration"
---

<p>nnadmin – nn database administration</p> <h2>SYNOPSIS</h2>
<pre><code>nnadmin [ commands ]</code></pre><h2>DESCRIPTION</h2>
<p><i>nnadmin</i> is a control program for the <i>nnmaster</i>(1M) daemon which is responsible for building and maintaining the database used by the <i>nn</i>(1) news reader.</p>
<p><i>nnadmin</i> allows you to display extracts from the log file, display the &quot;raw&quot; contents of the database, make consistency checks on the database, instruct the running <i>nnmaster</i> to expire one or more groups, alter the options of the running <i>nnmaster</i>, and much more.</p>
<p><i>nnadmin</i> runs in two modes: interactive and non-interactive.</p>
<p>In interactive mode, simple one line menus are used to show the available operations which are then selected by typing the letter associated with the command (normally the first letter in the command name).</p>
<p>In non-interactive mode, the <i>commands</i> argument will be used as a series of key-strokes which are interpreted exactly as if they were typed in from the keyboard in interactive mode. For example, to stop the <i>nnmaster</i>, the following invocation of nnadmin can be used: <br/> <i>nnadmin</i> MK <br/> which will select the (M)aster submenu from the main menu, and then the (K)ill entry from the submenu.</p>
<p>In non-interactive mode, the menus are not displayed and the commands are not echoed! <i>nnadmin</i> will exit when there are no more key-strokes to be read from the <i>commands</i> argument. It is not possible to specify a group name in the <i>commands</i> argument, so the functionalities of <i>nnadmin</i> that relates to specific groups are only available in interactive mode.</p>
<p>Some &quot;dangerous&quot; commands will require that you confirm them by following them by &quot;Y&quot; on the command line. The most notable are IY (initialize database) and EY (expire all groups). These commands will be marked with a <b>[Y]</b> following the command name.</p>
<p>You can also invoke an interactive <i>nnadmin</i> using the <b>:admin</b> command in <i>nn</i>.</p> <h2>SHELL ESCAPES</h2>
<p>At all prompts you can hit `!' to spawn a subshell.</p>
<p>The working directory of the subshell will be changed to the database directory when invoked from the MASTER or DUMP menus, and it will changed to the group's spool directory (if it exists) when invoked from the GROUP menu.</p> <h2>MAIN MENU</h2>
<p>From the main menu (identified by the <b>ADMIN</b> prompt) you can select the following operations:</p>
<dl> 
<dt><b>C)onf</b></dt> 
<dd>Show current configuration parameters such as directories, files, programs, network usage, etc.</dd> 
<dt><b>E)xpire [Y]</b></dt> 
<dd>Send a request to the <i>nnmaster</i> daemon to schedule (and run) expire for all groups in the database.</dd> 
<dt><b>G)roups</b></dt> 
<dd>Enter the GROUP submenu.</dd> 
<dt><b>I)nit [Y]</b></dt> 
<dd>Send a request to the <i>nnmaster</i> daemon to recollect all groups in the database.</dd> 
<dt><b>L)og</b></dt> 
<dd>Enter the LOG submenu.</dd> 
<dt><b>M)aster</b></dt> 
<dd>Enter the MASTER submenu.</dd> 
<dt><b>Q)uit</b></dt> 
<dd>Quit <i>nnadmin</i>.</dd> 
<dt><b>S)tat</b></dt> 
<dd>Print general statistics about the database. See the section on Database Statistics below.</dd> 
<dt><b>U)pdate</b></dt> 
<dd>Update the incore copy of the database master index.</dd> 
<dt><b>V)alidate</b></dt> 
<dd>Make a thorough consistency check on the database. If inconsistencies are found in a group, you will be asked whether a request should be sent to the <i>nnmaster</i> daemon to recollect the group (in non-interactive mode, requests will be sent automatically for all corrupted groups).</dd> 
<dt><b>W)akeup</b></dt> 
<dd>Send a wakeup signal to the <i>nnmaster</i> daemon to have it receive messages sent to it, perform the required actions, and then collect articles as necessary.</dd> 
<dt><b>Z</b> (silent validation)</dt> 
<dd>This operation is identical to the Validate operation, expect that no output is produced during the consistency check; this operation is used by the <i>nnmaster</i> to execute the -<b>C</b> option.</dd>
</dl> <h2>THE MASTER MENU</h2>
<p>The master menu (identified by the <b>MASTER</b> prompt) provides access to overall database information, and to send control messages to the <i>nnmaster</i> daemon.</p>
<dl> 
<dt><b>C)heck</b></dt> 
<dd>In interactive mode and in verbose batch mode (<i>nnadmin</i> MC), print a message telling whether <i>nnmaster</i> is running or not. In silent batch mode (<i>nnadmin</i> =MC) exit with a status code of 0 if <i>nnmaster</i> is running and 1 otherwise; this may be useful is administrative scripts.</dd> 
<dt><b>D)ump</b></dt> 
<dd>Enter the DUMP submenu.</dd> 
<dt><b>F)iles</b></dt> 
<dd>Print a listing (using <i><a href="/docs/linux/man/1-ls/">ls</a></i>(1)) of all the data and index files in the database.</dd> 
<dt><b>G)roup</b></dt> 
<dd>Print the master index entry for a single group identified by its internal group number.</dd> 
<dt><b>K)ill</b></dt> 
<dd>Stop the <i>nnmaster</i> when it has finished its current task.</dd> 
<dt><b>O)ptions</b></dt> 
<dd>Change the runtime options of the running <i>nnmaster</i> daemon. Currently, only the value of the -r and -e options can be modified.</dd> 
<dt><b>S)tat</b></dt> 
<dd>Print general statistics about the database. See the section on Database Statistics below.</dd> 
<dt><b>T)race</b></dt> 
<dd>Turn the trace option -t on or off in the running <i>nnmaster</i>.</dd>
</dl> <h2>THE DUMP MENU</h2>
<p>The dump menu (identified by the <b>DUMP</b> prompt) allows you to print the master index entry for various selections of groups in the database.</p>
<dl> 
<dt><b>A)ll</b></dt> 
<dd>Print all groups in the database.</dd> 
<dt><b>E)mpty</b></dt> 
<dd>Print the empty groups in the database.</dd> 
<dt><b>H)oles</b></dt> 
<dd>Print the groups where the `min' field in the active file is not the first article saved in the database (because it doesn't exist or because it is ignored for some other reason, e.g. bad or old).</dd> 
<dt><b>I)gnored</b></dt> 
<dd>Print groups which are ignored, either in the GROUPS file or because of some other condition (mainly no spool directory).</dd> 
<dt><b>N)on-empty</b></dt> 
<dd>Print the non-empty groups in the database.</dd> 
<dt><b>V)alid</b></dt> 
<dd>Print the groups which are present in the active file.</dd> 
<dt><b>in(W)alid</b></dt> 
<dd>Print the groups in the database which are not present in the active file.</dd>
</dl> <h2>THE LOG MENU</h2>
<p>The log menu (identified by the <b>LOG</b> prompt) enables you the extract specific entries from the log file, and to truncate the log file.</p>
<p>The entries in the log file share the following format:</p>
<p>	&lt;class&gt;: &lt;date&gt; &lt;time&gt; (&lt;user&gt;): &lt;message&gt;</p>
<p>where &lt;class&gt; identifies the message class, the &lt;date&gt; and &lt;time&gt; specify when the entry was made, the &lt;user&gt; specifies who created the entry (the letter &quot;M&quot; denote the <i>nnmaster</i>), and the &lt;message&gt; is the text of the entry.</p>
<p>To extract the log file entries of a specific class, simply enter the letter identifying the class:</p>
<dl> 
<dt><b>A - admin to master communication</b></dt> 
<dd>This class of messages are related to the sending of messages from an <i>nnadmin</i> program to the <i>nnmaster</i> daemon.</dd> 
<dt><b>B - bad articles</b></dt> 
<dd>Reports about bad articles which have been ignored or removed (controlled by the -<b>b</b> and -<b>B</b> options to <i>nnmaster</i>).</dd> 
<dt><b>C - collection statistics</b></dt> 
<dd>Statistics about collection of new articles. The message has the format: <br/> Collect: <i>nnn</i> art, <i>ppp</i> gr, <i>ttt</i> s <br/> meaning that <i>nnn</i> articles in <i>ppp</i> groups were collected in <i>ttt</i> seconds (real time).</dd> 
<dt><b>E - fatal errors</b></dt> 
<dd>Fatal errors encountered during operation. These errors require manual intervention to be fixed (some of the fatal errors occur if thing that &quot;cannot happen&quot; happens anyway, and may indicate a bug in the software).</dd> 
<dt><b>M - nnmaster messages.</b></dt> 
<dd>Master start/stop messages.</dd> 
<dt><b>N - NNTP related messages</b></dt> 
<dd>Various messages related to the NNTP part of the nnmaster, mostly about lost connections and failed attempts to connect to the NNTP server. These messages should only appear if you use NNTP, and your NNTP server is down for some reason.</dd> 
<dt><b>O - old articles</b></dt> 
<dd>Reports related to ignoring (and removing) old articles when building the database (controlled by the -<b>O</b> and -<b>B</b> options to <i>nnmaster</i>).</dd> 
<dt><b>R - reports</b></dt> 
<dd>Non-fatal error which enables the <i>nnmaster</i> to continue operation, but may prevent a user to run <i>nn</i> (file access problems). Reported problems should be checked. The most common report message will probably be <br/> some.group: no directory <br/> which indicates that the spool directory for that group has disappeared (most likely because it has been rmgroup'ed).</dd> 
<dt><b>T - trace output</b></dt> 
<dd>Messages produced as a result of using the -t option on the <i>nnmaster</i>. This is primarily for debugging purposes.</dd> 
<dt><b>U - usage statistics</b></dt> 
<dd>If <i>nn</i> is compiled with the STATISTICS option enabled, an entry will be made in the log file every time a user has spent more than five minutes on news reading. The message will have the following format: <br/> USAGE <i>hours.minutes</i> <br/> Since it is possible to suspend <i>nn</i>, or leave the terminal while <i>nn</i> is active, <i>nn</i> tries to be intelligent when it calculates the usage time so it will reflect the actual time spent on news reading. The usage statistics can be summarized using the <i>nnusage</i>(1M) program.</dd> 
<dt><b>V - validation errors</b></dt> 
<dd>When inconsistencies are detected in the database during validation, an entry for each corrupted group will be entered in the log file.</dd> 
<dt><b>X - expire statistics</b></dt> 
<dd>Messages similar to the Collect statistics reporting the result of running expire on the database. Reports related to ignoring, removing, renumbering, and reactivation of groups are also given class X.</dd>
</dl>
<p>To extract a specific entry class, <i><a href="/docs/linux/man/1-grep/">grep</a></i>(1) is used, so it may take a while on a large log file.</p>
<p>There are also a few special operations on the log file:</p>
<dl> 
<dt><b>G)roup</b></dt> 
<dd>Extract the entries which refers to a specified group.</dd> 
<dt><b>(1-9) tail</b></dt> 
<dd>Invoke <i><a href="/docs/linux/man/1-tail/">tail</a></i>(1) to extract the last 10-90 entries in the log file.</dd> 
<dt><b>space</b></dt> 
<dd>Equivalent to <b>1</b> (list last 10 lines of log).</dd> 
<dt><b>(.) all</b></dt> 
<dd>Display the complete log file.</dd> 
<dt><b>(@) clean [Y]</b></dt> 
<dd>Move the Log file to Log.old, and create a new empty Log file. If you want to clean out the old log file as well, simply repeat the clean operation (this will result in an empty Log.old file.)</dd>
</dl> <h2>THE GROUP MENU</h2>
<p>When you enter the group menu (identified by the <b>GROUP</b> prompt), <i>nnadmin</i> will prompt you for the name of a news group, which you can enter with the usual completion feature described in the <i>nn</i>(1) manual. You can then perform the following operations on the specified group:</p>
<dl> 
<dt><b>C)lear_flag</b></dt> 
<dd>Clear a group specific flag. See the section on group flags below.</dd> 
<dt><b>D)ata</b></dt> 
<dd>Dump the contents of the data file containing the extracted article headers for the group.</dd> 
<dt><b>E)xpire</b></dt> 
<dd>Request the <i>nnmaster</i> to run expire on the group.</dd> 
<dt><b>F)iles</b></dt> 
<dd>List the files (using <i><a href="/docs/linux/man/1-ls/">ls</a></i>(1)) containing the index and data for the group.</dd> 
<dt><b>G)roup</b></dt> 
<dd>Switch to another group.</dd> 
<dt><b>H)eader</b></dt> 
<dd>Dump the master index entry for the group.</dd> 
<dt><b>R)ecollect</b></dt> 
<dd>Request the <i>nnmaster</i> to recollect all articles in the group.</dd> 
<dt><b>S)et_flag</b></dt> 
<dd>Set a group specific flag. See the section on group flags below.</dd> 
<dt><b>V)alidate</b></dt> 
<dd>Perform validation on the group's database information.</dd> 
<dt><b>Z)ap [Y]</b></dt> 
<dd>Remove group from news system - this will be done by running the <i>rmgroup</i> program which must reside in the NEWS_LIB directory. Of course, this should be done with great caution.</dd>
</dl> <h2>INDIVIDUAL GROUP FLAGS</h2>
<p>You can set and clear the following flags for individual groups to control the future behaviour of <i>nnmaster</i> on that group.</p>
<p>Notice that these flags will be reset to their default value if you reinitialize the database using <i>nnmaster</i> -I. To change these flags permanently, they should be set or cleared in the GROUPS file.</p>
<dl> 
<dt><b>A)lways_digest</b></dt> 
<dd>Normally, <i>nnmaster</i> will only attempt to split digests into individual articles if it can easily recognize an article as a digest. This requires that the word &quot;digest&quot; appears somewhere in the subject line, and that one of the first few lines in the body of the article loosely matches the subject. A few news groups frequently receives digests which break one or both of these requirements. To have <i>nnmaster</i> split these digests into individual articles anyway, you can turn on the &quot;always digest&quot; flag on these news groups. This will instruct <i>nnmaster</i> to treat <i>all</i> articles in the group as digests (naturally, articles which are then found not to contain other articles are still treated as normal articles.)</dd> 
<dt><b>C)ontrol</b></dt> 
<dd>This is a special flag for the control group. It indicates that the &quot;Newsgroups:&quot; field in the article header cannot be trusted (it does not specify the groups to which the article has been posted.)</dd> 
<dt><b>D)irectory missing</b></dt> 
<dd>This flag indicates that the spool directory for the news group cannot be found (the group has probably been removed with <i>rmgroup</i>(1M)). It is set automatically be the <i>nnmaster</i> if it cannot access the directory. When the flag is set, <i>nnmaster</i> completely ignores the group, so it can be used to disable news collection in specific groups. If you recreate the group or the directory manually, you must also clear this flag to have the <i>nnmaster</i> recognize the group again.</dd> 
<dt><b>M)oderated</b></dt> 
<dd>Indicates that the group is moderated. This flag is normally initialized automatically from the active file, and it should not be changed lightly.</dd> 
<dt><b>N)ever_digest</b></dt> 
<dd>This is the opposite of the &quot;always digest&quot; flag; when set, the <i>nnmaster</i> will never attempt to split any articles in that group into subarticles.</dd>
</dl> <h2>DATABASE STATISTICS DISPLAY</h2>
<p>When you select the (S)tat operation in the main or master menus, you will get some general statistics about the database:</p>
<dl> 
<dt>initialized</dt> 
<dd>The time when the database was last rebuild using <i>nnmaster</i> -I.</dd> 
<dt>last_scan, last_size</dt> 
<dd>The time stamp on the active file and its size the last time the <i>nnmaster</i> read it.</dd> 
<dt>no of groups</dt> 
<dd>The total number of groups in the database.</dd> 
<dt>Articles</dt> 
<dd>The total number of articles in all groups. This is not an exact number, because it will count split digests as a single article (making the number too small), and it may count some articles that have been expired (making the number too large).</dd> 
<dt>Disk usage</dt> 
<dd>The total number of (1 kbyte) disk blocks occupied by the database.</dd>
</dl> <h2>MASTER INDEX ENTRIES</h2>
<p>The master index entries displayed when you select the (H)eader operation in the master and group menus contain the following information:</p>
<dl> 
<dt><i>group_name group_number</i></dt> 
<dd>The first line of the display will show the name of the group and the internal group number which is used to identify the group in the database.</dd> 
<dt>first/last art</dt> 
<dd>This is the numbers of the first and last article that are currently stored in the database.</dd> 
<dt>active info</dt> 
<dd>This is the numbers of the first and last article in the news system as read from the active file. They will normally match the numbers above, but they may differ while the <i>nnmaster</i> is working on the group (or it has not yet collected all the articles in the group).</dd> 
<dt>Offsets: index-&gt;..., data-&gt;...</dt> 
<dd>These values show the starting position for the next write operation on the index and data files. They are primarily used for consistency checking and recovery after a system crash, but after an &quot;expire by rewrite&quot; operation (expire method 2) which is performed &quot;in-situ&quot;, the data and index files may physically be longer than the actual data stored in them.</dd> 
<dt>Flags:</dt> 
<dd>This shows the current flags set for this group. If no flags are set, the field is omitted from the display. One extra flag which was not explained above is the BLOCKED flag; it is a temporary locking flag set on a group by the <i>nnmaster</i> while it is updating the database files for that group to prevent <i>nn</i> clients to access that group.</dd>
</dl> <h2>RAW DATABASE DISPLAY</h2>
<p>When you select the (D)ata operation on the group menu, you will get a combined display of the raw data and index files for that group. The index file contains a single 32 bit value for each existing article number. This value is an offset into the data file pointing to the header for the corresponding article.</p>
<p>When <i>nn</i> want to access the article from number N to the last article, it looks up the offset for article number N in the index file, and uses this as the starting point for reading article header information in the data file. It then simply reads to the end of the data file in which the article headers for articles number N+1, N+2, and so on follows immediately after the header for article number N.</p>
<p>The article header information is presented in a very terse form; each of the output lines are described below for reference purposes:</p>
<dl> 
<dt>offset = <i>xxxx</i> , article # = <i>nnnnn</i> (type)</dt> 
<dd>This shows the offset into the data file and the article number. The offset is stored in the index file for quick access. If no <i>type</i> is printed it is a normal article. Other types are: &quot;digest header&quot; and &quot;digest sub-article&quot;.</dd> 
<dt>xpost(<i>count</i>): <i>nnn</i>, <i>nnn</i>, <i>nnn</i>, ...</dt> 
<dd>Cross-postings to other groups are encoded as a list of internal group numbers.</dd> 
<dt>ts=<i>nn</i> hp=<i>nn</i> fp=<i>nn</i> lp=<i>nn</i> ref=<i>nn</i>[+Re] lines=<i>nn</i></dt> 
<dd>These values are used by <i>nn</i> to sort, present, and access an article: <br/> <b>ts</b> is the <i>time stamp</i> on the article; it is a simple encoding of the posting date and time found in the Date: field. <br/> <b>hp</b>, <b>fp</b>, and <b>lp</b> are offsets into the file containing the article text: the <i>header</i> <i>position</i>, <i>first text position</i>, and <i>last text position</i>. The first will be zero for normal articles, but not for articles in a split digest. The last will be equal to the length of the file for normal articles, but not inside digests. <br/> <b>ref</b> is the number of references on the Reference: line. If &quot;+Re&quot; follows the number, the subject line contained a &quot;Re:&quot; prefix which has been removed.</dd> 
<dt>Sender(<i>length</i>): <i>name</i></dt> 
<dd>The name of the sender in &quot;ready to print&quot; format, i.e. reduced to 16 characters as explained in the <i>nn</i> manual.</dd> 
<dt>Subj(<i>length</i>): <i>subject</i></dt> 
<dd>This is the full subject line from the article header (except for Re: prefixes in various formats).</dd>
</dl> <h2>FILES</h2>
<p>The $db, $lib, and $news used below are synonyms for the DB_DIRECTORY, LIB_DIRECTORY, and the news system's lib directories respectively. <br/> $db/MASTER	Database master index <br/> $db/GROUPS	News group names in MASTER file order <br/> $db/DATA/<i>nnn</i>.x	Index file for group number <i>nnn</i> <br/> $db/DATA/<i>nnn</i>.d	Data file for group number <i>nnn</i> <br/> $master/GATE	Message channel from <i>nnadmin</i> to <i>nnmaster</i> <br/> $master/MPID	The process id of the <i>nnmaster</i> daemon. <br/> $Log	The log file (truncate it regularly!)</p>
<p>The MASTER file contains a record for each news group, occurring in the same sequence as the group names in the GROUPS file. The sequence also defines the group numbers used to identify the files in the database and in a few other places.</p>
<p>The GATE file will be created by <i>nnadmin</i> when needed, and removed by <i>nnmaster</i> when it has read it. Therefore, to send a message to the <i>nnmaster</i> requires that you are allowed to write in the $master directory.</p> <h2>SEE ALSO</h2>
<p>nn(1), nncheck(1), nngrep(1), nntidy(1) <br/> nnquery(1M), nnusage(1M), nnmaster(8)</p> <h2>WARNINGS</h2>
<p>The GATE file is created with the owner and modes of the user that runs <i>nnadmin</i> which may cause problems if the owner of the <i>nnmaster</i> process (normally &quot;news&quot;) is not allowed to read the created GATE file (a &quot;umask&quot; of 022 is ok.) Unless you allow ordinary users to create files in the LIB directory where the GATE file resides, only the owner of the directory (normally &quot;news&quot;) and &quot;root&quot; can use <i>nnadmin</i> to send messages to the <i>nnmaster</i>. However, to send a wakeup signal to the master, anybody can run <br/> <i>nnmaster</i> -w</p> <h2>BUGS</h2>
<p>The user interface is completely out of line with the rest of the <i>nn</i> family, and the way to run <i>nnadmin</i> in the non-interactive mode is a bit bizarre. This is not likely to change, because I believe there are more important things to do!</p> <h2>AUTHOR</h2>
<p>Kim F. Storm, Texas Instruments A/S, Denmark <br/> E-mail: storm@texas.dk</p>

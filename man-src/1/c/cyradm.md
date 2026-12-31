---

title: "cyradm(1)"
name: "cyradm"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cyradm/"
description: "cyradm – Cyrus administration shell, alter ego of Cyrus::IMAP::Shell"
---

<p>cyradm – Cyrus administration shell, alter ego of Cyrus::IMAP::Shell</p> <h2>SYNOPSIS</h2>
<pre><code>  $ cyradm [--user user] [--[no]rc] [--systemrc file] [--userrc file] \
  &gt; [--port n] [--auth mechanism] [--tlskey keyfile] [--notls] \
  &gt; [--cafile cacertfile] [--cadir cacertdir] \
  &gt; [--server] server</code></pre><p>but possibly</p><pre><code>  $ perl -MCyrus::IMAP::Shell -e 'run("myscript")'
or even (not recommended)
  use Cyrus::IMAP::Admin::Shell;
  run('myscriptname');</code></pre><h2>DESCRIPTION</h2>
<p>This module implements <b>cyradm</b> in Perl. It is a shell around Cyrus::IMAP::Admin. Commands are provided in both Tcl-compatible forms and GNU-style long option forms.</p> <h2>COMMANDS</h2>
<dl> 
<dt>&quot;authenticate&quot; [&quot;--minssf&quot; <i>N</i>] [&quot;--maxssf&quot; <i>N</i>] [&quot;--mechanisms&quot; <i>list</i>] [&quot;--service&quot; <i>name</i>] [&quot;--tlskey&quot; <i>keyfile</i>] [&quot;--notls&quot;] [&quot;--cafile&quot; <i>cacertfile</i>] [&quot;--capath&quot; <i>cacertdir</i>] [<i>user</i>]</dt> 
 
<dt>&quot;auth&quot; [&quot;--minssf&quot; <i>N</i>] [&quot;--maxssf&quot; <i>N</i>] [&quot;--mechanisms&quot; <i>list</i>] [&quot;--service&quot; <i>name</i>] [&quot;--tlskey&quot; <i>keyfile</i>] [&quot;--notls&quot;] [&quot;--cafile&quot; <i>cacertfile</i>] [&quot;--capath&quot; <i>cacertdir</i>] [<i>user</i>]</dt> 
 
<dt>&quot;login&quot; [&quot;--minssf&quot; <i>N</i>] [&quot;--maxssf&quot; <i>N</i>] [&quot;--mechanisms&quot; <i>list</i>] [&quot;--service&quot; <i>name</i>] [&quot;--tlskey&quot; <i>keyfile</i>] [&quot;--notls&quot;] [&quot;--cafile&quot; <i>cacertfile</i>] [&quot;--capath&quot; <i>cacertdir</i>] [<i>user</i>]</dt> 
<dd>Authenticate to server. You must already be connected to a server and Cyrus imapd will refuse to allow you to re-authenticate once you have authenticated once.</dd> 
<dt>&quot;chdir&quot; <i>directory</i></dt> 
 
<dt>&quot;cd&quot; <i>directory</i></dt> 
<dd>Change directory. A &quot;pwd&quot; builtin is not provided, but the default command action will run &quot;pwd&quot; from a shell if invoked.</dd> 
<dt>&quot;createmailbox&quot; [&quot;--partition&quot; <i>partition</i>] [&quot;--specialuse&quot; <i>specialuse</i>] <i>mailbox</i></dt> 
 
<dt>&quot;create&quot; [&quot;--partition&quot; <i>partition</i>] [&quot;--specialuse&quot; <i>specialuse</i>] <i>mailbox</i></dt> 
 
<dt>&quot;create&quot; [&quot;--specialuse&quot; <i>specialuse</i>] <i>mailbox</i> <i>partition</i></dt> 
 
<dt>&quot;cm&quot; [&quot;--partition&quot; <i>partition</i>] [&quot;--specialuse&quot; <i>specialuse</i>] <i>mailbox</i></dt> 
 
<dt>&quot;cm&quot; [&quot;--specialuse&quot; <i>specialuse</i>] <i>mailbox</i> <i>partition</i></dt> 
<dd>Create a mailbox on the default or a specified partition. Both old-style and getopt-style usages are accepted (combining them will produce an error). Optionally assign a special use to the mailbox.</dd> 
<dt>&quot;deleteaclmailbox&quot; <i>mailbox</i> <i>id</i> [...]</dt> 
 
<dt>&quot;deleteacl&quot; <i>mailbox</i> <i>id</i> [...]</dt> 
 
<dt>&quot;dam&quot; <i>mailbox</i> <i>id</i> [...]</dt> 
<dd>Remove ACLs from the specified mailbox.</dd> 
<dt>&quot;deletemailbox&quot; <i>mailbox</i></dt> 
 
<dt>&quot;delete&quot; <i>mailbox</i></dt> 
 
<dt>&quot;dm&quot; <i>mailbox</i></dt> 
<dd>Delete the specified mailbox. <p>Administrators do not have implicit delete rights on mailboxes. Use the <b>setaclmailbox</b> command to grant the &quot;x&quot; permission to your principal if you need to delete a mailbox you do not own.</p> </dd> 
<dt>&quot;disconnect&quot;</dt> 
 
<dt>&quot;disc&quot;</dt> 
<dd>Disconnect from the current server. The prompt will revert to &quot;cyradm&gt;&quot;.</dd> 
<dt>&quot;exit&quot; [<i>number</i>]</dt> 
 
<dt>&quot;quit&quot; [<i>number</i>]</dt> 
<dd>Exit <b>cyradm</b>, optionally with a specific exit status; the exit status of the last command will be used if one is not specified.</dd> 
<dt>help [command]</dt> 
 
<dt>? [command]</dt> 
<dd>Show help for &quot;command&quot; or all commands.</dd> 
<dt>&quot;getmetadata&quot; [<i>mailbox</i>]</dt> 
 
<dt>&quot;getmd&quot; [<i>mailbox</i>]</dt> 
<dd>Display mailbox/server metadata</dd> 
<dt>&quot;info&quot; [<i>mailbox</i>]</dt> 
<dd>Display the mailbox/server annotations.</dd> 
<dt>&quot;listaclmailbox&quot; <i>mailbox</i></dt> 
 
<dt>&quot;listacl&quot; <i>mailbox</i></dt> 
 
<dt>&quot;lam&quot; <i>mailbox</i></dt> 
<dd>List ACLs on the specified mailbox.</dd> 
<dt>&quot;listmailbox&quot; [&quot;--subscribed&quot;] [&quot;--specialuse&quot;] [<i>pattern</i> [<i>reference</i>]]</dt> 
 
<dt>&quot;list&quot; [&quot;--subscribed&quot;] [&quot;--specialuse&quot;] [<i>pattern</i> [<i>reference</i>]]</dt> 
 
<dt>&quot;lm&quot; [&quot;--subscribed&quot;] [&quot;--specialuse&quot;] [<i>pattern</i> [<i>reference</i>]]</dt> 
<dd>List all, or all subscribed or special-use, mailboxes matching the specified pattern. The pattern may have embedded wildcards '*' or '%', which match anything or anything except the separator character, respectively. <p>Mailboxes returned will be relative to the specified reference if one is specified. This allows a mailbox list to be limited to a particular hierarchy.</p> <p>In some cases when the '%' wildcard is used to end a pattern, it may match an entry which is not a mailbox but which contains other mailboxes. In this case, the entry will be parenthesized to indicate that it is a root for other mailboxes, as opposed to a mailbox itself.</p> </dd> 
<dt>&quot;listquota&quot; <i>root</i></dt> 
 
<dt>&quot;lq&quot; <i>root</i></dt> 
<dd>List quotas on specified root. If the specified mailbox path does not have a quota assigned, an error will be raised; see <i>listquotaroot</i> for a way to find the quota root for a mailbox.</dd> 
<dt>&quot;listquotaroot&quot; <i>mailbox</i></dt> 
 
<dt>&quot;lqm&quot; <i>mailbox</i></dt> 
 
<dt>&quot;lqr&quot; <i>mailbox?</i></dt> 
<dd>show quota roots and quotas for mailbox</dd> 
<dt>&quot;mboxconfig&quot; [&quot;--private&quot;] <i>mailbox</i> <i>attribute</i> <i>value</i></dt> 
 
<dt>&quot;mboxcfg&quot; [&quot;--private&quot;] <i>mailbox</i> <i>attribute</i> <i>value</i></dt> 
<dd>Set mailbox metadata, optionally set the private instead of the shared version of the metadata. A value of &quot;none&quot; will remove the attribute. <p>The currently supported attributes are:</p> </dd>
</dl> <dl> 
<dt>&quot;comment&quot;</dt> 
<dd>Sets a comment or description associated with the mailbox.</dd> 
<dt>&quot;expire&quot;</dt> 
<dd>Sets the number of days after which messages will be expired from the mailbox.</dd> 
<dt>&quot;news2mail&quot;</dt> 
<dd>Sets an email address to which messages injected into the server via NNTP will be sent.</dd> 
<dt>&quot;pop3showafter&quot;</dt> 
<dd>Sets a time (in RFC3501 format, for example &quot;6-Jan-2011 11:45:32 +1100&quot;) which specifies a cutoff date such that POP3 fetching of the folder does not see messages whose internaldate is before or equal to the date.</dd> 
<dt>&quot;sharedseen&quot;</dt> 
<dd>Enables the use of a shared \Seen flag on messages rather than a per-user \Seen flag. The 's' right in the mailbox ACL still controls whether a user can set the shared \Seen flag.</dd> 
<dt>&quot;sieve&quot;</dt> 
<dd>Indicates the name of the global sieve script that should be run when a message is delivered to the shared mailbox (not used for personal mailboxes).</dd> 
<dt>&quot;squat&quot;</dt> 
<dd>Indicates that the mailbox should have a squat index created for it.</dd> 
<dt>&quot;/explicit/annotation&quot;</dt> 
<dd>Sets the annotation <i>/explicit/annotation</i> on <i>mailbox</i> to <i>value</i>.</dd>
</dl> 
<dl> 
<dt>&quot;renamemailbox&quot; [&quot;--partition&quot; <i>partition</i>] <i>oldname</i> <i>newname</i></dt> 
 
<dt>&quot;rename&quot; [&quot;--partition&quot; <i>partition</i>] <i>oldname</i> <i>newname</i></dt> 
 
<dt>&quot;renm&quot; [&quot;--partition&quot; <i>partition</i>] <i>oldname</i> <i>newname</i></dt> 
 
<dt>&quot;renamemailbox&quot; <i>oldname</i> <i>newname</i> [<i>partition</i>]</dt> 
 
<dt>&quot;rename&quot; <i>oldname</i> <i>newname</i> [<i>partition</i>]</dt> 
 
<dt>&quot;renm&quot; <i>oldname</i> <i>newname</i> [<i>partition</i>]</dt> 
<dd>Rename the specified mailbox, optionally moving it to a different partition. Both old-style and getopt-style usages are accepted; combining them will produce an error.</dd> 
<dt>server [--noauthenticate] [server]</dt> 
 
<dt>connect [--noauthenticate] [server]</dt> 
 
<dt>servername [--noauthenticate] [server]</dt> 
<dd>With no arguments, show the current server. With an argument, connect to that server. It will prompt for automatic login unless the &quot;--noauthenticate&quot; option is specified. (This may change; in particular, either automatic authentication will be removed or all &quot;authenticate&quot; options will be added.) <p>When connected to a server, the <b>cyradm</b> prompt changes from &quot;cyradm&gt;&quot; to &quot;servername&gt;&quot;, where <i>servername</i> is the fully qualified domain name of the connected server.</p> </dd> 
<dt>&quot;setaclmailbox&quot; <i>mailbox</i> <i>id</i> <i>rights</i> [<i>id</i> <i>rights</i> ...]</dt> 
 
<dt>&quot;setacl&quot; <i>mailbox</i> <i>id</i> <i>rights</i> [<i>id</i> <i>rights</i> ...]</dt> 
 
<dt>&quot;sam&quot; <i>mailbox</i> <i>id</i> <i>rights</i> [<i>id</i> <i>rights</i> ...]</dt> 
<dd>Set ACLs on a mailbox. The ACL may be one of the special strings &quot;none&quot;, &quot;read&quot; (&quot;lrs&quot;), &quot;post&quot; (&quot;lrsp&quot;), &quot;append&quot; (&quot;lrsip&quot;), &quot;write&quot; (&quot;lrswipkxten&quot;), &quot;delete&quot; (&quot;lrxten&quot;), or &quot;all&quot; (&quot;lrswipkxten&quot;), or any combinations of the ACL codes:</dd>
</dl> <dl> 
<dt>l</dt> 
<dd>Lookup (mailbox is visible to LIST/LSUB, SUBSCRIBE mailbox)</dd> 
<dt>r</dt> 
<dd>Read (SELECT/EXAMINE the mailbox, perform STATUS)</dd> 
<dt>s</dt> 
<dd>Seen (set/clear \SEEN flag via STORE, also set \SEEN flag during <br/> APPEND/COPY/FETCH BODY[...])</dd> 
<dt>w</dt> 
<dd>Write flags other than \SEEN and \DELETED</dd> 
<dt>i</dt> 
<dd>Insert (APPEND, COPY destination)</dd> 
<dt>p</dt> 
<dd>Post (send mail to mailbox)</dd> 
<dt>k</dt> 
<dd>Create mailbox (CREATE new sub-mailboxes, parent for new mailbox in RENAME)</dd> 
<dt>x</dt> 
<dd>Delete mailbox (DELETE mailbox, old mailbox name in RENAME)</dd> 
<dt>t</dt> 
<dd>Delete messages (set/clear \DELETED flag via STORE, also set \DELETED <br/> flag during APPEND/COPY)</dd> 
<dt>e</dt> 
<dd>Perform EXPUNGE and expunge as part of CLOSE</dd> 
<dt>a</dt> 
<dd>Administer (SETACL/DELETEACL/GETACL/LISTRIGHTS)</dd> 
<dt>n</dt> 
<dd>Add, delete or modify annotations</dd>
</dl> 
<dl> 
<dt>&quot;setinfo&quot; <i>attribute</i> <i>value</i></dt> 
<dd>Set server metadata. A value of &quot;none&quot; will remove the attribute. The currently supported attributes are:</dd>
</dl> <dl> 
<dt>&quot;motd&quot;</dt> 
<dd>Sets a &quot;message of the day&quot;. The message gets displayed as an ALERT after authentication.</dd> 
<dt>&quot;comment&quot;</dt> 
<dd>Sets a comment or description associated with the server.</dd> 
<dt>&quot;admin&quot;</dt> 
<dd>Sets the administrator email address for the server.</dd> 
<dt>&quot;shutdown&quot;</dt> 
<dd>Sets a shutdown message. The message gets displayed as an ALERT and all users are disconnected from the server (subsequent logins are disallowed).</dd> 
<dt>&quot;expire&quot;</dt> 
<dd>Sets the number of days after which messages will be expired from the server (unless overridden by a mailbox annotation).</dd> 
<dt>&quot;squat&quot;</dt> 
<dd>Indicates that all mailboxes should have a squat indexes created for them (unless overridden by a mailbox annotation).</dd>
</dl> 
<dl> 
<dt>&quot;setmetadata&quot; [--private] mailbox [<i>annotation</i>] <i>value</i></dt> 
 
<dt>&quot;setmd&quot; [--private] mailbox [<i>annotation</i>] <i>value</i></dt> 
<dd>Set metadata on mailbox, where &lt;annotation&gt; is one of [comment|expire|news2mail|pop3showafter|sharedseen|sieve|specialuse| squat|/&lt;explicit annotation&gt;]. <p>Note that flags with a leading backslash must be escaped with an additional backslash. For example:</p> </dd>
</dl> 
<pre>  setmetadata --private Spam specialuse &quot;\\Junk&quot;
</pre> <p>Note, too, that &quot;private&quot; annotations are private to the user currently authenticated as, not necessarily the owner of the mailbox. To set annotations for another user you must authorize as that user.</p>
<p>In addition to the use of optional flag <b>--private</b>, one may use a more explicit syntax, prefixing the annotation with '/shared/' or '/private/' as in this example:</p>

<pre>  setmetadata Spam /private/specialuse &quot;\\Junk&quot;
</pre> 
<dl> 
<dt>&quot;setquota&quot; <i>root</i> <i>resource</i> <i>value</i> [<i>resource</i> <i>value</i> ...]</dt> 
 
<dt>&quot;sq&quot; <i>root</i> <i>resource</i> <i>value</i> [<i>resource</i> <i>value</i> ...]</dt> 
<dd>Set a quota on the specified root, which may or may not be an actual mailbox. The only <i>resource</i> understood by <b>Cyrus</b> is &quot;STORAGE&quot;. The <i>value</i> may be the special string &quot;none&quot; which will remove the quota.</dd> 
<dt>&quot;version&quot;</dt> 
 
<dt>&quot;ver&quot;</dt> 
<dd>Display the version info of the current server.</dd> 
<dt>&quot;xfermailbox&quot; [&quot;--partition&quot; <i>partition</i>] <i>mailbox</i> <i>server</i></dt> 
 
<dt>&quot;xfer&quot; [&quot;--partition&quot; <i>partition</i>] <i>mailbox</i> <i>server</i></dt> 
 
<dt>&quot;xfermailbox&quot; <i>mailbox</i> <i>server</i> [<i>partition</i>]</dt> 
 
<dt>&quot;xfer&quot; <i>mailbox</i> <i>server</i> [<i>partition</i>]</dt> 
<dd>Transfer (relocate) the specified mailbox to a different server. Both old-style and getopt-style usages are accepted; combining them will produce an error.</dd>
</dl> <h2>NOTES</h2>
<p>GNU-style long options must be given in their entirety; Tcl-style options may be abbreviated.</p>
<p>Tcl-style options are provided as a compatibility feature. They will probably go away in the future.</p>
<p>Multiple commands can be given on a line, separated by ';' characters.</p>
<p>All commands set an exit status, which at present is not useful.</p>
<p>Unknown commands are passed to a subshell for execution.</p>
<p>The Tcl version of <b>cyradm</b> is used for scripting as well as interactively. While this is possible to a limited extent by use of the &quot;run&quot; method, scripting would normally be done with &quot;Cyrus::IMAP::Admin&quot;, which is far more flexible than either interactive &quot;cyradm&quot; or the Tcl scripting mechanism for Cyrus.</p>
<p><b>cyradm</b> understands <b>/bin/sh</b>-style redirection: any command can have its standard or error output redirected, with all <b>sh</b>-style redirections (except &quot;&lt;&gt;&quot;) supported. It does not currently understand pipes or backgrounding.</p>
<p>If the &quot;Term::Readline::Perl&quot; or &quot;Term::Readline::GNU&quot; modules are available, <b>cyradm</b> will use it.</p>
<p>An alias facility is implemented internally, but no access is currently provided to it. This will change, if only to allow some of the predefined aliases to be removed if they conflict with useful shell commands.</p> <h2>AUTHOR</h2>
<p>Brandon S. Allbery, allbery@ece.cmu.edu</p> <h2>SEE ALSO</h2>
<p>Cyrus::IMAP::Admin Term::ReadLine <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>imapd</b>(8).</p>

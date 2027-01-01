---
title: "Cyrus::IMAP::Shell(3)"
name: "cyrus-imap-shell"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cyrus-imap-shell/"
description: "Cyrus::IMAP::Shell – Perl version of cyradm"
---

<p>Cyrus::IMAP::Shell – Perl version of cyradm</p> <h2>SYNOPSIS</h2>
<pre><code>  $ cyradm [--user authid] [--authz authzid] [--[no]rc] [--systemrc file] [--userrc file] \
  &gt; [--port n] [--auth mechanism] [--server] server</code></pre><p>but possibly</p><pre><code>  $ perl -MCyrus::IMAP::Shell -e 'run("myscript")'
or even (not recommended)
  use Cyrus::IMAP::Admin::Shell;
  run('myscriptname');</code></pre><h2>DESCRIPTION</h2>
<p>This module implements <b>cyradm</b> in Perl. It is a shell around Cyrus::IMAP::Admin. Commands are provided in both Tcl-compatible forms and GNU-style long option forms.</p>
<p>The ``cyradm`` utility is a simple command line for performing common administrative tasks on a Cyrus IMAP server, written in Perl.</p>
<p>The cyradm utility can either be executed from a client where it has been installed and connect to the server via IMAP or it can be executed locally via a shell on the server.</p>
<p>cyradm understands /bin/sh-style redirection: any command can have its standard or error output redirected, with all sh-style redirections (except \&lt;\&gt;) supported. It does not currently understand pipes or backgrounding.</p>
<p>If the Term::Readline::Perl or Term::Readline::GNU modules are available, cyradm will use it.</p> <h2>COMMAND-LINE ARGUMENTS</h2>
<dl> 
<dt>&quot;--u&quot;, &quot;--user&quot; <i>user</i></dt> 
<dd>Authenticate with the specified username.</dd> 
<dt>&quot;--authz&quot; <i>user</i></dt> 
<dd>Authorize the connection as being the specified username.</dd> 
<dt>&quot;--norc&quot;, &quot;--rc&quot;</dt> 
<dd>(Do not) load the configuration files.</dd> 
<dt>&quot;--systemrc&quot; <i>file</i></dt> 
<dd>Use the system configuration file specified.</dd> 
<dt>&quot;--userrc&quot; <i>file</i></dt> 
<dd>Use the user configuration file specified.</dd> 
<dt>&quot;--port&quot; <i>port</i></dt> 
<dd>Connect to the *server* specified on the port specified.</dd> 
<dt>&quot;--auth&quot; <i>mechanism</i></dt> 
<dd>Use the mechanism specified to authenticate. One of PLAIN, LOGIN, etc.</dd> 
<dt>&quot;--help&quot;</dt> 
<dd>Show a help message about these command-line options.</dd> 
<dt>&quot;--version&quot;</dt> 
<dd>Display the version of Cyrus IMAP the current ``cyradm`` command is a part of.</dd> 
<dt>&quot;--server&quot; <i>server</i></dt> 
<dd>The server address to connect to.</dd>
</dl> <h2>COMMANDS</h2> <h3>authenticate</h3>
<p><b>authenticate</b> [&quot;--minssf&quot; <i>N</i>] [&quot;--maxssf&quot; <i>N</i>] [&quot;--mechanisms&quot; <i>list</i>] [&quot;--service&quot; <i>name</i>] [&quot;--tlskey&quot; <i>keyfile</i>] [&quot;--notls&quot;] [&quot;--cafile&quot; <i>cacertfile</i>] [&quot;--capath&quot; <i>cacertdir</i>] <i>user</i></p>
<p>Authenticate to server. You must already be connected to a server and Cyrus imapd will refuse to allow you to re-authenticate once you have authenticated once.</p>
<p>aliases: &quot;auth&quot;, &quot;login&quot;</p> <h3>chdir</h3>
<p><b>chdir</b> <i>directory</i></p>
<p>Change directory. A &quot;pwd&quot; builtin is not provided, but the default command action will run &quot;pwd&quot; from a shell if invoked.</p>
<p>aliases: &quot;cd&quot;</p> <h3>createmailbox</h3>
<p><b>createmailbox</b> [&quot;--partition&quot; <i>partition</i>] [&quot;--specialuse&quot; <i>specialuse</i>] <i>mailbox</i></p>
<p><b>createmailbox</b> [&quot;--specialuse&quot; <i>specialuse</i>] <i>mailbox</i> <i>partition</i></p>
<p>Create a mailbox on the default or a specified partition. Both old-style and getopt-style usages are accepted (combining them will produce an error). Optionally assign a special use to the mailbox.</p>
<p>New mailboxes inherit the ACL permissions of their parent mailbox, except for top-level mailboxes such as the user's INBOX. Mailboxes that are the user's INBOX are assigned all to the corresponding user.</p>
<dl> 
<dt>Example Usage</dt> 
<dd> <pre>    localhost&gt; :command:`cm user.john`
    localhost&gt; :command:`lm`
    user.john (\HasNoChildren)
    localhost&gt; :command:`lam user.john`
    john lrswipkxtecda
    </pre> <p>Note that in the above example, the &quot;unixhierarchysep&quot; setting in imapd.conf is set to 0. When using the UNIX hierarchy separator, the &quot;/&quot; (forward slash) character would be used as the hierarchy separator, and the example would look as follows:</p> </dd> 
<dt>Example Usage with &quot;unixhierarchysep: 1&quot;</dt> 
<dd> <pre>    localhost&gt; :command:`cm user/john`
    localhost&gt; :command:`lm`
    user/john (\HasNoChildren)
    localhost&gt; :command:`lam user/john`
    john lrswipkxtecda
    </pre> </dd> 
<dt>Note</dt> 
<dd>The above examples use the unqualified, shorthand user identifier john as the mailbox name. <p>With the use of virtual domains, controlled through the &quot;virtdomains&quot; setting in <b><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a></b>(5).</p> </dd>
</dl>
<p>aliases: &quot;cm&quot;, &quot;create&quot;</p> <h3>deleteaclmailbox</h3>
<p><b>deleteaclmailbox</b> <i>mailbox</i> <i>id</i> [...]</p>
<p>Remove ACLs from the specified mailbox.</p>
<p>aliases: &quot;delteacl&quot;, &quot;dam&quot;</p> <h3>deletemailbox</h3>
<p><b>deletemailbox</b> <i>mailbox</i></p>
<p>Delete the specified mailbox.</p>
<p>Administrators do not have implicit delete rights on mailboxes. Use the &quot;setaclmailbox&quot; command to grant the &quot;x&quot; permission to your principal if you need to delete a mailbox you do not own.</p>
<p>aliases: &quot;delete&quot;, &quot;dm&quot;</p> <h3>disconnect</h3>
<p><b>disconnect</b></p>
<p>Disconnect from the current server. The prompt will revert to &quot;cyradm&gt;&quot;. This does not quit cyradm.</p>
<p>aliases: &quot;disc&quot;</p> <h3>exit</h3>
<p><b>exit</b> [<i>number</i>]</p>
<p>Exit &quot;cyradm&quot;, optionally with a specific exit status; the exit status of the last command will be used if one is not specified.</p>
<p>aliases: &quot;quit&quot;</p> <h3>help</h3>
<p><b>help</b> [command]</p>
<p>Show help for &quot;command&quot; or all commands.</p>
<p>aliases: &quot;?&quot;</p> <h3>getmetadata</h3>
<p><b>getmetadata</b> [<i>mailbox</i>]</p>
<p>Display mailbox/server metadata</p>
<p>aliases: &quot;getmd&quot;</p> <h3>info</h3>
<p><b>info</b> [<i>mailbox</i>]</p>
<p>Display the mailbox/server annotations.</p> <h3>listaclmailbox</h3>
<p><b>listaclmailbox</b> <i>mailbox</i></p>
<p>List ACLs on the specified mailbox.</p>
<p>aliases: &quot;lam&quot;, &quot;listacl&quot;</p> <h3>listmailbox</h3>
<p><b>listmailbox</b> [&quot;--subscribed&quot;] [&quot;--specialuse&quot;] [<i>pattern</i> [<i>reference</i>]]</p>
<p>List all, or all subscribed or special-use, mailboxes matching the specified pattern. The pattern may have embedded wildcards '*' or '%', which match anything or anything except the separator character, respectively.</p>
<p>Mailboxes returned will be relative to the specified reference if one is specified. This allows a mailbox list to be limited to a particular hierarchy.</p>
<p>In some cases when the '%' wildcard is used to end a pattern, it may match an entry which is not a mailbox but which contains other mailboxes. In this case, the entry will be parenthesized to indicate that it is a root for other mailboxes, as opposed to a mailbox itself.</p>
<p>aliases: &quot;list&quot;, &quot;lm&quot;</p> <h3>listquota</h3>
<p><b>listquota</b> <i>root</i></p>
<p>List quotas on specified root. If the specified mailbox path does not have a quota assigned, an error will be raised; see &quot;listquotaroot&quot; for a way to find the quota root for a mailbox.</p>
<p>aliases: &quot;lq&quot;</p> <h3>listquotaroot</h3>
<p><b>listquotaroot</b> <i>mailbox</i></p>
<p>Show quota roots and quotas for mailbox</p>
<p>aliases: &quot;lqm&quot;, &quot;lqr&quot;</p> <h3>mboxconfig</h3>
<p><b>mboxconfig</b> [&quot;--private&quot;] <i>mailbox</i> <i>attribute</i> <i>value</i></p>
<p>Set mailbox metadata, optionally set the private instead of the shared version of the metadata. A value of &quot;none&quot; will remove the attribute.</p>
<p>The currently supported attributes are:</p>
<dl> 
<dt>&quot;comment&quot; <i>description</i></dt> 
<dd>Sets a comment or description associated with the mailbox.</dd> 
<dt>&quot;expire&quot; <i>days</i></dt> 
<dd>Sets the number of days after which messages will be expired from the mailbox.</dd> 
<dt>&quot;news2mail&quot; <i>address</i></dt> 
<dd>Sets an email address to which messages injected into the server via NNTP will be sent.</dd> 
<dt>&quot;pop3showafter&quot; <i>time</i></dt> 
<dd>Sets a time (in RFC3501 format, for example &quot;6-Jan-2011 11:45:32 +1100&quot;) which specifies a cutoff date such that POP3 fetching of the folder does not see messages whose internaldate is before or equal to the date.</dd> 
<dt>&quot;sharedseen&quot; <i>true|false</i></dt> 
<dd>Enables the use of a shared \Seen flag on messages rather than a per-user \Seen flag. The 's' right in the mailbox ACL still controls whether a user can set the shared \Seen flag.</dd> 
<dt>&quot;sieve&quot; <i>scriptname</i></dt> 
<dd>Indicates the name of the global sieve script that should be run when a message is delivered to the shared mailbox (not used for personal mailboxes).</dd> 
<dt>&quot;squat&quot; <i>true|false</i></dt> 
<dd>Indicates that the mailbox should have a squat index created for it.</dd>
</dl>
<p>aliases: &quot;mboxcfg&quot;</p> <h3>reconstruct</h3>
<p><b>reconstruct</b> [&quot;-r&quot;] <i>mailbox</i></p>
<p>Reconstruct the specified mailbox, optionally recursing and reconstructing child mailboxes if the &quot;-r&quot; flag is given.</p>
<p>For more information see <b><a href="/docs/linux/man/8-reconstruct/">reconstruct</a></b>(8).</p> <h3>renamemailbox</h3>
<p><b>renamemailbox</b> [&quot;--partition&quot; <i>partition</i>] <i>oldname</i> <i>newname</i></p>
<p><b>renamemailbox</b> <i>oldname</i> <i>newname</i> [<i>partition</i>]</p>
<p>Rename the specified mailbox, optionally moving it to a different partition. Both old-style and getopt-style usages are accepted; combining them will produce an error.</p>
<p>aliases: &quot;rename&quot;, &quot;renm&quot;</p> <h3>server</h3>
<p><b>server</b></p>
<p><b>server</b> <i>[--noauthenticate]</i> <i>[server]</i></p>
<p>With no arguments, show the current server. With an argument, connect to that server. It will prompt for automatic login unless the &quot;--noauthenticate&quot; option is specified. (This may change; in particular, either automatic authentication will be removed or all &quot;authenticate&quot; options will be added.)</p>
<p>When connected to a server, <b>cyradm</b>'s prompt changes from &quot;cyradm&gt;&quot; to &quot;servername&gt;&quot;, where <i>servername</i> is the fully qualified domain name of the connected server.</p>
<p>aliases: &quot;connect&quot;, &quot;servername&quot;</p> <h3>setaclmailbox</h3>
<p><b>setaclmailbox</b> <i>mailbox</i> <i>id</i> <i>rights</i> [<i>id</i> <i>rights</i> ...]</p>
<p>Set ACLs on a mailbox. The ACL may be one of the special strings &quot;none&quot;, &quot;read&quot; (&quot;lrs&quot;), &quot;post&quot; (&quot;lrsp&quot;), &quot;append&quot; (&quot;lrsip&quot;), &quot;write&quot; (&quot;lrswipkxte&quot;), &quot;delete&quot; (&quot;lrxte&quot;), or &quot;all&quot; (&quot;lrswipkxte&quot;), or any combinations of the ACL codes:</p>
<dl> 
<dt><b>l</b></dt> 
<dd>Lookup (mailbox is visible to LIST/LSUB, SUBSCRIBE mailbox)</dd> 
<dt><b>r</b></dt> 
<dd>Read (SELECT/EXAMINE the mailbox, perform STATUS)</dd> 
<dt><b>s</b></dt> 
<dd>Seen (set/clear \SEEN flag via STORE, also set \SEEN flag during APPEND/COPY/FETCH BODY[...])</dd> 
<dt><b>w</b></dt> 
<dd>Write flags other than \SEEN and \DELETED</dd> 
<dt><b>i</b></dt> 
<dd>Insert (APPEND, COPY destination)</dd> 
<dt><b>p</b></dt> 
<dd>Post (send mail to mailbox)</dd> 
<dt><b>k</b></dt> 
<dd>Create mailbox (CREATE new sub-mailboxes, parent for new mailbox in RENAME)</dd> 
<dt><b>x</b></dt> 
<dd>Delete mailbox (DELETE mailbox, old mailbox name in RENAME)</dd> 
<dt><b>t</b></dt> 
<dd>Delete messages (set/clear \DELETED flag via STORE, also set \DELETED flag during APPEND/COPY)</dd> 
<dt><b>e</b></dt> 
<dd>Perform EXPUNGE and expunge as part of CLOSE</dd> 
<dt><b>a</b></dt> 
<dd>Administer (SETACL/DELETEACL/GETACL/LISTRIGHTS)</dd>
</dl>
<p>aliases: &quot;setacl&quot;, &quot;sam&quot;</p> <h3>setinfo</h3>
<p><b>setinfo</b> <i>attribute</i> <i>value</i></p>
<p>Set server metadata. A value of &quot;none&quot; will remove the attribute. The currently supported attributes are:</p>
<dl> 
<dt>&quot;motd&quot; <i>message</i></dt> 
<dd>Sets a &quot;message of the day&quot;. The message gets displayed as an ALERT upon connection.</dd> 
<dt>&quot;comment&quot; <i>note</i></dt> 
<dd>Sets a comment or description associated with the server.</dd> 
<dt>&quot;admin&quot; <i>address</i></dt> 
<dd>Sets the administrator email address for the server.</dd> 
<dt>&quot;shutdown&quot; <i>message</i></dt> 
<dd>Sets a shutdown message. The message gets displayed as an ALERT and all users are disconnected from the server (subsequent logins are disallowed).</dd> 
<dt>&quot;expire&quot; <i>days</i></dt> 
<dd>Sets the number of days after which messages will be expired from the server (unless overridden by a mailbox annotation).</dd> 
<dt>&quot;squat&quot; <i>true|false</i></dt> 
<dd>Indicates that all mailboxes should have a squat indexes created for them (unless overridden by a mailbox annotation).</dd>
</dl> <h3>setmetadata</h3>
<p><b>setmetadata</b> [--private] mailbox [<i>annotation</i>] <i>value</i></p>
<p>Set metadata on mailbox, where <i>annotation</i> is one of [comment|expire|news2mail|pop3showafter|sharedseen|sieve|specialuse| squat|/&lt;explicit annotation&gt;].</p>
<p>Note that <i>value</i> with a leading backslash must be escaped with an additional backslash. For example:</p>

<pre>  setmetadata --private Spam specialuse &quot;\\Junk&quot;
</pre>
<p>Note, too, that &quot;private&quot; annotations are private to the user currently authenticated as, not necessarily the owner of the mailbox. To set annotations for another user you must authorize as that user.</p>
<p>In addition to the use of optional flag <b>--private</b>, one may use a more explicit syntax, prefixing the annotation with '/shared/' or '/private/' as in this example:</p>

<pre>  setmetadata Spam /private/specialuse &quot;\\Junk&quot;
</pre>
<p>aliases: &quot;setmd&quot;</p> <h3>setquota</h3>
<p><b>setquota</b> <i>root</i> <i>resource</i> <i>value</i> [<i>resource</i> <i>value</i> ...]</p>
<p>Set a quota on the specified root, which may or may not be an actual mailbox. The <i>resources</i> understood by <b>Cyrus</b> are &quot;STORAGE&quot;, &quot;MESSAGE&quot;, &quot;X-NUM-FOLDERS&quot; and &quot;X-ANNOTATION-STORAGE&quot;. The storage units are, as defined in RFC 2087, groups of 1024 octets (i.e. Kilobytes). The <i>value</i> may be the special string &quot;none&quot; which will remove the quota.</p>
<p>aliases: &quot;sq&quot;</p> <h3>subscribe</h3>
<p><b>subscribe</b> <i>mailbox</i></p>
<p>Subscribe to the given mailbox.</p> <h3>unsubscribe</h3>
<p><b>unsubscribe</b> <i>mailbox</i></p>
<p>Unsubscribe to the given mailbox.</p> <h3>version</h3>
<p><b>version</b></p>
<p>Display the version info of the current server.</p>
<p>aliases: &quot;ver&quot;</p> <h3>xfermailbox</h3>
<p><b>xfermailbox</b> [&quot;--partition&quot; <i>partition</i>] <i>mailbox</i> <i>server</i></p>
<p><b>xfermailbox</b> <i>mailbox</i> <i>server</i> [<i>partition</i>]</p>
<p>Transfer (relocate) the specified mailbox to a different server. Both old-style and getopt-style usages are accepted; combining them will produce an error.</p>
<p>aliases: &quot;xfer&quot;</p> <h2>NOTES</h2>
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
<p>Cyrus::IMAP::Admin, Term::ReadLine, <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>imapd</b>(8), <b><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a></b>(5), <b><a href="/docs/linux/man/8-reconstruct/">reconstruct</a></b>(8)</p>

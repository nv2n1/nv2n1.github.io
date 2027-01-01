---
title: "cyrus-cyradm(8)"
name: "cyrus-cyradm"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-cyradm/"
description: "Cyrus::IMAP::Shell – Perl version of cyradm"
---

<p>cyradm – Cyrus IMAP documentation</p> <h2>NAME</h2>
<p>Cyrus::IMAP::Shell - Perl version of cyradm</p> <h2>SYNOPSIS</h2>
<pre><code>$ cyradm [--user authid] [--authz authzid] [--[no]rc] [--systemrc file] [--userrc file] \
&gt; [--port n] [--auth mechanism] [--server] server</code></pre><p>but possibly</p><pre><code>$ perl -MCyrus::IMAP::Shell -e 'run("myscript")'
or even (not recommended)
use Cyrus::IMAP::Admin::Shell;
run('myscriptname');</code></pre><h2>DESCRIPTION</h2>
<p>This module implements <b>cyradm</b> in Perl. It is a shell around <i>Cyrus::IMAP::Admin</i>. Commands are provided in both Tcl-compatible forms and GNU-style long option forms.</p>
<p>The ``cyradm`` utility is a simple command line for performing common administrative tasks on a Cyrus IMAP server, written in Perl.</p>
<p>The cyradm utility can either be executed from a client where it has been installed and connect to the server via IMAP or it can be executed locally via a shell on the server.</p>
<p>cyradm understands /bin/sh-style redirection: any command can have its standard or error output redirected, with all sh-style redirections (except) supported. It does not currently understand pipes or backgrounding.</p>
<p>If the <i>Term::Readline::Perl</i> or <i>Term::Readline::GNU</i> modules are available, cyradm will use it.</p> <h2>COMMAND-LINE ARGUMENTS</h2> <dl> 
<dt>•</dt> 
<dd><b>--u</b>, <b>--user</b> <i>user</i></dd>
</dl><p>Authenticate with the specified username.</p><dl> 
<dt>•</dt> 
<dd><b>--authz</b> <i>user</i></dd>
</dl><p>Authorize the connection as being the specified username.</p><dl> 
<dt>•</dt> 
<dd><b>--norc</b>, <b>--rc</b></dd>
</dl><p>(Do not) load the configuration files.</p><dl> 
<dt>•</dt> 
<dd><b>--systemrc</b> <i>file</i></dd>
</dl><p>Use the system configuration file specified.</p><dl> 
<dt>•</dt> 
<dd><b>--userrc</b> <i>file</i></dd>
</dl><p>Use the user configuration file specified.</p><dl> 
<dt>•</dt> 
<dd><b>--port</b> <i>port</i></dd>
</dl><p>Connect to the *server* specified on the port specified.</p><dl> 
<dt>•</dt> 
<dd><b>--auth</b> <i>mechanism</i></dd>
</dl><p>Use the mechanism specified to authenticate. One of PLAIN, LOGIN, etc.</p><dl> 
<dt>•</dt> 
<dd><b>--help</b></dd>
</dl><p>Show a help message about these command-line options.</p><dl> 
<dt>•</dt> 
<dd><b>--version</b></dd>
</dl><p>Display the version of Cyrus IMAP the current ``cyradm`` command is a part of.</p><dl> 
<dt>•</dt> 
<dd><b>--server</b> <i>server</i></dd>
</dl><p>The server address to connect to.</p><h2>COMMANDS</h2> <h3>authenticate</h3>
<p><b>authenticate</b> [<b>--minssf</b> <i>N</i>] [<b>--maxssf</b> <i>N</i>] [<b>--mechanisms</b> <i>list</i>] [<b>--service</b> <i>name</i>] [<b>--tlskey</b> <i>keyfile</i>] [<b>--notls</b>] [<b>--cafile</b> <i>cacertfile</i>] [<b>--capath</b> <i>cacertdir</i>] <i>user</i></p>
<p>Authenticate to server. You must already be connected to a server and Cyrus imapd will refuse to allow you to re-authenticate once you have authenticated once.</p>
<p>aliases: <b>auth</b>, <b>login</b></p> <h3>chdir</h3>
<p><b>chdir</b> <i>directory</i></p>
<p>Change directory. A <b>pwd</b> builtin is not provided, but the default command action will run <b>pwd</b> from a shell if invoked.</p>
<p>aliases: <b>cd</b></p> <h3>createmailbox</h3>
<p><b>createmailbox</b> [<b>--partition</b> <i>partition</i>] [<b>--specialuse</b> <i>specialuse</i>] <i>mailbox</i></p>
<p><b>createmailbox</b> [<b>--specialuse</b> <i>specialuse</i>] <i>mailbox</i> <i>partition</i></p>
<p>Create a mailbox on the default or a specified partition. Both old-style and getopt-style usages are accepted (combining them will produce an error). Optionally assign a special use to the mailbox.</p>
<p>New mailboxes inherit the ACL permissions of their parent mailbox, except for top-level mailboxes such as the user's INBOX. Mailboxes that are the user's INBOX are assigned all to the corresponding user.</p> <dl> 
<dt>•</dt> 
<dd>Example Usage</dd>
</dl>
<pre>localhost&gt; :command:`cm user.john`
localhost&gt; :command:`lm`
user.john (\HasNoChildren)
localhost&gt; :command:`lam user.john`
john lrswipkxtecda
</pre>
<p>Note that in the above example, the <b>unixhierarchysep</b> setting in imapd.conf is set to <b>0</b>. When using the UNIX hierarchy separator, the <b>/</b> (forward slash) character would be used as the hierarchy separator, and the example would look as follows:</p>
<dl> 
<dt>•</dt> 
<dd>Example Usage with <b>unixhierarchysep: 1</b></dd>
</dl>
<pre>localhost&gt; :command:`cm user/john`
localhost&gt; :command:`lm`
user/john (\HasNoChildren)
localhost&gt; :command:`lam user/john`
john lrswipkxtecda
</pre>
<dl> 
<dt>•</dt> 
<dd>Note</dd>
</dl><p>The above examples use the unqualified, shorthand user identifier john as the mailbox name.</p><p>With the use of virtual domains, controlled through the <b>virtdomains</b> setting in <a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5).</p>
<p>aliases: <b>cm</b>, <b>create</b></p> <h3>deleteaclmailbox</h3>
<p><b>deleteaclmailbox</b> <i>mailbox</i> <i>id</i> [...]</p>
<p>Remove ACLs from the specified mailbox.</p>
<p>aliases: <b>delteacl</b>, <b>dam</b></p> <h3>deletemailbox</h3>
<p><b>deletemailbox</b> <i>mailbox</i></p>
<p>Delete the specified mailbox.</p>
<p>Administrators do not have implicit delete rights on mailboxes. Use the <i>setaclmailbox</i> command to grant the <b>x</b> permission to your principal if you need to delete a mailbox you do not own.</p>
<p>aliases: <b>delete</b>, <b>dm</b></p> <h3>disconnect</h3>
<p><b>disconnect</b></p>
<p>Disconnect from the current server. The prompt will revert to <b>cyradm&gt;</b>. This does not quit cyradm.</p>
<p>aliases: <b>disc</b></p> <h3>exit</h3>
<p><b>exit</b> [<i>number</i>]</p>
<p>Exit <b>cyradm</b>, optionally with a specific exit status; the exit status of the last command will be used if one is not specified.</p>
<p>aliases: <b>quit</b></p> <h3>help</h3>
<p><b>help</b> [command]</p>
<p>Show help for <b>command</b> or all commands.</p>
<p>aliases: <b>?</b></p> <h3>getmetadata</h3>
<p><b>getmetadata</b> [<i>mailbox</i>]</p>
<p>Display mailbox/server metadata</p>
<p>aliases: <b>getmd</b></p> <h3>info</h3>
<p><b>info</b> [<i>mailbox</i>]</p>
<p>Display the mailbox/server annotations.</p> <h3>listaclmailbox</h3>
<p><b>listaclmailbox</b> <i>mailbox</i></p>
<p>List ACLs on the specified mailbox.</p>
<p>aliases: <b>lam</b>, <b>listacl</b></p> <h3>listmailbox</h3>
<p><b>listmailbox</b> [<b>--subscribed</b>] [<b>--specialuse</b>] [<i>pattern</i> [<i>reference</i>]]</p>
<p>List all, or all subscribed or special-use, mailboxes matching the specified pattern. The pattern may have embedded wildcards <b>'\*'</b> or <b>'%'</b>, which match anything or anything except the separator character, respectively.</p>
<p>Mailboxes returned will be relative to the specified reference if one is specified. This allows a mailbox list to be limited to a particular hierarchy.</p>
<p>In some cases when the <b>'%'</b> wildcard is used to end a pattern, it may match an entry which is not a mailbox but which contains other mailboxes. In this case, the entry will be parenthesized to indicate that it is a root for other mailboxes, as opposed to a mailbox itself.</p>
<p>aliases: <b>list</b>, <b>lm</b></p> <h3>listquota</h3>
<p><b>listquota</b> <i>root</i></p>
<p>List quotas on specified root. If the specified mailbox path does not have a quota assigned, an error will be raised; see <i>listquotaroot</i> for a way to find the quota root for a mailbox.</p>
<p>aliases: <b>lq</b></p> <h3>listquotaroot</h3>
<p><b>listquotaroot</b> <i>mailbox</i></p>
<p>Show quota roots and quotas for mailbox</p>
<p>aliases: <b>lqm</b>, <b>lqr</b></p> <h3>mboxconfig</h3>
<p><b>mboxconfig</b> [<b>--private</b>] <i>mailbox</i> <i>attribute</i> <i>value</i></p>
<p>Set mailbox metadata, optionally set the private instead of the shared version of the metadata. A value of &quot;none&quot; will remove the attribute.</p>
<p>The currently supported attributes are:</p> <dl> 
<dt>•</dt> 
<dd><b>comment</b> <i>description</i></dd>
</dl><p>Sets a comment or description associated with the mailbox.</p><dl> 
<dt>•</dt> 
<dd><b>expire</b> <i>days</i></dd>
</dl><p>Sets the number of days after which messages will be expired from the mailbox.</p><dl> 
<dt>•</dt> 
<dd><b>news2mail</b> <i>address</i></dd>
</dl><p>Sets an email address to which messages injected into the server via NNTP will be sent.</p><dl> 
<dt>•</dt> 
<dd><b>pop3showafter</b> <i>time</i></dd>
</dl><p>Sets a time (in RFC3501 format, for example &quot;6-Jan-2011 11:45:32 +1100&quot;) which specifies a cutoff date such that POP3 fetching of the folder does not see messages whose internaldate is before or equal to the date.</p><dl> 
<dt>•</dt> 
<dd><b>sharedseen</b> <i>true|false</i></dd>
</dl><p>Enables the use of a shared Seen flag on messages rather than a per-user Seen flag. The 's' right in the mailbox ACL still controls whether a user can set the shared Seen flag.</p><dl> 
<dt>•</dt> 
<dd><b>sieve</b> <i>scriptname</i></dd>
</dl><p>Indicates the name of the global sieve script that should be run when a message is delivered to the shared mailbox (not used for personal mailboxes).</p><dl> 
<dt>•</dt> 
<dd><b>squat</b> <i>true|false</i></dd>
</dl><p>Indicates that the mailbox should have a squat index created for it.</p><p>aliases: <b>mboxcfg</b></p> <h3>reconstruct</h3>
<p><b>reconstruct</b> [<b>-r</b>] <i>mailbox</i></p>
<p>Reconstruct the specified mailbox, optionally recursing and reconstructing child mailboxes if the <b>-r</b> flag is given.</p>
<p>For more information see <a href="/docs/linux/man/8-reconstruct/">reconstruct</a>(8).</p> <h3>renamemailbox</h3>
<p><b>renamemailbox</b> [<b>--partition</b> <i>partition</i>] <i>oldname</i> <i>newname</i></p>
<p><b>renamemailbox</b> <i>oldname</i> <i>newname</i> [<i>partition</i>]</p>
<p>Rename the specified mailbox, optionally moving it to a different partition. Both old-style and getopt-style usages are accepted; combining them will produce an error.</p>
<p>aliases: <b>rename</b>, <b>renm</b></p> <h3>server</h3>
<p><b>server</b></p>
<p><b>server</b> <i>[--noauthenticate]</i> <i>[server]</i></p>
<p>With no arguments, show the current server. With an argument, connect to that server. It will prompt for automatic login unless the <b>--noauthenticate</b>option is specified. (This may change; in particular, either automatic authentication will be removed or all <i>authenticate</i> options will be added.)</p>
<p>When connected to a server, <b>cyradm</b>'s prompt changes from <b>cyradm&gt;</b> to <b>servername&gt;</b>, where <i>servername</i> is the fully qualified domain name of the connected server.</p>
<p>aliases: <b>connect</b>, <b>servername</b></p> <h3>setaclmailbox</h3>
<p><b>setaclmailbox</b> <i>mailbox</i> <i>id</i> <i>rights</i> [<i>id</i> <i>rights</i> ...]</p>
<p>Set ACLs on a mailbox. The ACL may be one of the special strings <b>none</b>, <b>read</b> (<b>lrs</b>), <b>post</b> (<b>lrsp</b>), <b>append</b> (<b>lrsip</b>), <b>write</b>(<b>lrswipkxte</b>), <b>delete</b> (<b>lrxte</b>), or <b>all</b> (<b>lrswipkxte</b>), or any combinations of the ACL codes:</p> <dl> 
<dt>•</dt> 
<dd><b>l</b></dd>
</dl><p>Lookup (mailbox is visible to LIST/LSUB, SUBSCRIBE mailbox)</p><dl> 
<dt>•</dt> 
<dd><b>r</b></dd>
</dl><p>Read (SELECT/EXAMINE the mailbox, perform STATUS)</p><dl> 
<dt>•</dt> 
<dd><b>s</b></dd>
</dl><p>Seen (set/clear SEEN flag via STORE, also set SEEN flag during APPEND/COPY/FETCH BODY[...])</p><dl> 
<dt>•</dt> 
<dd><b>w</b></dd>
</dl><p>Write flags other than SEEN and DELETED</p><dl> 
<dt>•</dt> 
<dd><b>i</b></dd>
</dl><p>Insert (APPEND, COPY destination)</p><dl> 
<dt>•</dt> 
<dd><b>p</b></dd>
</dl><p>Post (send mail to mailbox)</p><dl> 
<dt>•</dt> 
<dd><b>k</b></dd>
</dl><p>Create mailbox (CREATE new sub-mailboxes, parent for new mailbox in RENAME)</p><dl> 
<dt>•</dt> 
<dd><b>x</b></dd>
</dl><p>Delete mailbox (DELETE mailbox, old mailbox name in RENAME)</p><dl> 
<dt>•</dt> 
<dd><b>t</b></dd>
</dl><p>Delete messages (set/clear DELETED flag via STORE, also set DELETED flag during APPEND/COPY)</p><dl> 
<dt>•</dt> 
<dd><b>e</b></dd>
</dl><p>Perform EXPUNGE and expunge as part of CLOSE</p><dl> 
<dt>•</dt> 
<dd><b>a</b></dd>
</dl><p>Administer (SETACL/DELETEACL/GETACL/LISTRIGHTS)</p><p>aliases: <b>setacl</b>, <b>sam</b></p> <h3>setinfo</h3>
<p><b>setinfo</b> <i>attribute</i> <i>value</i></p>
<p>Set server metadata. A value of &quot;none&quot; will remove the attribute. The currently supported attributes are:</p> <dl> 
<dt>•</dt> 
<dd><b>motd</b> <i>message</i></dd>
</dl><p>Sets a &quot;message of the day&quot;. The message gets displayed as an ALERT upon connection.</p><dl> 
<dt>•</dt> 
<dd><b>comment</b> <i>note</i></dd>
</dl><p>Sets a comment or description associated with the server.</p><dl> 
<dt>•</dt> 
<dd><b>admin</b> <i>address</i></dd>
</dl><p>Sets the administrator email address for the server.</p><dl> 
<dt>•</dt> 
<dd><b>shutdown</b> <i>message</i></dd>
</dl><p>Sets a shutdown message. The message gets displayed as an ALERT and all users are disconnected from the server (subsequent logins are disallowed).</p><dl> 
<dt>•</dt> 
<dd><b>expire</b> <i>days</i></dd>
</dl><p>Sets the number of days after which messages will be expired from the server (unless overridden by a mailbox annotation).</p><dl> 
<dt>•</dt> 
<dd><b>squat</b> <i>true|false</i></dd>
</dl><p>Indicates that all mailboxes should have a squat indexes created for them (unless overridden by a mailbox annotation).</p><h3>setmetadata</h3>
<p><b>setmetadata</b> [--private] mailbox [<i>annotation</i>] <i>value</i></p>
<p>Set metadata on mailbox, where <i>annotation</i> is one of [comment|expire|news2mail|pop3showafter|sharedseen|sieve|specialuse| squat|/&lt;explicit annotation&gt;].</p>
<p>Note that <i>value</i> with a leading backslash must be escaped with an additional backslash. For example:</p> 
<pre>setmetadata --private Spam specialuse &quot;\\Junk&quot;
</pre>
<p>Note, too, that &quot;private&quot; annotations are private to the user currently authenticated as, not necessarily the owner of the mailbox. To set annotations for another user you must authorize as that user.</p>
<p>In addition to the use of optional flag <b>--private</b>, one may use a more explicit syntax, prefixing the annotation with '/shared/' or '/private/' as in this example:</p> 
<pre>setmetadata Spam /private/specialuse &quot;\\Junk&quot;
</pre>
<p>aliases: <b>setmd</b></p> <h3>setquota</h3>
<p><b>setquota</b> <i>root</i> <i>resource</i> <i>value</i> [<i>resource</i> <i>value</i> ...]</p>
<p>Set a quota on the specified root, which may or may not be an actual mailbox. The <i>resources</i> understood by <b>Cyrus</b> are <b>STORAGE</b>, <b>MESSAGE</b>, <b>X-NUM-FOLDERS</b> and <b>X-ANNOTATION-STORAGE</b>. The storage units are, as defined in RFC 2087, groups of 1024 octets (i.e. Kilobytes). The <i>value</i> may be the special string <b>none</b> which will remove the quota.</p>
<p>aliases: <b>sq</b></p> <h3>subscribe</h3>
<p><b>subscribe</b> <i>mailbox</i></p>
<p>Subscribe to the given mailbox.</p> <h3>unsubscribe</h3>
<p><b>unsubscribe</b> <i>mailbox</i></p>
<p>Unsubscribe to the given mailbox.</p> <h3>version</h3>
<p><b>version</b></p>
<p>Display the version info of the current server.</p>
<p>aliases: <b>ver</b></p> <h3>xfermailbox</h3>
<p><b>xfermailbox</b> [<b>--partition</b> <i>partition</i>] <i>mailbox</i> <i>server</i></p>
<p><b>xfermailbox</b> <i>mailbox</i> <i>server</i> [<i>partition</i>]</p>
<p>Transfer (relocate) the specified mailbox to a different server. Both old-style and getopt-style usages are accepted; combining them will produce an error.</p>
<p>aliases: <b>xfer</b></p> <h2>NOTES</h2>
<p>GNU-style long options must be given in their entirety; Tcl-style options may be abbreviated.</p>
<p>Tcl-style options are provided as a compatibility feature. They will probably go away in the future.</p>
<p>Multiple commands can be given on a line, separated by <b>';'</b> characters.</p>
<p>All commands set an exit status, which at present is not useful.</p>
<p>Unknown commands are passed to a subshell for execution.</p>
<p>The Tcl version of <b>cyradm</b> is used for scripting as well as interactively. While this is possible to a limited extent by use of the <b>run</b> method, scripting would normally be done with <b>Cyrus::IMAP::Admin</b>, which is far more flexible than either interactive <b>cyradm</b> or the Tcl scripting mechanism for Cyrus.</p>
<p><b>cyradm</b> understands <b>/bin/sh</b>-style redirection: any command can have its standard or error output redirected, with all <b>sh</b>-style redirections (except <b>&lt;&gt;</b>) supported. It does not currently understand pipes or backgrounding.</p>
<p>If the <b>Term::Readline::Perl</b> or <b>Term::Readline::GNU</b> modules are available, <b>cyradm</b> will use it.</p>
<p>An alias facility is implemented internally, but no access is currently provided to it. This will change, if only to allow some of the predefined aliases to be removed if they conflict with useful shell commands.</p> <h2>AUTHOR</h2>
<p>Brandon S. Allbery, <i>allbery@ece.cmu.edu</i></p> <h2>SEE ALSO</h2>
<p>Cyrus::IMAP::Admin, Term::ReadLine, <a href="/docs/linux/man/1-sh/">sh</a>(1), <a href="/docs/linux/man/1-perl/">perl</a>(1), imapd(8), <a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5), <a href="/docs/linux/man/8-reconstruct/">reconstruct</a>(8)</p>
<p><i>imapd(8)</i>, <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>, <i><a href="/docs/linux/man/8-reconstruct/">reconstruct</a>(8)</i>.</p> <h2>AUTHOR</h2>
<p>The Cyrus Team</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>

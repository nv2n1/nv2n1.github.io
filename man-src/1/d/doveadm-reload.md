---

title: "doveadm-reload(1)"
name: "doveadm-reload"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-reload/"
description: "doveadm – Dovecot's administration utility"
---

<p><b>doveadm</b> - Dovecot's administration utility</p> <h2>SYNOPSIS</h2>
<pre><code>doveadm [-DOkv] [-i instance-name]
    [-c config-file] [-o key=value [
    .. ]] [-f formatter] command [command_options]
    [command_arguments]</code></pre><h2>DESCRIPTION</h2>
<p><b>doveadm</b> is the Dovecot administration tool. It can be used to manage various parts of Dovecot, as well as access users' mailboxes.</p>
<p>Execute <b>doveadm help</b>, for a command usage listing.</p> <h2>GLOBAL OPTIONS</h2>
<p>Global <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) <i>options</i>:</p>
<p><b>-D</b></p> <p>Enables <i>verbosity</i> and debug messages.</p> 

<p><b>-O</b></p> <p>Do not read any config file, just use defaults. The <b>dovecot_storage_version</b> setting defaults to the latest version, but can be overridden with <b>-o</b>.</p> 

<p><b>-k</b></p> <p>Preserve entire environment for doveadm, not just <b>import_environment</b> setting.</p> 

<p><b>-v</b></p> <p>Enables verbosity, including progress counter.</p> 

<p><b>-i</b> <i>instance-name</i></p> <p>If using multiple Dovecot instances, choose the config file based on this instance name.</p>
<p>See <b>instance_name</b> setting for more information.</p> 

<p><b>-c</b> <i>config-file</i></p> <p>Read configuration from the given <i>config-file</i>. By default it first reads config socket, and then falls back to <i>/etc/dovecot/dovecot.conf</i>. You can also point this to config socket of some instance running compatible version.</p> 

<p><b>-o</b> <i>setting</i><b>=</b><i>value</i></p> <p>Overrides the configuration <i>setting</i> from <i>/etc/dovecot/dovecot.conf</i> and from the userdb with the given <i>value</i>. In order to override multiple settings, the <b>-o</b> option may be specified multiple times.</p> 

<p><b>-f</b> <i>formatter</i></p> <p>Specifies the <i>formatter</i> for formatting the output. Supported formatters are:</p>
<p><b>flow</b></p> <p>prints each line with <i>key</i><b>=</b><i>value</i> pairs.</p> 
<p><b>json</b></p> <p>prints a JSON array of JSON objects.</p> 
<p><b>pager</b></p> <p>prints each <i>key</i>: <i>value</i> pair on its own line and separates records with form feed character (<b>^L</b>).</p> 
<p><b>tab</b></p> <p>prints a table header followed by tab separated value lines.</p> 
<p><b>table</b></p> <p>prints a table header followed by adjusted value lines.</p> 

 <h2>COMMANDS</h2>
<p>These commands work directly with Dovecot's master process.</p> <h3>doveadm reload</h3>
<p>Force <a href="/docs/linux/man/1-dovecot/">dovecot</a>(1) to reload the configuration.</p> <h3>doveadm stop</h3>
<p>Stop <a href="/docs/linux/man/1-dovecot/">dovecot</a>(1) and all its child processes.</p> <h2>ADDITIONAL MASTER COMMANDS</h2> <h3>doveadm config</h3>
<p><a href="/docs/linux/man/1-doveconf/">doveconf</a>(1), Dump Dovecot configuration.</p> <h3>doveadm exec</h3>
<p><a href="/docs/linux/man/1-doveadm-exec/">doveadm-exec</a>(1), Easily execute commands from Dovecot's libexec_dir.</p> <h3>doveadm instance</h3>
<p><a href="/docs/linux/man/1-doveadm-instance/">doveadm-instance</a>(1), Manage the list of running Dovecot instances.</p> <h3>doveadm kick</h3>
<p><a href="/docs/linux/man/1-doveadm-kick/">doveadm-kick</a>(1), Disconnect users by user name and/or IP address.</p> <h3>doveadm log</h3>
<p><a href="/docs/linux/man/1-doveadm-log/">doveadm-log</a>(1), Locate, test or reopen Dovecot's log files.</p> <h3>doveadm penalty</h3>
<p><a href="/docs/linux/man/1-doveadm-penalty/">doveadm-penalty</a>(1), Show current penalties.</p> <h3>doveadm proxy</h3>
<p>doveadm-proxy(1), Handle Dovecot proxy connections.</p> <h3>doveadm who</h3>
<p><a href="/docs/linux/man/1-doveadm-who/">doveadm-who</a>(1), Show who is logged into the Dovecot server.</p> <h2>AUTHENTICATION COMMANDS</h2> <h3>doveadm auth</h3>
<p><a href="/docs/linux/man/1-doveadm-auth/">doveadm-auth</a>(1), Test authentication for a user.</p> <h3>doveadm pw</h3>
<p><a href="/docs/linux/man/1-doveadm-pw/">doveadm-pw</a>(1), Dovecot's password hash generator.</p> <h3>doveadm user</h3>
<p><a href="/docs/linux/man/1-doveadm-user/">doveadm-user</a>(1), Perform a user lookup in Dovecot's userdbs</p> <h2>MAILBOX COMMANDS</h2> <h3>doveadm acl</h3>
<p>doveadm-acl(1), Manage Access Control List (ACL).</p> <h3>doveadm altmove</h3>
<p><a href="/docs/linux/man/1-doveadm-altmove/">doveadm-altmove</a>(1), Move matching mails to the alternative storage.</p> <h3>doveadm backup</h3>
<p>doveadm-sync(1), Dovecot's one-way mailbox synchronization utility.</p> <h3>doveadm copy</h3>
<p><a href="/docs/linux/man/1-doveadm-move/">doveadm-move</a>(1), Copy/move messages matching the given search query into another mailbox.</p> <h3>doveadm deduplicate</h3>
<p><a href="/docs/linux/man/1-doveadm-deduplicate/">doveadm-deduplicate</a>(1), Expunge duplicate messages.</p> <h3>doveadm dump</h3>
<p><a href="/docs/linux/man/1-doveadm-dump/">doveadm-dump</a>(1), Dump the content of Dovecot's binary mailbox index/log.</p> <h3>doveadm expunge</h3>
<p><a href="/docs/linux/man/1-doveadm-expunge/">doveadm-expunge</a>(1), Expunge messages matching given search query.</p> <h3>doveadm fetch</h3>
<p><a href="/docs/linux/man/1-doveadm-fetch/">doveadm-fetch</a>(1), Fetch messages matching given search query.</p> <h3>doveadm flags</h3>
<p><a href="/docs/linux/man/1-doveadm-flags/">doveadm-flags</a>(1), Add, remove or replace messages' flags.</p> <h3>doveadm force-resync</h3>
<p><a href="/docs/linux/man/1-doveadm-force-resync/">doveadm-force-resync</a>(1), Repair broken mailboxes, in case Dovecot doesn't automatically do that.</p> <h3>doveadm fs</h3>
<p>doveadm-fs(1), Interact with the abstract mail storage filesystem.</p> <h3>doveadm fts</h3>
<p>doveadm-fts(1), Manipulate the Full Text Search (FTS) index.</p> <h3>doveadm import</h3>
<p><a href="/docs/linux/man/1-doveadm-import/">doveadm-import</a>(1), Import messages matching given search query.</p> <h3>doveadm index</h3>
<p><a href="/docs/linux/man/1-doveadm-index/">doveadm-index</a>(1), Index messages in a given mailbox.</p> <h3>doveadm mail fs</h3>
<p>doveadm-mail-fs(1), Interact with the abstract mail storage filesystem in a user context.</p> <h3>doveadm mailbox</h3>
<p><a href="/docs/linux/man/1-doveadm-mailbox/">doveadm-mailbox</a>(1), Various commands related to handling mailboxes.</p> <h3>doveadm mailbox cryptokey</h3>
<p>doveadm-mailbox-cryptokey(1), Mail crypt plugin management.</p> <h3>doveadm move</h3>
<p><a href="/docs/linux/man/1-doveadm-move/">doveadm-move</a>(1), Move messages matching the given search query into another mailbox.</p> <h3>doveadm purge</h3>
<p><a href="/docs/linux/man/1-doveadm-purge/">doveadm-purge</a>(1), Remove messages with refcount=0 from mdbox files.</p> <h3>doveadm quota</h3>
<p><a href="/docs/linux/man/1-doveadm-quota/">doveadm-quota</a>(1), Initialize/recalculate or show current quota usage.</p> <h3>doveadm rebuild</h3>
<p>doveadm-rebuild(1), Rebuild index metadata from message data.</p> <h3>doveadm save</h3>
<p>doveadm-save(1), Save email to users' mailboxes.</p> <h3>doveadm search</h3>
<p><a href="/docs/linux/man/1-doveadm-search/">doveadm-search</a>(1), Show a list of mailbox GUIDs and message UIDs matching given search query.</p> <h3>doveadm stats</h3>
<p>doveadm-stats(1), Inspect or reset stats.</p> <h3>doveadm sync</h3>
<p>doveadm-sync(1), Dovecot's two-way mailbox synchronization utility.</p> <h2>EXIT STATUS</h2>
<p><b>doveadm</b> will exit with one of the following values:</p>
<p><b>0</b></p> <p>Selected command was executed successful.</p> 

<p><b>64</b></p> <p>Command line usage error.</p> 

<p><b>65</b></p> <p>Data format error or operation is not possible.</p> 

<p><b>67</b></p> <p>User does not exist.</p> 

<p><b>68</b></p> <p>Input file, address or other resource does not exist.</p> 

<p><b>73</b></p> <p>Cannot create output file.</p> 

<p><b>75</b></p> <p>There was some temporary error, check logs.</p> 

<p><b>76</b></p> <p>Protocol error during remote host connection.</p> 

<p><b>77</b></p> <p>Permission error.</p> 

<p><b>78</b></p> <p>Configuration error.</p> 

<p><b>127</b></p> <p>Unknown error.</p> 
 <h2>ENVIRONMENT</h2>
<p><b>USER</b></p> <p>This environment variable is used to determine the <i>user</i> if a command accepts a <i>user</i> but none was specified.</p> 
 <h2>FILES</h2>
<p><i>/etc/dovecot/dovecot.conf</i></p> <p>Dovecot's main configuration file.</p> 

<p><i>/etc/dovecot/conf.d/10-mail.conf</i></p> <p>Mailbox locations and namespaces.</p> 

<p><i>/etc/dovecot/conf.d/90-plugin.conf</i></p> <p>Plugin specific settings.</p> 
 <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm-help/">doveadm-help</a>(1)</p>

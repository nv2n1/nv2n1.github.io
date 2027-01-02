---
title: "fdm.conf(5)"
name: "fdm-conf"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fdm-conf/"
description: "fdm.conf – fdm configuration file"
---

<p><code>fdm.conf</code> – fdm configuration file</p> <h2>DESCRIPTION</h2>
<p>This manual page describes the fdm(1) configuration file. It defines <i>accounts</i> from which to fetch mail, a number of possible <i>actions</i> to take, and <i>rules</i> connecting a regexp with an action. The file is parsed once from top to bottom, so action and account definitions must appear before they are referenced in a rule. Rules are evaluated from first to last and (unless overridden by the <code>continue</code> keyword) evaluation stops at the first match.</p>
<p>The file has the following format:</p>
<p>Empty lines and lines beginning with the ‘#’ character are ignored.</p>
<p>Regexps and strings must be enclosed in double quotes. Special characters in regexps and strings (including passwords) must be escaped. Note that this may mean double-escaping in regexps.</p>
<p>Possible commands are covered in the following sections.</p> <h2>OPTIONS</h2>
<p>Options are configured using the <code>set</code> command. It may be followed by the following options, one per command:</p>
<dl> 
<dt><code>maximum-size</code> <var>size</var></dt> 
<dd>This is used to set the maximum size of a mail. Mails larger than this limit are dropped and, if applicable, not deleted from the server. <p>The size may be specified as a plain number in bytes or with a suffix of ‘<code>K</code>’ for kilobytes, ‘<code>M</code>’ for megabytes or ‘<code>G</code>’ for gigabytes. The default is 32 megabytes and the maximum is one gigabyte.</p> </dd> 
<dt><code>delete-oversized</code></dt> 
<dd>If this option is specified, fdm(1) attempts to delete messages which exceed <code>maximum-size</code>, and continue. If it is not specified, oversize messages are a fatal error and cause fdm(1) to abort. <p>Note that fdm(1) may have a number of messages queued (up to the <code>queue-high</code> setting, doubled for rewrite, per account), so this setting and the <code>queue-high</code> option should be set after consideration of the space available in the temporary folder and the implications should fdm(1) abort due to the space becoming full.</p> </dd> 
<dt><code>queue-high</code> <var>number</var></dt> 
<dd>This sets the maximum number of messages fdm(1) will hold simultaneously. fdm(1) will attempt to process previously queued messages as the next is being fetched. Once this limit is reached, no further messages will be fetched until the number of messages held drops to the <code>queue-low</code> value.</dd> 
<dt><code>queue-low</code> <var>number</var></dt> 
<dd>This is the length to which the message queue must drop before fetching continues after the <code>queue-high</code> limit has been reached.</dd> 
<dt><code>ignore-errors</code></dt> 
<dd>If set, <code>fdm.conf</code> will continue to process mail if a delivery fails rather than aborting.</dd> 
<dt><code>allow-multiple</code></dt> 
<dd>If this option is specified, fdm(1) does not attempt to create a lock file and allows multiple instances to run simultaneously.</dd> 
<dt><code>lock-file</code> <var>path</var></dt> 
<dd>This sets an alternative lock file. The default is ~/.fdm.lock for non-root users and /var/db/fdm.lock for root.</dd> 
<dt><code>lock-timeout</code> <var>time</var></dt> 
<dd>Sets how long <code>fdm.conf</code> will try a lock file before giving up.</dd> 
<dt><code>lock-wait</code></dt> 
<dd>If present, <code>fdm.conf</code> will wait for <code>lock-file</code> for <code>lock-timeout</code> rather than exiting immediately with an error.</dd> 
<dt><code>command-user</code> <var>user</var></dt> 
<dd>This specifies the user used to run <code>exec</code> and <code>pipe</code> actions. By default it is the user who invoked fdm.</dd> 
<dt><code>default-user</code> <var>user</var></dt> 
<dd>This sets the default user to change to before delivering mail, if fdm(1) is running as root and no alternative user is specified as part of the action or rule. This option may be overridden with the <code>-u</code> switch on the command line. A default user must be given if running as root.</dd> 
<dt><code>lookup-order</code> <var>location ...</var></dt> 
<dd>This specifies the order in which to do user lookup from left to right. Possible types are <code>passwd</code> to use the <a href="/docs/linux/man/5-passwd/">passwd</a>(5) file, or <code>courier</code> to use Courier authlib (if support is compiled).</dd> 
<dt><code>lock-types</code> <var>type</var> <var>...</var></dt> 
<dd>This specifies the locks to be used for mbox locking. Possible types are <code>fcntl</code>, <code>flock</code>, and <code>dotlock</code>. The <code>flock</code> and <code>fcntl</code> types are mutually exclusive. The default is <code>flock</code>.</dd> 
<dt><code>proxy</code> <var>url</var></dt> 
<dd>This instructs fdm(1) to proxy all connections through <var>url</var>. HTTP and SOCKS5 proxies are supported at present (URLs of the form http://<var>host</var>[:<var>port</var>] or socks://[<var>user</var>:<var>pass</var>@]host[:<var>port</var>]). No authentication is supported for HTTP.</dd> 
<dt><code>unmatched-mail</code> <code>drop</code> | <code>keep</code></dt> 
<dd>This option controls what fdm(1) does with mail that reaches the end of the ruleset (mail that matches no rules or matches only rules with the <code>continue</code> keyword). <code>drop</code> will cause such mail to be discarded, and <code>keep</code> will attempt to leave the mail on the server. The default is to keep the mail and log a warning that it reached the end of the ruleset.</dd> 
<dt><code>purge-after</code> <var>count</var></dt> 
<dd>The <code>purge-after</code> option makes fdm(1) attempt to purge deleted mail from the server (if supported) after <var>count</var> mails have been retrieved. This is useful on unreliable connections to limit the potential number of mails refetched if the connection drops, but note that it can incur a considerable speed penalty.</dd> 
<dt><code>no-received</code></dt> 
<dd>If this option is present, fdm(1) will not insert a ‘Received’ header into each mail.</dd> 
<dt><code>no-create</code></dt> 
<dd>If this option is set, fdm(1) will not attempt to create maildirs and mboxes or missing elements of their paths.</dd> 
<dt><code>file-umask</code> <code>user</code> | <var>umask</var></dt> 
<dd>This specifies the <a href="/docs/linux/man/2-umask/">umask</a>(2) to use when creating files. <code>user</code> means to use the umask set when fdm(1) is started, or <var>umask</var> may be specified as a three-digit octal number. The default is 077.</dd> 
<dt><code>file-group</code> <code>user</code> | <var>group</var></dt> 
<dd>This option allows the default group ownership of files and directories created by fdm(1) to be specified. <var>group</var> may be a group name string or a numeric gid. If <code>user</code> is used, or this option does not appear in the configuration file, fdm(1) does not attempt to set the group of new files and directories.</dd> 
<dt><code>timeout</code> <var>time</var></dt> 
<dd>This controls the maximum time to wait for a server to send data before closing a connection. The default is 900 seconds.</dd> 
<dt><code>verify-certificates</code></dt> 
<dd>Instructs fdm(1) to verify SSL certificates for all SSL connections.</dd>
</dl> <h2>INCLUDING FILES</h2>
<p>Further configuration files may be including using the <code>include</code> command:</p>
<dl> 
<dt><code>include</code> <var>path</var></dt> <dd style="width: auto;"> </dd>
</dl>
<p>The file to include is searched for first as an absolute path and then relative to the directory containing the main configuration file.</p> <h2>MACROS</h2>
<p>Macros may be defined using the following syntax:</p>
<ul> <li><code>$</code><var>name</var> <code>=</code> <var>string</var></li> <li><code>%</code><var>name</var> <code>=</code> <var>number</var></li>
</ul>
<p>Macros are prefixed with $ to indicate a string value and % to indicate a numeric value. Once defined, a macro may be used in any place a string or number is expected. Macros may be embedded in strings by surrounding their name (after the $ or %) with {}s, like so:</p>
<p>&quot;abc ${mymacro} %{anothermacro} def&quot;</p>
<p>The <code>ifdef</code>, <code>ifndef</code> and <code>endif</code> keywords may be used to conditionally parse a section of the configuration file depending on whether or not the macro given exists or does not exist. <code>ifdef</code> and <code>ifndef</code> blocks may be nested.</p> <h2>SHELL COMMANDS</h2>
<p>The result of a shell command may be used at any point a string or number is expected by wrapping it in $() or %(). If the former is used, the command result is used as a string; if the latter, it is converted to an integer. Shell commands are executed when the configuration file is parsed.</p> <h2>ACCOUNTS</h2>
<p>The <code>account</code> command is used to instruct fdm(1) to fetch mail from an account. The syntax is:</p>
<dl> 
<dt><code>account</code> <var>name</var> [<var>users</var>] [<code>disabled</code>] <var>type</var> [<var>args</var>] [<code>keep</code>]</dt> <dd style="width: auto;"> </dd>
</dl>
<p>The <var>name</var> argument is a string specifying a name for the account. The optional <var>users</var> argument has the following form:</p>
<dl> 
<dt><code>user</code> <var>user</var> | <code>users</code> <code>{</code> <var>user ...</var> <code>}</code></dt> <dd style="width: auto;"> </dd>
</dl>
<p>The first two options specify a user or list of users as which the mail should be delivered when an action is executed. If no users are specified, the default user (set with <code>set</code> <code>default-user</code>) is used. Users specified as part of the account definition may be overridden by similar arguments to action definitions or on match rules. If fdm(1) is run as non-root, it will still execute any actions once for each user, but will be unable to change to that user so the action will be executed multiple times as the current user.</p>
<p>The <code>disabled</code> keyword instructs fdm(1) to ignore this account unless it is explicitly enabled with a <code>-a</code> option on the command line. If the <code>keep</code> keyword is specified, all mail collected from this account is kept (not deleted) even if it matches a <code>drop</code> action.</p>
<p>Supported account types and arguments are:</p>
<dl> 
<dt><code>stdin</code></dt> 
<dd>This account type reads mail from <code>stdin</code>, if it is connected to a pipe. This may be used to deliver mail from sendmail(8), see fdm(1) for details.</dd> 
<dt><code>pop3</code> <code>server</code> <var>host</var> [<code>port</code> <var>port</var>] [<code>user</code> <var>user</var>] [<code>pass</code> <var>pass</var>] [<var>only</var>] [<code>no-apop</code>] [<code>no-uidl</code>] [<code>starttls</code>] [<code>insecure</code>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>pop3s</code> <code>server</code> <var>host</var> [<code>port</code> <var>port</var>] [<var>userpass</var>] [<var>only</var>] [<code>no-apop</code>] [<code>no-verify</code>] [<code>no-uidl</code>] [<code>insecure</code>]</dt> 
<dd>These statements define a POP3 or POP3S account. The <var>userpass</var> element has the following form: <dl> 
<dt>[<code>user</code> <var>user</var>] [<code>pass</code> <var>pass</var>]</dt> <dd style="width: auto;"> </dd> </dl> <p>The <var>host</var>, <var>user</var> and <var>pass</var> arguments must be strings. If the user or pass is not provided, fdm(1) attempts to look it up in the ~/.netrc file (see <a href="/docs/linux/man/1-ftp/">ftp</a>(1) for details of the file format). The port option may be either a string which will be looked up in the <a href="/docs/linux/man/5-services/">services</a>(5) database, or a number. If it is omitted, the default port (110 for POP3, 995 for POP3S) is used.</p> <p>The <var>only</var> option takes the form:</p> <dl> 
<dt>[<code>new-only</code> | <code>old-only</code>] <code>cache</code> <var>path</var></dt> <dd style="width: auto;"> </dd> </dl> <p><code>new-only</code> fetches only mail not previously fetched, and <code>old-only</code> is the inverse: it fetches only mail that has been fetched before. The cache file is used to save the state of the POP3 mailbox. The <code>no-apop</code> flag forces fdm(1) not to use the POP3 APOP command for authentication, and the <code>no-verify</code> keyword instructs fdm(1) to skip SSL certificate validation for this account. The <code>no-uidl</code> keyword makes fdm(1) not use the UIDL command to retrieve mails. This is mainly useful for broken POP3 servers.</p> <p><code>starttls</code> attempts to use <i>STARTTLS</i> after connection.</p> <p><code>insecure</code> allows the use of insecure protocols, which currently includes SSLv2, SSLv3 and TLS1.0.</p> </dd> 
<dt><code>pop3</code> <code>pipe</code> <var>command</var> [<var>userpass</var>] [<var>only</var>] [<code>no-apop</code>]</dt> 
<dd>This account type uses the POP3 protocol piped through <var>command</var>, such as <a href="/docs/linux/man/1-ssh/">ssh</a>(1). If the command produces any output to <code>stderr</code>, it is logged. For POP3 over a pipe, providing a user and password is not optional and it may not be read from ~/.netrc.</dd> 
<dt><code>imap</code> <code>server</code> <var>host</var> [<code>port</code> <var>port</var>] [<var>userpass</var>] [<code>folder</code> <var>name</var>] [<var>only</var>] [<code>no-cram-md5</code>] [<code>no-plain</code>] [<code>no-login</code>] [<code>starttls</code>] [<code>insecure</code>] [<code>oauthbearer</code>] [<code>xoauth2</code>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>imap</code> <code>server</code> <var>host</var> [<code>port</code> <var>port</var>] [<var>userpass</var>] [<code>folders</code>] <code>{</code> <var>name ...</var> <code>}</code> [<var>only</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>imaps</code> <code>server</code> <var>host</var> [<code>port</code> <var>port</var>] [<var>userpass</var>] [<var>folders</var>] [<var>only</var>] [<code>no-verify</code>] [<code>no-cram-md5</code>] [<code>no-plain</code>] [<code>no-login</code>] [<code>insecure</code>] [<code>oauthbearer</code>] [<code>xoauth2</code>]</dt> 
<dd>These define an IMAP or IMAPS account. The parameters are as for a POP3 or POP3S account, aside from the additional <var>folders</var> option which sets the name of the folder or folders to use (the default is to fetch from the inbox). This has the form: <dl> 
<dt><code>folder</code> <var>name</var> | <code>folders</code> <code>{</code> <var>name</var> <var>...</var> <code>}</code></dt> <dd style="width: auto;"> </dd> </dl> <p>The default ports used are 143 for IMAP and 993 for IMAPS. For IMAP, the <var>only</var> item consists only of one of the keywords <code>new-only</code> or <code>old-only</code> - a cache file is not required.</p> <p>Options <code>no-cram-md5</code>, <code>no-plain</code> and <code>no-login</code> disable the given authentication method. The default is to use CRAM-MD5 if it is available, then PLAIN, and LOGIN otherwise.</p> <p><code>starttls</code> attempts to use <i>STARTTLS</i> after connection.</p> <p><code>insecure</code> allows the use of insecure protocols, which currently includes SSLv2, SSLv3 and TLS1.0.</p> <p><code>oauthbearer</code> attempts to use OAuth 2.0 bearer token as authentication method.</p> </dd> 
<dt><code>imap</code> <code>pipe</code> <var>command</var> [<var>userpass</var>] [<var>folders</var>] [<var>only</var>]</dt> 
<dd>As with <code>pop3</code> <code>pipe</code>, this account type uses the IMAP protocol piped through <var>command</var>. If the optional IMAP <var>user</var> and <var>pass</var> are supplied, they will be used if necessary, but if one is provided, both must be – using ~/.netrc is not permitted. <p>Mail fetched using the IMAP protocol is tagged with a folder tag containing the source folder name.</p> </dd> 
<dt><code>maildir</code> <var>path</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>maildirs</code> <code>{</code> <var>path ...</var> <code>}</code></dt> 
<dd>These account types instruct fdm(1) to fetch mail from the maildir or maildirs specified. This allows fdm(1) to be used to filter mail, fetching from a maildir and deleting (dropping) unwanted mail, or delivering mail to another maildir or to an mbox. <p>Mail fetched from a maildir is tagged with a maildir tag containing the basename of the mail file.</p> </dd> 
<dt><code>mbox</code> <var>path</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>mboxes</code> <code>{</code> <var>path ...</var> <code>}</code></dt> 
<dd>These are similar to <code>maildir</code> and <code>maildirs</code>, but cause fdm(1) to fetch mail from an mbox or set of mboxes. <p>Mail fetched from a mbox is tagged with a mbox tag containing the basename of the mbox file.</p> </dd> 
<dt><code>nntp</code> <code>server</code> <var>host</var> [<code>port</code> <var>port</var>] [<var>userpass</var>] <code>group</code> <var>group</var> <code>cache</code> <var>cache</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>nntp</code> <code>server</code> <var>host</var> [<code>port</code> <var>port</var>] [<var>userpass</var>] <code>groups</code> <code>{</code> <var>group ...</var> <code>}</code> <code>cache</code> <var>cache</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>nntps</code> <code>server</code> <var>host</var> [<code>port</code> <var>port</var>] [<var>userpass</var>] <code>group</code> <var>group</var> <code>cache</code> <var>cache</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>nntps</code> <code>server</code> <var>host</var> [<code>port</code> <var>port</var>] [<var>userpass</var>] <code>groups</code> <code>{</code> <var>group ...</var> <code>}</code> <code>cache</code> <var>cache</var></dt> 
<dd>An NNTP account. Articles are fetched from the specified group or groups and delivered. The index and message-id of the last article fetched in each group is saved in the specified cache file. When fdm(1) is run again, fetching begins at the cached article. Note that the <code>keep</code> option is completely ignored for NNTP accounts – all mail is kept, and the cache is always updated.</dd>
</dl> <h2>TAGGING</h2>
<p>As mail is processed by fdm(1), it is tagged with a number of name/value pairs. Some tags are added automatically, and mail may also be tagged explicitly by the user using the <code>tag</code> action. Tags may be inserted in most strings in a similar manner to macros, except tags are processed at runtime rather than as the configuration file is parsed. A tag's value is inserted by wrapping its name in %[], for example:</p>
<dl> 
<dt>abc%[account]def</dt> <dd style="width: auto;"> </dd> 
<dt>%[hour]:%[minute]:%[second]</dt> <dd style="width: auto;"> </dd>
</dl>
<p>The default tags also have a single-letter shorthand. Including a nonexistent tag in a string is equivalent to including a tag with an empty value, so &quot;abc%[nonexistent]def&quot; will be translated to &quot;abcdef&quot;.</p>
<p>The automatically added tags are:</p>
 <dl> 
<dt>account (%a)</dt> 
<dd>The name of the account from which the mail was fetched.</dd> 
<dt>home (%h)</dt> 
<dd>The delivery user's home directory.</dd> 
<dt>uid (%n)</dt> 
<dd>The delivery user's uid.</dd> 
<dt>action (%t)</dt> 
<dd>The name of the last action executed for this mail.</dd> 
<dt>user (%u)</dt> 
<dd>The delivery user's username.</dd> 
<dt>hour (%H)</dt> 
<dd>The current hour (00–23).</dd> 
<dt>minute (%M)</dt> 
<dd>The current minute (00–59).</dd> 
<dt>second (%S)</dt> 
<dd>The current second (00–59).</dd> 
<dt>day (%d)</dt> 
<dd>The current day of the month (01–31).</dd> 
<dt>month (%m)</dt> 
<dd>The current month (01–12).</dd> 
<dt>year (%y)</dt> 
<dd>The current year.</dd> 
<dt>year2</dt> 
<dd>The current year as two digits.</dd> 
<dt>dayofweek (%W)</dt> 
<dd>The current day of the week (0–6, Sunday is 0).</dd> 
<dt>dayofyear (%Y)</dt> 
<dd>The current day of the year (001–366).</dd> 
<dt>quarter (%Q)</dt> 
<dd>The current quarter (1–4).</dd> 
<dt>rfc822date</dt> 
<dd>The current date in RFC822 format.</dd> 
<dt>mail_hour</dt> 
<dd>The hour from the mail's date header, if it exists and is valid, otherwise the current time.</dd> 
<dt>mail_minute</dt> 
<dd>The minute from the mail's date header.</dd> 
<dt>mail_second</dt> 
<dd>The second from the mail's date header.</dd> 
<dt>mail_day</dt> 
<dd>The day from the mail's date header.</dd> 
<dt>mail_month</dt> 
<dd>The month from the mail's date header.</dd> 
<dt>mail_year</dt> 
<dd>The year from the mail's date header.</dd> 
<dt>mail_year2</dt> 
<dd>The same as two digits.</dd> 
<dt>mail_dayofweek</dt> 
<dd>The day of the week from the mail's date header.</dd> 
<dt>mail_dayofyear</dt> 
<dd>The day of the year from the mail's date header.</dd> 
<dt>mail_quarter</dt> 
<dd>The quarter (1–4) from the mail's date header.</dd> 
<dt>mail_rfc822date</dt> 
<dd>The mail's date in RFC822 format.</dd> 
<dt>lines</dt> 
<dd>The total number of lines in the message.</dd> 
<dt>body_lines</dt> 
<dd>The number of lines in the body.</dd> 
<dt>header_lines</dt> 
<dd>The number of lines in the header.</dd> 
<dt>message_id</dt> 
<dd>The message id from the mail's header (if present).</dd> 
<dt>hostname</dt> 
<dd>The local hostname.</dd>
</dl> <p>In addition, the shorthand %% is replaced with a literal %, and %0 to %9 are replaced with the result of any bracket expressions in the last regexp.</p> <h2>CACHES</h2>
<p>fdm(1) can maintain a cache file with a set of user-defined strings. In order to use caches, fdm(1) must have been compiled with them enabled. Caches are declared with the <code>cache</code> keyword:</p>
<dl> 
<dt><code>cache</code> <var>path</var> [<code>expire</code> <var>age</var>]</dt> <dd style="width: auto;"> </dd>
</dl>
<p>The <var>path</var> is the location of the cache file. If the <code>expire</code> keyword is specified, items in the cache are removed after they reach the age specified. <var>age</var> may be given unadorned in seconds, or followed by one of the modifiers: <i>seconds</i>, <i>hours</i>, <i>minutes</i>, <i>days</i>, <i>months</i> or <i>years</i>.</p>
<p>Caches must be declared before they are used. Items are added to caches using the <code>add-to-cache</code> action, removed using the <code>remove-from-cache</code> action, and searched for using the <code>in-cache</code> condition; see below for information on these.</p> <h2>ACTIONS</h2>
<p>The <code>action</code> command is used to define actions. These may be specified by name in rules (see below) to perform some action on a mail. The syntax is:</p>
<dl> 
<dt><code>action</code> <var>name</var> [<var>users</var>] <var>action</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>action</code> <var>name</var> [<var>users</var>] <code>{</code> <var>action ...</var> <code>}</code></dt> <dd style="width: auto;"> </dd>
</dl>
<p>The <var>name</var> is a string defining a name for the action. The <var>users</var> argument has the same form as for an account definition. An action's user setting may be overridden in the matching rule.</p>
<p>The possible values for <var>action</var> are listed below. If multiple actions are specified they are executed once in the order specified, for each user.</p>
<dl> 
<dt><code>drop</code></dt> 
<dd>Discard the mail.</dd> 
<dt><code>keep</code></dt> 
<dd>Keep the mail, do not remove it from the account.</dd> 
<dt><code>tag</code> <var>string</var> [<code>value</code> <var>value</var>]</dt> 
<dd>This tags mail with <var>string</var>, and optionally <var>value</var>, which may be matched using the <code>tagged</code> or <code>string</code> conditions.</dd> 
<dt><code>maildir</code> <var>path</var></dt> 
<dd>Save the mail to the maildir specified by <var>path</var>. If the maildir or any part of its path does not exist, it is created, unless the <code>no-create</code> option is set. <p>Mail delivered to a maildir is tagged with a mail_file tag containing the full path of the mail file.</p> </dd> 
<dt><code>mbox</code> <var>path</var> [<code>compress</code>]</dt> 
<dd>Append the mail to the mbox at <var>path</var>. If <code>compress</code> is specified, fdm(1) will add ‘.gz’ to <var>path</var> and attempt to write mail using <a href="/docs/linux/man/1-gzip/">gzip</a>(1) compression. If the mbox or any part of its path does not exist, it is created, unless the <code>no-create</code> option is set. <p>Mail delivered to an mbox is tagged with a mbox_file tag containing the path of the mbox.</p> </dd> 
<dt><code>exec</code> <var>command</var></dt> 
<dd>Execute <var>command</var>.</dd> 
<dt><code>pipe</code> <var>command</var></dt> 
<dd>Pipe the mail to <var>command</var>. <code>exec</code> and <code>pipe</code> commands are run as the command user.</dd> 
<dt><code>write</code> <var>path</var></dt> 
<dd>Write the mail to <var>path</var>.</dd> 
<dt><code>append</code> <var>path</var></dt> 
<dd>Append the mail to <var>path</var>.</dd> 
<dt><code>smtp</code> <code>server</code> <var>host</var> [<code>port</code> <var>port</var>] [<code>from</code> <var>from</var>] [<code>to</code> <var>to</var>]</dt> 
<dd>Connect to an SMTP server and attempt to deliver the mail to it. If <var>from</var> or <var>to</var> is specified, they are passed to the server in the MAIL FROM or RCPT TO commands. If not, the current user and host names are used.</dd> 
<dt><code>lmtp</code> <code>server</code> <var>path</var> | <var>host</var> [<code>port</code> <var>port</var>] [<code>from</code> <var>from</var>] [<code>to</code> <var>to</var>]</dt> 
<dd>Connect to an LMTP server and attempt to store the mail there. If a UNIX socket is to be used, <var>path</var> must be the absolute pathname. <p><var>port</var> defaults to 24. If <var>from</var> or <var>to</var> is specified, they are passed to the server in the MAIL FROM or RCPT TO commands. If not, the current user and host names are used.</p> </dd> 
<dt><code>rewrite</code> <var>command</var></dt> 
<dd>Pipe the entire mail through <var>command</var> to generate a new mail and use that mail for any following actions or rules. An example of the <code>rewrite</code> action is: <pre>action &quot;cat&quot; pipe &quot;cat&quot;
action &quot;rewrite&quot; rewrite &quot;sed 's/bob/fred/g'&quot;
# this rule will rewrite the message
match all action &quot;rewrite&quot; continue
# this rule will cat the rewritten message
match all action &quot;cat&quot;</pre> </dd> 
<dt><code>add-header</code> <var>name</var> <code>value</code> <var>value</var></dt> 
<dd>Add a header <var>name</var> with contents <var>value</var>.</dd> 
<dt><code>remove-header</code> <var>name</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>remove-headers</code> <code>{</code> <var>name ...</var> <code>}</code></dt> 
<dd>Remove all occurrences of headers matching the <a href="/docs/linux/man/3-fnmatch/">fnmatch</a>(3) pattern <var>name</var>.</dd> 
<dt><code>stdout</code></dt> 
<dd>Write the mail to <code>stdout</code>.</dd> 
<dt><code>add-to-cache</code> <var>path</var> <code>key</code> <var>key</var></dt> 
<dd>This action adds the string <var>key</var> to the cache specified by <var>path</var>. If <var>key</var> already exists in the cache, it is replaced.</dd> 
<dt><code>remove-from-cache</code> <var>path</var> <code>key</code> <var>key</var></dt> 
<dd>Remove the string <var>key</var> from the cache <var>path</var>, if a matching key is present.</dd> 
<dt><code>action</code> <var>name</var></dt> 
<dd>This invokes another named action. A maximum of five actions may be called in a sequence.</dd>
</dl> <h2>RULES</h2>
<p>Rules are specified using the <code>match</code> keyword. It has the following basic form:</p>
<dl> 
<dt><code>match</code> <var>condition</var> [<code>and</code> | <code>or</code> <var>condition ...</var>] [<var>users</var>] <var>actions</var> [<code>continue</code>]</dt> <dd style="width: auto;"> </dd>
</dl>
<p>The <var>condition</var> argument may be one of:</p>
<dl> 
<dt><code>all</code></dt> 
<dd>Matches all mail.</dd> 
<dt><code>matched</code></dt> 
<dd>Matches only mail that has matched a previous rule and been passed on with <code>continue</code>.</dd> 
<dt><code>unmatched</code></dt> 
<dd>The opposite of <code>matched</code>: matches only mails which have matched no previous rules.</dd> 
<dt><code>account</code> <var>name</var> | <code>accounts</code> <code>{</code> <var>name ...</var> <code>}</code></dt> 
<dd>Matches only mail fetched from the named account or accounts. The account names may include shell glob wildcards to match multiple accounts, as with the <code>-a</code> and <code>-x</code> command line options.</dd> 
<dt><code>tagged</code> <var>string</var></dt> 
<dd>Matches mails tagged with <var>string</var>.</dd> 
<dt>[<code>case</code>] <var>regexp</var> [<code>in</code> <code>headers</code> | <code>in body</code>]</dt> 
<dd>Specifies a regexp against which each mail should be matched. The regexp matches may be restricted to either the headers or body of the message by specifying either <code>in headers</code> or <code>in body</code>. The <code>case</code> keyword forces the regexp to be matched case-sensitively: the default is case-insensitive matching.</dd> 
<dt><code>exec</code> <var>command</var> [<code>user</code> <var>user</var>] <code>returns</code> (<var>return code</var>, <var>stdout regexp</var>)</dt> <dd style="width: auto;"> </dd> 
<dt><code>pipe</code> <var>command</var> [<code>user</code> <var>user</var>] <code>returns</code> (<var>return code</var>, [<code>case</code>] <var>stdout regexp</var>)</dt> 
<dd>These two conditions execute a <var>command</var> and test its return value and output. The <var>return code</var> argument is the numeric return code expected and <var>stdout regexp</var> is a regexp to be tested against the output of the command to <code>stdout</code>. Either of these two arguments may be omitted: if both are specified, both must match for the condition to be true. The <code>pipe</code> version will pipe the mail to the command's <code>stdin</code> when executing it. If a user is specified, fdm(1) will change to that user before executing the command, otherwise the current user (or root if started as root) is used.</dd> 
<dt><code>size</code> <code>&lt;</code> <var>number</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>size</code> <code>&gt;</code> <var>number</var></dt> 
<dd>Compare the mail size with <var>number</var>.</dd> 
<dt><code>string</code> <var>string</var> <code>to</code> [<code>case</code>] <var>regexp</var></dt> 
<dd>Match <var>string</var> against <var>regexp</var>.</dd> 
<dt><code>age</code> <code>&lt;</code> <var>time</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>age</code> <code>&gt;</code> <var>time</var></dt> 
<dd>The <code>age</code> condition examines the mail's date header to determine its age, and matches if the mail is older (&gt;) or newer (&lt;) than the time specified. The time may be given as a simple number in seconds, or followed by the word <i>seconds</i>, <i>hours</i>, <i>minutes</i>, <i>days</i>, <i>months</i> or <i>years</i> to specify a time in different units.</dd> 
<dt><code>in-cache</code> <var>path</var> <code>key</code> <var>key</var></dt> 
<dd>This condition evaluates to true if the string <var>key</var> is in the cache at <var>path</var>.</dd> 
<dt><code>attachment</code> <code>count</code> <code>&lt;</code> <var>number</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>attachment</code> <code>count</code> <code>&gt;</code> <var>number</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>attachment</code> <code>count</code> <code>==</code> <var>number</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>attachment</code> <code>count</code> <code>!=</code> <var>number</var></dt> 
<dd>These conditions match if the mail possesses a number of attachments less than, greater than, equal to or not equal to <var>number</var>.</dd> 
<dt><code>attachment</code> <code>total-size</code> <code>&lt;</code> <var>size</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>attachment</code> <code>total-size</code> <code>&gt;</code> <var>size</var></dt> 
<dd>Matches if the total size of all attachments is smaller or larger than <var>size</var>.</dd> 
<dt><code>attachment</code> <code>any-size</code> <code>&lt;</code> <var>size</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>attachment</code> <code>any-size</code> <code>&gt;</code> <var>size</var></dt> 
<dd>Compare each individual attachment on a mail to <var>size</var> and match if any of them are smaller or larger.</dd> 
<dt><code>attachment</code> <code>any-type</code> <var>string</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>attachment</code> <code>any-name</code> <var>string</var></dt> 
<dd>Match true if any of a mail's attachments possesses a MIME type or filename that matches <var>string</var>. <a href="/docs/linux/man/3-fnmatch/">fnmatch</a>(3) wildcards may be used.</dd>
</dl>
<p>Multiple conditions may be chained together using the <code>and</code> or <code>or</code> keywords. The conditions are tested from left to right. Any condition may be prefixed by the <code>not</code> keyword to invert it.</p>
<p>The optional <var>users</var> argument to the first form has the same syntax as for an <code>action</code> definition. A rule's user list overrides any users given as part of the actions.</p>
<p>The <var>actions</var> list specifies the actions to perform when the rule matches a mail. It is either of a similar form:</p>
<dl> 
<dt><code>action</code> <var>name</var> | <code>actions</code> <code>{</code> <var>name ...</var> <code>}</code></dt> <dd style="width: auto;"> </dd>
</dl>
<p>Or may specify a number of actions inline (lambda actions):</p>
<dl> 
<dt><code>action</code> <var>action</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>action</code> <code>{</code> <var>action ...</var> <code>}</code></dt> <dd style="width: auto;"> </dd>
</dl>
<p>In the latter case, <var>action</var> follows the same form as described in the ACTIONS section. The actions are performed from first to last in the order they are specified in the rule definition.</p>
<p>If the <code>continue</code> keyword is present, evaluation will not stop if this rule is matched. Instead, fdm(1) will continue to match further rules after performing any actions for this rule.</p> <h2>NESTED RULES</h2>
<p>Rules may be nested by specifying further rules in braces:</p>
<dl> 
<dt><code>match</code> <var>condition</var> [<code>and</code> | <code>or</code> <var>condition ...</var>] <code>{</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>match</code> <var>...</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>}</code></dt> <dd style="width: auto;"> </dd>
</dl>
<p>The inner rules will not be evaluated unless the outer one matches. Rules may be multiply nested. Note that the outer rule does not count as a match for the purposes of the <code>matched</code> and <code>unmatched</code> conditions.</p> <h2>FILES</h2>
<dl> 
<dt>~/.fdm.conf</dt> 
<dd>default <code>fdm.conf</code> configuration file</dd> 
<dt>/etc/fdm.conf</dt> 
<dd>default system-wide configuration file</dd> 
<dt>~/.fdm.lock</dt> 
<dd>default lock file</dd> 
<dt>/var/db/fdm.lock</dt> 
<dd>lock file for root user</dd>
</dl> <h2>SEE ALSO</h2>
<p>fdm(1), <a href="/docs/linux/man/7-re_format/">re_format</a>(7)</p> <h2>AUTHORS</h2>
<p>Nicholas Marriott &lt;<a href="mailto:nicholas.marriott@gmail.com">nicholas.marriott@gmail.com</a>&gt;</p>

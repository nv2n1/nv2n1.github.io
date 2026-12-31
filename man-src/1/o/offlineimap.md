---

title: "offlineimap(1)"
name: "offlineimap"
section: "1"
letter: "o"
url: "/docs/linux/man/1-offlineimap/"
description: "offlineimap – Synchronize mailboxes and Maildirs both ways or one either way."
---

<p>offlineimap – Synchronize mailboxes and Maildirs both ways or one either way.</p> <h2>SYNOPSIS</h2>
<pre><code>offlineimap (options)</code></pre><h2>DESCRIPTION</h2>
<p>Synchronize the accounts configured in the configuration file via IMAP. Each account has two sides. One of the side must be an IMAP server. The other side can either be a Maildir or another IMAP server.</p>
<p>Works with Python 3.</p> <h2>OPTIONS</h2>
<p>-h, --help</p>
<p>Display summary of options.</p>
<p>--version</p>
<p>Output version.</p>
<p>-V</p>
<p>Output offlineimap version and additional imaplib2 information.</p>
<p>--dry-run</p>
<p>Run in dry run mode.</p><p>Do not actually modify any store but check and print what synchronization actions would be taken if a sync would be performed. It will not precisely give the exact information what will happen. If e.g. we need to create a folder, it merely outputs <i>Would create folder X</i>, but not how many and which mails it would transfer.</p> <p>--info</p>
<p>Output information on the configured email repositories.</p><p>Useful for debugging and bug reporting. Use in conjunction with the ‘-a’ option to limit the output to a single account. This mode will prevent any actual sync to occur and exits after it output the debug information.</p> <p>-1</p>
<p>Limit multithreading operations and run solely a single-thread sync.</p><p>This effectively sets the <i>maxsyncaccounts</i> and all <i>maxconnections</i> configuration file variables to <i>1</i> (the number).</p> <p>-P &lt;directory&gt;</p>
<p>Set OfflineIMAP into profile mode.</p><p>The program will create DIR (it must not already exist). As it runs, Python profiling information about each thread is logged into profiledir. Please note: This option is present for debugging and optimization only, and should NOT be used unless you have a specific reason to do so. It will significantly decrease program performance, may reduce reliability, and can generate huge amounts of data. This option implies the ‘-1’ option.</p> <p>-a &lt;account1[,account2[,...]]&gt;</p>
<p>Overrides the accounts section in the config file.</p><p>Allows one to specify a particular account or set of accounts to sync without having to edit the config file.</p> <p>-c &lt;path/to/configuration_file&gt;</p>
<p>Specifies a configuration file to use.</p>
<p>-d &lt;type1[,type2[,...]]&gt;</p>
<p>Enables debugging for OfflineIMAP.</p><p>This is useful if you are to track down a malfunction or figure out what is going on under the hood. This option requires one or more debugtypes, separated by commas. These define what exactly will be debugged, and so far include options: &quot;imap&quot;, &quot;thread&quot;, &quot;maildir&quot; or &quot;ALL&quot;. The imap option will enable IMAP protocol stream and parsing debugging. Note that the output may contain passwords, so take care to remove that from the debugging output before sending it to anyone else. The maildir option will enable debugging for certain Maildir operations. The use of any debug option (unless &quot;thread&quot; is included), implies the single-thread option ‘-1’.</p> <p>-l &lt;path/to/file.log&gt;</p>
<p>Send logs to &lt;file.log&gt;.</p>
<p>-s</p>
<p>Send logs to syslog.</p>
<p>-f &lt;folder1[,folder1[,...]]&gt;</p>
<p>Only sync the specified folders.</p><p>The folder names are the untranslated foldernames of the remote repository. This command-line option overrides any <i>folderfilter</i> and <i>folderincludes</i> options in the configuration file.</p> <p>-k &lt;[section:]option=value</p>
<p>Override any configuration file option.</p><p>If &quot;section&quot; is omitted, it defaults to &quot;general&quot;. Any underscores in the section name are replaced with spaces: for instance, to override option &quot;autorefresh&quot; in the &quot;[Account Personal]&quot; section in the config file one would use ‘-k Account_Personal:autorefresh=30’. Repeat this option as much as necessary to redefine multiple options.</p> <p>-o</p>
<p>Run only once.</p><p>Ignore any autorefresh setting in the configuration file.</p> <p>-q</p>
<p>Run only quick synchronizations.</p><p>Ignore any flag updates on IMAP servers. If a flag on the remote IMAP changes, and we have the message locally, it will be left untouched in a quick run. This option is ignored if maxage is set.</p> <p>-u &lt;UI&gt;</p>
<p>Specifies an alternative user interface to use.</p><p>This overrides the default specified in the configuration file. The UI specified with ‘-u’ will be forced to be used, even if checks determine that it is not usable. Possible interface choices are: quiet, basic, syslog, ttyui, blinkenlights, machineui.</p> <p>--delete-folder</p>
<p>Delete a folder on the remote repository.</p><p>Only one account must be specified/configured for this feature to work or you must provide one account with -a. The folder name must be provided with the remote separators (likely <i>/</i>) in UTF-8 if utf8foldernames is enabled or in IMAP otherwise. E.g.: &quot;Remote/folder/name&quot;.</p> <p>--migrate-fmd5-using-nametrans</p>
<p>Migrate FMD5 hashes from versions prior to 6.3.5.</p><p>The way that FMD5 hashes are calculated was changed in version 6.3.5 (now using the nametrans folder name) introducing a regression which may lead to re-uploading all messages. Try and fix the above regression by calculating the correct FMD5 values and renaming the corresponding messages.</p> 
<p><br/>
<b>Caution</b></p><p>Since the FMD5 part of the filename changes, this may lead to UID conflicts. Ensure to dispose a proper backup of both the cache and the Maildir before running this fix as well as verify the results using the ‘--dry-run’ flag first.</p>
 <p>--mbnames-prune</p>
<p>Remove dangling entries for removed accounts or if mbnames is not enabled/used anymore.</p><p>Internally, offlineimap build intermediate mbnames files. They are added automatically when mbnames is enabled. However, disabling accounts so they are not synced anymore does not necessarily means they should be removed from the file built by mbnames. It is required to start offlineimap with this CLI option each time accounts are removed. When run, any account not in the <i>accounts</i> configuration option are removed in the mbnames file.</p>
<p>It is possible to manually remove intermediate files in <i>&lt;metadata&gt;/mbnames/</i>.</p>
<p>Notice this option honors --dry-run.</p> <h2>SYNCHRONIZATION PERFORMANCE</h2>
<p>By default, we use fairly conservative settings that are safe for syncing but that might not be the best performing one. Once you got everything set up and running, you might want to look into speeding up your synchronization. Here are a couple of hints and tips on how to achieve this.</p>

<p>1.Synchronize more than one account.</p><p>By default we only use one connection to an IMAP server. Using 2 or even 3 speeds things up considerably in most cases. In order to synchronize more than one account concurrently, consider starting one instance of offlineimap per account.</p>

<p><br/>
<b>Warning</b>
<br/>
enabling the <i>maxsyncaccounts</i> and <i>maxconnections</i> options is deprecated since it’s known to have race conditions.</p> 
<p>2.Use folderfilters.</p><p>The quickest sync is a sync that can ignore some folders. I sort my inbox into monthly folders, and ignore every folder that is more than 2-3 months old, this lets me only inspect a fraction of my Mails on every sync. If you haven’t done this yet, do it :). See the <i>folderfilter</i> section in <i>offlineimap.conf</i>.</p> 
<p>3.The sqlite cache.</p><p>OfflineImap caches the state of the synchronisation to e.g. be able to determine if a mail has been added or deleted on either side.</p>
<p>The historical status cache was a plain text file that was writing out the complete file for each single new message (or even changed flag) to a temporary file. If there was plenty of files in a folder this was bound to make things slow. The latest status cache is sqlite. This saves plenty of disk activity.</p>
<p>The historical plain status cache is not supported anymore but migrating from a very old installation using the plain text cache is still supported. In this case, you may want to delete the old cache directory in <i>&lt;metadata&gt;/Account-&lt;account&gt;/LocalStatus</i> manually (the sqlite cache stands in the <i>LocalStatus-sqlite</i> folder). First, make sure you have run the new version of offlineimap for all your accounts so that the status cache was migrated.</p> 
<p>4.Use quick sync.</p><p>A regular sync will request all flags and all UIDs of all mails in each folder which takes quite some time. A quick sync only compares the number of messages in a folder on the IMAP side (it will detect flag changes on the Maildir side of things though). A quick sync on my smallish account will take 7 seconds rather than 40 seconds. E.g. run a cron script that does a regular sync once a day, and does quick syncs ‘-q’ only synchronizing the ‘-f INBOX’ in between.</p> 
<p>5.Turn off fsync.</p><p>In the <i>[general]</i> section you can set fsync to <i>True</i> or <i>False</i>. If you want to play 110% safe and wait for all operations to hit the disk before continuing, you can set this to True. If you set it to False, you lose some of that safety, trading it for speed.</p> <h2>SECURITY AND SSL</h2>
<p>By default, OfflineIMAP will connect using any method that <i>openssl</i> supports, that is SSLv2, SSLv3, or TLSv1.</p>
<p>Do note that SSLv2 is notoriously insecure and deprecated. Unfortunately, python2 does not offer easy ways to disable SSLv2. It is recommended you test your setup and make sure that the mail server does not use an SSLv2 connection. Use e.g. &quot;openssl s_client -host mail.server -port 443&quot; to find out the connection that is used by default.</p>

<p>•Certificate checking</p><p>Unfortunately, by default we will not verify the certificate of an IMAP TLS/SSL server we connect to, so connecting by SSL is no guarantee against man-in-the-middle attacks. While verifying a server certificate checking the fingerprint is recommended. There is currently only one safe way to ensure that you connect to the correct server in an encrypted manner: you can specify a <i>sslcacertfile</i> setting in your repository section of offlineimap.conf pointing to a file that contains (among others) a CA Certificate in PEM format which validating your server certificate. In this case, we will check that:</p>

<p>1.The server SSL certificate is validated by the CA Certificate.</p>

<p>2.The server host name matches the SSL certificate.</p>

<p>3.The server certificate is not past its expiration date.</p> <p>The FAQ has an entry on how to create your own certificate and CA certificate.</p>

<p>•StartTLS</p><p>If you have not configured your account to connect via SSL anyway, OfflineImap will still attempt to set up an SSL connection via the STARTTLS function, in case the imap server supports it.</p>
<p>There is no certificate or fingerprint checking involved at all, when using STARTTLS (the underlying imaplib library does not support this yet). This means that you will be protected against passively listening eavesdroppers and they will not be able to see your password or email contents. However, this will not protect you from active attacks, such as Man-In-The-Middle attacks which cause you to connect to the wrong server and pretend to be your mail server.</p>
<p><b>DO NOT RELY ON STARTTLS AS A SAFE CONNECTION GUARANTEEING THE AUTHENTICITY OF YOUR IMAP SERVER!</b></p> 
<p>•allow_nonstandard_capabilities</p><p>Some non-standard IMAP servers do not send a CAPABILITY response after completing the STARTTLS handshake, as required by RFC 2595. By default, OfflineIMAP aborts with an error in this situation to avoid silently proceeding over a potentially broken encrypted channel.</p>
<p>Setting allow_nonstandard_capabilities = yes in the repository section enables a best-effort fallback: OfflineIMAP reuses the capabilities advertised before STARTTLS, removing LOGINDISABLED, so that authentication can continue over the (assumed) encrypted connection.</p>
<p><b>WARNING: only enable this option when you have verified that TLS is actually established correctly.</b> If the server is not performing STARTTLS properly, enabling this option could cause credentials to be transmitted in plain text.</p>
<p>Default: no.</p> <h2>UNIX SIGNALS</h2>
<p>OfflineImap listens to the unix signals SIGUSR1, SIGUSR2, SIGTERM, SIGINT, SIGHUP, SIGQUIT.</p>

<p>•If sent a SIGUSR1 it will abort any current (or next future) sleep of all accounts that are configured to <i>autorefresh</i>. In effect, this will trigger a full sync of all accounts to be performed as soon as possible.</p>

<p>•If sent a SIGUSR2 or SIGABRT, it will stop <i>autorefresh</i> mode for all accounts. That is, accounts will abort any current sleep and will exit after a currently running synchronization has finished. This signal can be used to gracefully exit out of a running offlineimap &quot;daemon&quot;.</p>

<p>•SIGTERM, SIGINT, SIGHUP are all treated to gracefully terminate as soon as possible. This means it will finish syncing the current folder in each account, close keep alive connections, remove locks on the accounts and exit.</p><p>It may take up to 10 seconds, if autorefresh option is used.</p>
<p>More than one SIGTERM will behave like SIGQUIT.</p> 
<p>•If sent SIGQUIT, dumps stack traces for all threads and tries to dump process core.</p> <h2>KNOWN ISSUES</h2>
<p>•Deletions.</p><p>While in usual run the deletions are propagated. To prevent from data loss, removing a folder makes offlineimap re-sync the folder. However, propagating the removal of the whole content of a folder can happen in the two following cases:</p>

<p>•The whole content of a folder is deleted but the folder directory still exists.</p>

<p>•The parent directory of the folder was deleted.</p> 
<p>•SSL3 write pending.</p><p>Users enabling SSL may hit a bug about &quot;SSL3 write pending&quot;. If so, the account(s) will stay unsynchronised from the time the bug appeared. Running OfflineIMAP again can help. We are still working on this bug. Patches or detailed bug reports would be appreciated. Please check you’re running the last stable version and send us a report to the mailing list including the full log.</p> 
<p>•IDLE support is incomplete and experimental. Bugs may be encountered.</p>
<p>•No hook exists for &quot;run after an IDLE response&quot;.</p><p>Email will show up, but may not be processed until the next refresh cycle.</p> 
<p>•nametrans may not be supported correctly.</p>

<p>•IMAP IDLE &lt;→ IMAP IDLE doesn’t work yet.</p>

<p>•IDLE might stop syncing on a system suspend/resume.</p>

<p>•IDLE may only work &quot;once&quot; per refresh.</p><p>If you encounter this bug, please send a report to the list!</p> 
<p>•Maildir support in Windows drive.</p><p>Maildir uses colon character (:) in message file names. Colon is however forbidden character in windows drives. There are several workarounds for that situation:</p>

<p>1.Enable file name character translation in windows registry (not tested).</p>
<p>•http://support.microsoft.com/kb/289627</p> 
<p>2.Use cygwin managed mount (not tested).</p>
<p>•not available anymore since cygwin 1.7</p> 
<p>3.Use &quot;maildir-windows-compatible = yes&quot; account OfflineIMAP configuration.</p>
<p>•That makes OfflineIMAP to use exclamation mark (!) instead of colon for storing messages. Such files can be written to windows partitions. But you will probably loose compatibility with other programs trying to read the same Maildir.</p>

<p>•Exclamation mark was chosen because of the note in http://docs.python.org/library/mailbox.html</p>

<p>•If you have some messages already stored without this option, you will have to re-sync them again</p> 
<p>•OfflineIMAP confused after system suspend.</p><p>When resuming a suspended session, OfflineIMAP does not cleanly handles the broken socket(s) if socktimeout option is not set. You should enable this option with a value like 10.</p> 
<p>•OfflineIMAP confused when mails change while in a sync.</p><p>When OfflineIMAP is syncing, some events happening since the invocation on remote or local side are badly handled. OfflineIMAP won’t track for changes during the sync.</p> 
<p>•Sharing a maildir with multiple IMAP servers.</p><p>Generally a word of caution mixing IMAP repositories on the same Maildir root. You have to be careful that you <b>never</b> use the same maildir folder for 2 IMAP servers. In the best case, the folder MD5 will be different, and you will get a loop where it will upload your mails to both servers in turn (infinitely!) as it thinks you have placed new mails in the local Maildir. In the worst case, the MD5 is the same (likely) and mail UIDs overlap (likely too!) and it will fail to sync some mails as it thinks they are already existent.</p>
<p>I would create a new local Maildir Repository for the Personal Gmail and use a different root to be on the safe side here. You could e.g. use</p>
 <pre>`~/mail/Pro' as Maildir root for the ProGmail and
`~/mail/Personal' as root for the personal one.</pre> <p>If you then point your local mutt, or whatever MUA you use to ‘~/mail/’ as root, it should still recognize all folders.</p> 
<p>•Edge cases with maxage causing too many messages to be synced.</p><p>All messages from at most maxage days ago (+/- a few hours, depending on timezones) are synced, but there are cases in which older messages can also be synced. This happens when a message’s UID is significantly higher than those of other messages with similar dates, e.g. when messages are added to the local folder behind offlineimap’s back, causing them to get assigned a new UID, or when offlineimap first syncs a pre-existing Maildir. In the latter case, it could appear as if a noticeable and random subset of old messages are synced.</p> 
<p>•Offlineimap hangs.</p><p>When having unexpected hangs it’s advised to set ‘singlethreadperfolder’ to <i>yes</i>, especially when in IMAP/IMAP mode (no maildir).</p> 
<p>•Passwords in netrc.</p><p>Offlineimap doesn’t know how to retrieve passwords when more than one account is stored in the netrc file. See https://github.com/OfflineIMAP/offlineimap/issues/295.</p> 
<p>•XOAUTH2</p><p>XOAUTH2 might be a bit tricky to set up. Make sure you’ve followed the step to step guide in <i>offlineimap.conf</i>. The known bugs about Gmail are tracked at https://github.com/OfflineIMAP/offlineimap/labels/Gmail.</p>
<p>Sometimes, you might hit one of the following error:</p>

<p>•[imap]: xoauth2handler: response &quot;{u’error': u’invalid_grant'}&quot;</p>

<p>•oauth2handler got: {u’error': u’invalid_grant'}</p>
<p>In such case, we had reports that generating a new refresh token from the same client ID and secret can help.</p>
<p><b>Google documentation on &quot;invalid_grant&quot;</b>.</p>
 <pre>When you try to use a refresh token, the following returns you an
invalid_grant error:
  - Your server's clock is not in sync with network time protocol - NTP.
  - The refresh token limit has been exceeded.</pre> <p><b>Token expiration</b>.</p>
 <pre>It is possible that a granted token might no longer work. A token might stop
working for one of these reasons:
  - The user has revoked access.
  - The token has not been used for six months.
  - The user changed passwords and the token contains Gmail scopes.
  - The user account has exceeded a certain number of token requests.
There is currently a limit of 50 refresh tokens per user account per client. If
the limit is reached, creating a new token automatically invalidates the oldest
token without warning. This limit does not apply to service accounts.</pre> 
<p>See https://developers.google.com/analytics/devguides/config/mgmt/v3/authorization and https://developers.google.com/identity/protocols/OAuth2#expiration to know more.</p> 
<p>•&quot;does not have message with UID&quot; with Microsoft servers</p> <pre>`ERROR: IMAP server 'Server ### Remote' does not have a message with UID 'xxx'`</pre> <p>Microsoft IMAP servers are not compliant with the RFC. It is currently required to folderfilter some faulting folders. See http://www.offlineimap.org/doc/FAQ.html#exchange-and-office365 for a detailed list.</p> <h2>MAIN AUTHORS</h2> <pre>John Goerzen, Sebastian Spaetz, Eygene Ryabinkin, Nicolas Sebrecht.</pre> <h2>SEE ALSO</h2> <pre>offlineimapui(7), openssl(1), signal(7), sqlite3(1).
http://www.offlineimap.org</pre>

---
title: "notmuch-config(1)"
name: "notmuch-config"
section: "1"
letter: "n"
url: "/docs/linux/man/1-notmuch-config/"
description: "notmuch-config – access notmuch configuration file"
---

<p>notmuch-config – access notmuch configuration file</p> <h2>SYNOPSIS</h2>
<p>notmuch config get &lt;section&gt;.&lt;item&gt;</p><p>notmuch config set [--database] &lt;section&gt;.&lt;item&gt; [value ...]</p><p>notmuch config list</p><h2>DESCRIPTION</h2>
<p>The <b>config</b> command can be used to get or set settings in the notmuch configuration file and corresponding database.</p> <dl> 
<dt><b>get</b></dt> 
<dd>The value of the specified configuration item is printed to stdout. If the item has multiple values (it is a list), each value is separated by a newline character.</dd>
</dl><dl> 
<dt><b>set</b></dt> 
<dd>The specified configuration item is set to the given value. To specify a multiple-value item (a list), provide each value as a separate command-line argument. <p>If no values are provided, the specified configuration item will be removed from the configuration file.</p> <p>With the <i>--database</i> option, updates configuration metadata stored in the database, rather than the default (text) configuration file.</p> </dd>
</dl><dl> 
<dt><b>list</b></dt> 
<dd>Every configuration item is printed to stdout, each on a separate line of the form:</dd>
</dl> 
<pre>section.item=value
</pre>
<p>No additional whitespace surrounds the dot or equals sign characters. In a multiple-value item (a list), the values are separated by semicolon characters.</p><p>The available configuration items are described below. Non-absolute paths are presumed relative to <i>$HOME</i> for items in section <b>database</b>.</p> <dl> 
<dt><b>built_with.&lt;name&gt;</b></dt> 
<dd>Compile time feature &lt;name&gt;. Current possibilities include &quot;retry_lock&quot; (configure option, included by default). (since notmuch 0.30, &quot;compact&quot; and &quot;field_processor&quot; are always included.)</dd>
</dl><dl> 
<dt><b>database.autocommit</b></dt> 
<dd>How often to commit transactions to disk. <i>0</i> means wait until command completes, otherwise an integer <i>n</i> specifies to commit to disk after every <i>n</i> completed transactions. <p>History: this configuration value was introduced in notmuch 0.33.</p> </dd>
</dl><dl> 
<dt><b>database.backup_dir</b></dt> 
<dd>Directory to store tag dumps when upgrading database. <p>History: this configuration value was introduced in notmuch 0.32.</p> <p>Default: A sibling directory of the Xapian database called <i>backups</i>.</p> </dd>
</dl><dl> 
<dt><b>database.hook_dir</b></dt> 
<dd>Directory containing hooks run by notmuch commands. See notmuch-hooks. <p>History: this configuration value was introduced in notmuch 0.32.</p> <p>Default: See HOOKS, below.</p> </dd>
</dl><dl> 
<dt><b>database.mail_root</b></dt> 
<dd>The top-level directory where your mail currently exists and to where mail will be delivered in the future. Files should be individual email messages. <p>History: this configuration value was introduced in notmuch 0.32.</p> <p>Default: For compatibility with older configurations, the value of database.path is used if database.mail_root is unset.</p> </dd>
</dl><dl> 
<dt><b>database.path</b></dt> 
<dd>Notmuch will store its database here, (in sub-directory named <b>.notmuch</b> if database.mail_root is unset). <p>Default: see DATABASE LOCATION</p> </dd>
</dl><dl> 
<dt><b>git.path</b></dt> 
<dd>Default location for git repository for notmuch-git.</dd>
</dl><dl> 
<dt><b>git.safe_fraction</b></dt> 
<dd>Some notmuch-git operations check that the fraction of messages changed (in the database or in git, as appropriate) is not too large. This item controls what fraction of total messages is considered &quot;not too large&quot;.</dd>
</dl><dl> 
<dt><b>git.tag_prefix</b></dt> 
<dd>Default tag prefix (filter) for notmuch-git.</dd>
</dl><dl> 
<dt><b>index.as_text</b></dt> 
<dd>List of regular expressions (without delimiters) for MIME types to be indexed as text. Currently this applies only to attachments. By default the regex matches anywhere in the content type; if the user wants an anchored match, they should include anchors in their regexes. <p>History: This configuration value was introduced in notmuch 0.38.</p> </dd>
</dl><dl> 
<dt><b>index.decrypt</b></dt> 
<dd>Policy for decrypting encrypted messages during indexing. Must be one of: <b>false</b>, <b>auto</b>, <b>nostash</b>, or <b>true</b>. <p>When indexing an encrypted e-mail message, if this variable is set to <b>true</b>, notmuch will try to decrypt the message and index the cleartext, stashing a copy of any discovered session keys for the message. If <b>auto</b>, it will try to index the cleartext if a stashed session key is already known for the message (e.g. from a previous copy), but will not try to access your secret keys. Use <b>false</b> to avoid decrypting even when a stashed session key is already present.</p> <p><b>nostash</b> is the same as <b>true</b> except that it will not stash newly-discovered session keys in the database.</p> <p>From the command line (i.e. during notmuch-new, notmuch-insert, or notmuch-reindex), the user can override the database's stored decryption policy with the <b>--decrypt=</b> option.</p> <p>Here is a table that summarizes the functionality of each of these policies:</p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">false</td> <td style="border-right-style: solid;">auto</td> <td style="border-right-style: solid;">nostash</td> <td>true</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Index cleartext using stashed session keys</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">X</td> <td style="border-right-style: solid;">X</td> <td>X</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Index cleartext using secret keys</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">X</td> <td>X</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Stash session keys</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td>X</td> </tr> <tr> <td style="border-right-style: solid;">Delete stashed session keys on reindex</td> <td style="border-right-style: solid;">X</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> </table> <p>Stashed session keys are kept in the database as properties associated with the message. See <b>session-key</b> in notmuch-properties for more details about how they can be useful.</p> <p>Be aware that the notmuch index is likely sufficient (and a stashed session key is certainly sufficient) to reconstruct the cleartext of the message itself, so please ensure that the notmuch message index is adequately protected. DO NOT USE <b>index.decrypt=true</b> or <b>index.decrypt=nostash</b> without considering the security of your index.</p> <p>Default: <b>auto</b>.</p> </dd>
</dl><dl> 
<dt><b>index.header.&lt;prefix&gt;</b></dt> 
<dd>Define the query prefix &lt;prefix&gt;, based on a mail header. For example <b>index.header.List=List-Id</b> will add a probabilistic prefix <b>List:</b> that searches the <b>List-Id</b> field. User defined prefixes must not start with 'a'...'z'; in particular adding a prefix with same name as a predefined prefix is not supported. See notmuch-search-terms for a list of existing prefixes, and an explanation of probabilistic prefixes.</dd>
</dl><dl> 
<dt><b>maildir.synchronize_flags</b></dt> 
<dd>If true, then the following maildir flags (in message filenames) will be synchronized with the corresponding notmuch tags: <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Flag</td> <td>Tag</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">D</td> <td>draft</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">F</td> <td>flagged</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">P</td> <td>passed</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">R</td> <td>replied</td> </tr> <tr> <td style="border-right-style: solid;">S</td> <td>unread (added when 'S' flag is not present)</td> </tr> </table> <p>The notmuch-new command will notice flag changes in filenames and update tags, while the notmuch-tag and notmuch-restore commands will notice tag changes and update flags in filenames.</p> <p>If there have been any changes in the maildir (new messages added, old ones removed or renamed, maildir flags changed, etc.), it is advisable to run notmuch-new before notmuch-tag or notmuch-restore commands to ensure the tag changes are properly synchronized to the maildir flags, as the commands expect the database and maildir to be in sync.</p> <p>Default: <b>true</b>.</p> </dd>
</dl><dl> 
<dt><b>new.ignore</b></dt> 
<dd>A list to specify files and directories that will not be searched for messages by notmuch-new. Each entry in the list is either: <p>A file or a directory name, without path, that will be ignored, regardless of the location in the mail store directory hierarchy.</p> <p>Or:</p> <p>A regular expression delimited with // that will be matched against the path of the file or directory relative to the database path. Matching files and directories will be ignored. The beginning and end of string must be explicitly anchored. For example, /.*/foo$/ would match &quot;bar/foo&quot; and &quot;bar/baz/foo&quot;, but not &quot;foo&quot; or &quot;bar/foobar&quot;.</p> <p>Default: empty list.</p> </dd>
</dl><dl> 
<dt><b>new.tags</b></dt> 
<dd>A list of tags that will be added to all messages incorporated by <b>notmuch new</b>. <p>Default: <b>unread;inbox</b>.</p> </dd>
</dl><dl> 
<dt><b>query.&lt;name&gt;</b></dt> 
<dd>Expansion for named query called &lt;name&gt;. See notmuch-search-terms for more information about named queries.</dd>
</dl><dl> 
<dt><b>search.exclude_tags</b></dt> 
<dd>A list of tags that will be excluded from search results by default. Using an excluded tag in a query will override that exclusion. <p>Default: empty list. Note that notmuch puts <b>deleted;spam</b> here when creating new configuration file.</p> </dd>
</dl><dl> 
<dt><b>search.authors_separator</b></dt> 
<dd>The string to separate authors when showing a thread. <p>Default: ,</p> </dd>
</dl><dl> 
<dt><b>search.authors_matched_separator</b></dt> 
<dd>The string to separate matched from non-matched authors when showing a thread. <p>Default: |</p> </dd>
</dl><dl> 
<dt><b>show.extra_headers</b></dt> 
<dd>By default notmuch-show includes the following headers in structured output if they are present in the message: <i>Subject</i>, <i>From</i>, <i>To</i>, <i>Cc</i>, <i>Bcc</i>, <i>Reply-To</i>, <i>Date</i>. This option allows the specification of a list of further headers to output. <p>History: This configuration value was introduced in notmuch 0.35.</p> <p>Default: empty list.</p> </dd>
</dl><dl> 
<dt><b>squery.&lt;name&gt;</b></dt> 
<dd>Expansion for named query called &lt;name&gt;, using s-expression syntax. See notmuch-sexp-queries for more information about s-expression queries.</dd>
</dl><dl> 
<dt><b>user.name</b></dt> 
<dd>Your full name. <p>Default: <b>$NAME</b> variable if set, otherwise read from <b>/etc/passwd</b>.</p> </dd>
</dl><dl> 
<dt><b>user.other_email</b></dt> 
<dd>A list of other email addresses at which you receive email (see also, user.primary_email) <p>Default: not set.</p> </dd>
</dl><dl> 
<dt><b>user.primary_email</b></dt> 
<dd>Your primary email address. <p>Default: <b>$EMAIL</b> variable if set, otherwise constructed from the username and hostname of the current machine.</p> </dd>
</dl><h2>FILES</h2> <h3>CONFIGURATION</h3>
<p>Notmuch configuration file search order:</p> <dl> 
<dt>1.</dt> 
<dd>File specified by <b>notmuch --config</b> global option; see notmuch.</dd> 
<dt>2.</dt> 
<dd>File specified by <b>NOTMUCH_CONFIG</b> environment variable.</dd> 
<dt>3.</dt> 
<dd><b>$XDG_CONFIG_HOME/notmuch/&lt;profile&gt;/config</b> where <b>&lt;profile&gt;</b> is defined by <b>NOTMUCH_PROFILE</b> environment variable if set, <b>$XDG_CONFIG_HOME/notmuch/default/config</b> otherwise.</dd> 
<dt>4.</dt> 
<dd><b>$HOME/.notmuch-config.&lt;profile&gt;</b> where <b>&lt;profile&gt;</b> is defined by <b>NOTMUCH_PROFILE</b> environment variable if set, <b>$HOME/.notmuch-config</b> otherwise.</dd>
</dl><h3>DATABASE LOCATION</h3>
<p>Notmuch database search order:</p> <dl> 
<dt>1.</dt> 
<dd>Directory specified by <b>NOTMUCH_DATABASE</b> environment variable.</dd> 
<dt>2.</dt> 
<dd>Directory specified by config key <b>database.path</b>.</dd> 
<dt>3.</dt> 
<dd><b>$XDG_DATA_HOME/notmuch/&lt;profile&gt;</b> where <b>&lt;profile&gt;</b> is defined by <b>NOTMUCH_PROFILE</b> environment variable if set, <b>$XDG_DATA_HOME/notmuch/default</b> otherwise.</dd> 
<dt>4.</dt> 
<dd>Directory specified by <b>MAILDIR</b> environment variable.</dd> 
<dt>5.</dt> 
<dd><b>$HOME/mail</b></dd>
</dl><h3>HOOKS</h3>
<p>Notmuch hook directory search order:</p> <dl> 
<dt>1.</dt> 
<dd>Directory specified by <b>database.hook_dir</b> configuration option.</dd> 
<dt>2.</dt> 
<dd><b>$XDG_CONFIG_HOME/notmuch/&lt;profile&gt;/hooks</b> where <b>&lt;profile&gt;</b> is defined by <b>NOTMUCH_PROFILE</b> environment variable if set, <b>$XDG_CONFIG_HOME/notmuch/default/hooks</b> otherwise.</dd> 
<dt>3.</dt> 
<dd><b>&lt;database.path&gt;/.notmuch/hooks</b></dd>
</dl><h2>SEE ALSO</h2>
<p>notmuch, notmuch-count, notmuch-dump, notmuch-hooks, notmuch-insert, notmuch-new, notmuch-properties, notmuch-reply, notmuch-restore, notmuch-search, notmuch-search-terms, notmuch-show, notmuch-tag</p> <h2>Author</h2>
<p>Carl Worth and many others</p> <h2>Copyright</h2>
<p>2009-2026, Carl Worth and many others</p>

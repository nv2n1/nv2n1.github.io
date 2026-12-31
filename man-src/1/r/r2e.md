---

title: "r2e(1)"
name: "r2e"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r2e/"
description: "r2e – receive RSS feeds by email"
---

<p>r2e – receive RSS feeds by email</p> <h2>SYNOPSIS</h2>
<pre><code>r2e [options] &lt;command&gt; [&lt;args&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>r2e</b> is a simple program which you can run in your <b><a href="/docs/linux/man/5-crontab/">crontab</a></b>(5). It watches RSS feeds and sends you nicely formatted email message for each new item.</p>
<p>For a quick start with <b>r2e</b> try these steps:</p>
 <pre><b>r2e new </b><i>your@yourdomain.com</i>
<b>r2e add </b><i>feedname http://feed.url/somewhere.rss</i>
<b>r2e run</b>
</pre> 
<p>The last command should eventually be put into your crontab if you want things be sent you automatically.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Print the rss2email help and exit.</dd> 
<dt>-v, --version</dt> 
<dd>Print the rss2email version and exit.</dd> 
<dt>--full-version</dt> 
<dd>Print the versions of Python, the compiler used to compile Python, and packages used by rss2email.</dd> 
<dt>-c, --config <i>&lt;path&gt;</i></dt> 
<dd>The program configuration is read from $XDG_CONFIG_HOME/rss2mail.cfg by default (see also FILES and ENVIRONMENT VARIABLES below). Use this option to set a different configuration file.</dd> 
<dt>-d, --data <i>&lt;path&gt;</i></dt> 
<dd>Dynamic program data is read from $XDG_DATA_HOME/rss2mail.json by default (see also FILES and ENVIRONMENT VARIABLES below). Use this option to set a different data file.</dd> 
<dt>-V, --verbose</dt> 
<dd>Increment the logging verbosity.</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>new [<i>&lt;email&gt;</i>]</b></dt> 
<dd>Create a new feed database. If the <i>&lt;email&gt;</i> argument is given, it sets the default email address that mails are sent to.</dd> 
<dt><b>email [<i>&lt;email&gt;</i>]</b></dt> 
<dd>Update the default target email address to <i>&lt;email&gt;</i>.</dd> 
<dt><b>add [<i>--only-new</i>] <i>&lt;name&gt;</i> <i>&lt;url&gt;</i> [<i>&lt;email&gt;</i>]</b></dt> 
<dd>Subscribe to a feed. The <i>&lt;name&gt;</i> argument gives the feed a name for future manipulation. <i>&lt;url&gt;</i> is the URL of the feed. The optional <i>&lt;email&gt;</i> argument is the email address to send new items to, overriding the default address for this particular feed. Repeat for each feed you want to subscribe to.</dd>
</dl>

<p>The --only-new option fetches the feed at addition time without sending the entries, making subsequent <b>run</b> execution consider them as already having been sent. It should be used when one is only interested in entries that are not yet in the feed at the time of running <b>add</b>.</p>
<dl> 
<dt><b>run [<i>--no-send</i>] [<i>--clean</i>] [<i>&lt;index&gt;</i> [<i>&lt;index&gt;</i> ...]]</b></dt> 
<dd>Scan the feeds and send emails for new items. This can be run in a cron job.</dd>
</dl>

<p>The --no-send option stops <b>r2e</b> from sending any email. This can be useful the first time you run it, as otherwise it would send an email for every available feed entry.</p><p>The --clean option reduces the database size by removing old entries. It forces a download of selected feeds or all feeds, and should only be used weekly or monthly.</p>
<p>If an <i>&lt;index&gt;</i> is specified, <b>r2e</b> will only download that feed. <i>&lt;index&gt;</i> can be either the feed name (as set by <b>add</b>) or the feed index (as shown by <b>list</b>).</p> <dl> 
<dt><b>list</b></dt> 
<dd>List all the feeds in the database.</dd> 
<dt><b>pause [<i>&lt;index&gt;</i> [<i>&lt;index&gt;</i> ...]]</b></dt> 
<dd>Pause feeds (disable fetching). The <i>&lt;index&gt;</i> option selects the feed(s) to pause (see <b>run</b> for possible values). If no <i>&lt;index&gt;</i> is given, all feeds are paused.</dd> 
<dt><b>unpause [<i>&lt;index&gt;</i> [<i>&lt;index&gt;</i> ...]]</b></dt> 
<dd>Unpause feeds (enable fetching).</dd> 
<dt><b>delete <i>&lt;index&gt;</i> [<i>&lt;index&gt;</i> [<i>&lt;index&gt;</i> ...]]</b></dt> 
<dd>Remove a feed (or feeds) from the database. The <i>&lt;index&gt;</i> option selects the feed(s) to delete (see <b>run</b> for possible values).</dd> 
<dt><b>reset [<i>&lt;index&gt;</i> [<i>&lt;index&gt;</i> ...]]</b></dt> 
<dd>Forget dynamic feed data (e.g. to re-send old entries). The <i>&lt;index&gt;</i> option selects the feed(s) to reset (see <b>run</b> for possible values). If no <i>&lt;index&gt;</i> is given, all feeds are reset.</dd> 
<dt><b>opmlimport [<i>&lt;path&gt;</i>]</b></dt> 
<dd>Import new feeds from OPML. <i>&lt;path&gt;</i> is the file from which the OPML data will be read. If <i>&lt;path&gt;</i> is not given <b>r2e</b> reads the data from stdin.</dd> 
<dt><b>opmlexport [<i>&lt;path&gt;</i>]</b></dt> 
<dd>Export all feeds to OPML. <i>&lt;path&gt;</i> is the file to which the OPML data will be written. If <i>&lt;path&gt;</i> is not given <b>r2e</b> writes the data to stdout.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>The program's behavior can be controlled via the <i>$XDG_CONFIG_HOME/rss2email.cfg</i> (see also <b>FILES</b> and <b>ENVIRONMENT VARIABLES</b> below). The file format is similar to a Microsoft Windows INI file. It is parsed by Python's ConfigParser class, so see the Python documentation at http://docs.python.org/3/library/configparser.html for format details.</p>
<p>The config file stores general configuration (applied to all feeds) in the <b>[DEFAULT]</b> section. The <b>new</b> command will create a configuration file for you, which you can edit as you see fit. The <b>add</b> command will add feed-specific sections. To override any a setting for all feeds, change the value in the <b>[DEFAULT]</b> section. To override a setting for a particular feed, add that setting to the feed-specific section. Here is an example overriding <b>use-publisher-email</b> and <b>name-format</b> for the <b>feedname</b> feed.</p>
 <pre>[DEFAULT]
from = user@rss2email.invalid
force-from = False
use-publisher-email = False
name-format = {feed-title}: {author}
  ...
verbose = warning
[feed.feedname]
url = http://feed.url/somewhere.rss
use-publisher-email = True
name-format = {author} ({feed.title})
</pre> <p>You can configure the following items:</p> <h3>Addressing</h3>
<dl> 
<dt>from</dt> 
<dd>The email address messages are from by default</dd> 
<dt>use-8bit</dt> 
<dd>Transfer-Encoding. For local mailing it is safe and convenient to use 8bit.</dd> 
<dt>force-from</dt> 
<dd>True: Only use the 'from' address. False: Use the email address specified by the feed, when possible.</dd> 
<dt>use-publisher-email</dt> 
<dd>True: Use the publisher's email if you can't find the author's. False: Just use the 'from' email instead.</dd> 
<dt>name-format</dt> 
<dd>If empty, only use the feed email address rather than friendly name plus email address. Available attributes may include 'feed', 'feed-name', 'feed-url', 'feed-title', 'author', and 'publisher', but only 'feed', 'feed-name', and 'feed-url' are guaranteed.</dd> 
<dt>to</dt> 
<dd>Set this to default To email addresses.</dd>
</dl> <h3>Fetching</h3>
<dl> 
<dt>proxy</dt> 
<dd>Set an HTTP proxy (e.g. 'http://your.proxy.here:8080/')</dd> 
<dt>feed-timeout</dt> 
<dd>Set the timeout (in seconds) for feed server response</dd>
</dl> <h3>Processing</h3>
<dl> 
<dt>active</dt> 
<dd>True: Fetch, process, and email feeds. False: Don't fetch, process, or email feeds</dd> 
<dt>digest</dt> 
<dd>True: Send a single, multi-entry email per feed per rss2email run. False: Send a single email per entry.</dd> 
<dt>digest-type</dt> 
<dd>Message content-type for digests. Valid values are 'multipart/digest' and 'multipart/mixed'. The former is the default, but many mail user agents do not support it.</dd> 
<dt>date-header</dt> 
<dd>True: Generate Date header based on item's date, when possible. False: Generate Date header based on time sent.</dd> 
<dt>date-header-order</dt> 
<dd>A comma-delimited list of some combination of ('issued', 'created', 'modified', 'expired') expressing ordered list of preference in dates to use for the Date header of the email.</dd> 
<dt>bonus-header</dt> 
<dd>Set this to add bonus headers to all emails Example: bonus-header = 'Approved: joe@bob.org'</dd> 
<dt>trust-guid</dt> 
<dd>True: Receive one email per post. False: Receive an email every time a post changes.</dd> 
<dt>trust-link</dt> 
<dd>True: Receive one email per unique link url. False: Defer to trust-guid preference. Toggling this for existing feeds may result in duplicates, because the old entries will not be recorded under their new link-based ids.</dd> 
<dt>encodings</dt> 
<dd>To most correctly encode emails with international characters, we iterate through the list below and use the first character set that works.</dd> 
<dt>post-process</dt> 
<dd>User processing hooks. Note the space after the module name. Example: post-process = 'rss2email.post_process.downcase downcase_message'</dd> 
<dt>digest-post-process</dt> 
<dd>User processing hooks for digest messages. If 'digest' is enabled, the usual 'post-process' hook gets to message the per-entry messages, but this hook is called with the full digest message before it is mailed. Example: digest-post-process = 'rss2email.post_process.downcase downcase_message'</dd> 
<dt>subject-format</dt> 
<dd>The format for the Subject line. Available attributes are 'feed', 'feed-name', 'feed-url', 'feed-title'.</dd>
</dl> <h3>HTML conversion</h3>
<dl> 
<dt>html-mail</dt> 
<dd>True: Send text/html messages when possible. False: Convert HTML to plain text.</dd> 
<dt>use-css</dt> 
<dd>Use CSS</dd> 
<dt>css</dt> 
<dd>Optional CSS styling</dd>
</dl> <h3>html2text options</h3>
<dl> 
<dt>unicode-snob</dt> 
<dd>Use Unicode characters instead of their ascii psuedo-replacements</dd> 
<dt>links-after-each-paragraph</dt> 
<dd>Put the links after each paragraph instead of at the end.</dd> 
<dt>inline-links</dt> 
<dd>Use inline, rather than reference, formatting for images and links.</dd> 
<dt>wrap-links</dt> 
<dd>Wrap links according to body width.</dd> 
<dt>body-width</dt> 
<dd>Wrap long lines at position. Any negative value for no wrapping, 0 for 78 width (compatibility), or any positive width.</dd>
</dl> <h3>Mailing</h3>
<dl> 
<dt>email-protocol</dt> 
<dd>Select protocol from: sendmail, smtp, imap, maildir</dd> 
<dt>sendmail</dt> 
<dd>Path to sendmail (or compatible)</dd>
</dl> <h3>SMTP configuration</h3>
<dl> 
<dt>smtp-auth</dt> 
<dd>Set to True to use SMTP AUTH</dd> 
<dt>smtp-username</dt> 
<dd>username for SMTP AUTH</dd> 
<dt>smtp-password</dt> 
<dd>password for SMTP AUTH</dd> 
<dt>smtp-server</dt> 
<dd>SMTP server</dd> 
<dt>smtp-ssl</dt> 
<dd>Connect to the SMTP server using SSL</dd>
</dl> <h3>IMAP configuration</h3>
<dl> 
<dt>imap-auth</dt> 
<dd>set to True to use IMAP auth.</dd> 
<dt>imap-username</dt> 
<dd>username for IMAP authentication</dd> 
<dt>imap-password</dt> 
<dd>password for IMAP authentication</dd> 
<dt>imap-server</dt> 
<dd>IMAP server</dd> 
<dt>imap-port</dt> 
<dd>IMAP port</dd> 
<dt>imap-ssl</dt> 
<dd>connect to the IMAP server using SSL</dd> 
<dt>imap-mailbox</dt> 
<dd>where we should store new messages</dd>
</dl> <h3>Maildir configuration</h3>
<dl> 
<dt>maildir-path</dt> 
<dd>Path of maildir to write messages into</dd> 
<dt>maildir-mailbox</dt> 
<dd>Mailbox within maildir-path to write messages into</dd>
</dl> <h3>Miscellaneous</h3>
<dl> 
<dt>user-agent</dt> 
<dd>String to use as HTTP User-Agent in web requests and as the User-Agent header in outgoing emails. If present, __VERSION__ and __URL__ are replaced with rss2email version number and webpage.</dd> 
<dt>verbose</dt> 
<dd>Verbosity (one of 'error', 'warning', 'info', or 'debug').</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>$XDG_CONFIG_HOME/rss2email.cfg</b></dt> 
<dd>If this file exists, it is read to configure the program.</dd> 
<dt><b>$XDG_DATA_HOME/rss2email.json</b></dt> 
<dd>The database of feeds. Use <b>r2e</b> to add, remove, or modify feeds, do not edit it directly.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>The environment variables used by <b>r2e</b> are all defined in the XDG Base Directory Specification, which aims to standardize locations for user-specific configuration and data files.</p>
<dl> 
<dt><b>XDG_CONFIG_HOME</b></dt> 
<dd>The preferred directory for configuration files. Defaults to $HOME/.config.</dd> 
<dt><b>XDG_DATA_HOME</b></dt> 
<dd>The preferred directory for data files. Defaults to $HOME/.local/share.</dd> 
<dt><b>XDG_RUNTIME_DIR</b></dt> 
<dd>The preferred directory for lockfiles. Defaults to /tmp/rss2email-UID</dd> 
<dt><b>XDG_CONFIG_DIRS</b></dt> 
<dd>A colon ':' separated, preference ordered list of base directories for configuration files in addition to $XDG_CONFIG_HOME. Defaults to /etc/xdg. If multiple configuration files are found in this path, they will all be read by the ConfigParser class (see also CONFIGURATION above).</dd> 
<dt><b>XDG_DATA_DIRS</b></dt> 
<dd>A colon ':' separated, preference ordered list of base directories for data files. Defaults to /usr/local/share/:/usr/share/. Only the first matching file is used.</dd>
</dl> <h2>AUTHORS</h2>
<p>rss2email was started by Aaron Swartz, and is currently maintained by a group of people. For a more complete list of contributors, see the AUTHORS file in the rss2email distribution.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs by creating an issue at <a href="https://github.com/rss2email/rss2email">https://github.com/rss2email/rss2email</a>.</p>

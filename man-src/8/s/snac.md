---
title: "snac(8)"
name: "snac"
section: "8"
letter: "s"
url: "/docs/linux/man/8-snac/"
description: "snac – snac administration"
---

<p><code>snac</code> – snac administration</p> <h2>DESCRIPTION</h2>
<p>The <code>snac</code> daemon processes messages from other servers in the Fediverse using the ActivityPub protocol.</p>
<p>This is the admin manual. For user operation, see snac(1). For file and data formats, see snac(5).</p> <h3>Special cares about your snac you must know beforehand</h3>
<p><code>snac</code> makes heavy use of hard links and link reference counts for its work, so don't even think of using it on a filesystem that doesn't support this feature. Most UNIX-like operating systems (Linux, the BSDs, the old DEC Ultrix machine in your grandfather basement, probably MacOS) support hard links on their native filesystems. Don't do fancy things like moving the subdirectories to different filesystems. Also, if you move your <code>snac</code> installation to another server, do it with a tool that keeps hard links, like <a href="/docs/linux/man/1-tar/">tar</a>(1) or <a href="/docs/linux/man/1-rsync/">rsync</a>(1) with the -H switch. Remember: <code>snac</code> is a very UNIXy program that loves hard links.</p> <h3>Building and Installation</h3>
<p>A C compiler must be installed in the system, as well as the development headers and libraries for OpenSSL (or compatible) and curl. To build <code>snac</code>, run</p> <pre>make</pre> <p>And, after that, run as root</p> <pre>make install</pre> <h3>Data storage Initialization</h3>
<p>Once <code>snac</code> is properly installed on the system, designate a directory where the server and user data are to be stored. This directory must not exist yet. <code>snac</code> must always be run as a regular user; you can create one for it or use your own. To initialize the data storage, execute</p> <pre>snac init $HOME/snac-data</pre> <p>A small set of questions will be asked regarding the installation, specially the host name it will run under, the local network address and port <code>snac</code> will listen to, the optional path prefix and possibly other things.</p>
<p>Since version 2.57, if the 'network address' starts with /, it's assumed to be a UNIX-like socket (please take note that the http proxy must have full read and write access to this socket; this is a common pitfall. Permissions will break your heart).</p>
<p>You can launch the <code>snac</code> process by running</p> <pre>snac httpd $HOME/snac-data</pre> <p>Log messages are sent to the standard error stream. By default, only relevant information is written there. You can increase the debugging level by editing the 'dbglevel' field in the server.json file or by setting a numeric value between 0 and 3 to the DEBUG environment variable, see below.</p>
<p>If you operate a Linux systemd-enabled system, OpenBSD, FreeBSD or NetBSD, there are startup scripts and configuration data in the examples directory. For other operating systems, please read the appropriate documentation on how to install a daemon as a non-root service.</p> <h3>Upgrading to a new version</h3>
<p>Sometimes, the data storage disk layout changes between versions. If there is such a change, <code>snac</code> will refuse to run and require an upgrade. Do this by running</p> <pre>snac upgrade $HOME/snac-data</pre> <p>Take special care to execute this upgrade operation without any <code>snac</code> processes serving on the same folder. You can break everything. I know this because Tyler knows this.</p> <h3>Server Setup</h3>
<p>An http server with TLS and proxying support must already be installed and configured. <code>snac</code> runs as a daemon and listens on a TCP/IP socket, preferably on a local interface. It can serve the full domain or only a directory. The http server must be configured to route to the <code>snac</code> socket all related traffic and also the webfinger standard address. The Host header must be propagated. See the examples below.</p> <h3>Adding Users</h3>
<p>Users must be created from the command line. You can do it by running</p> <pre>snac adduser $HOME/snac-data</pre> <p>All needed data will be prompted for. There is no artificial limit on the number of users that can be created.</p> <h3>Customization</h3>
<p>The server.json configuration file allows some behaviour tuning:</p>
<dl> 
<dt><code>host</code></dt> 
<dd>The host name.</dd> 
<dt><code>prefix</code></dt> 
<dd>The URL path prefix.</dd> 
<dt><code>address</code></dt> 
<dd>The listen network address. If it starts with /, it's assumed to be a UNIX-like socket instead.</dd> 
<dt><code>port</code></dt> 
<dd>The listen network port (unused if address is a UNIX socket).</dd> 
<dt><code>dbglevel</code></dt> 
<dd>The debug level. An integer value, being 0 the less verbose (the default).</dd> 
<dt><code>layout</code></dt> 
<dd>The disk storage layout version. Never touch this.</dd> 
<dt><code>queue_retry_max</code></dt> 
<dd>Messages sent out are stored in a queue. If the posting of a messages fails, it's re-enqueued for later. This integer configures the maximum count of times the sending will be retried.</dd> 
<dt><code>queue_retry_minutes</code></dt> 
<dd>The number of minutes to wait before the failed posting of a message is retried. This is not linear, but multiplied by the number of retries already done.</dd> 
<dt><code>queue_timeout</code></dt> 
<dd>The maximum number of seconds to wait when sending a message from the queue.</dd> 
<dt><code>queue_timeout_2</code></dt> 
<dd>The maximum number of seconds to wait when sending a message from the queue to those servers that went timeout in the previous retry. If you want to give slow servers a chance to receive your messages, you can increase this value (but also take into account that processing the queue will take longer while waiting for these molasses to respond).</dd> 
<dt><code>def_timeline_entries</code></dt> 
<dd>This is the default timeline entries shown in the web interface.</dd> 
<dt><code>max_timeline_entries</code></dt> 
<dd>This is the maximum timeline entries shown in the web interface.</dd> 
<dt><code>timeline_purge_days</code></dt> 
<dd>Entries in the timeline older that this number of days are purged. If you don't want any timeline purging and enjoy your data drives fill up with old crap and finally burst in flames, you can disable purging by setting this to 0.</dd> 
<dt><code>local_purge_days</code></dt> 
<dd>Same as before, but for the user-generated entries in the local timeline.</dd> 
<dt><code>propagate_local_purge</code></dt> 
<dd>If this value is set to true, a Delete activity is generated for every purged local post and sent everywhere.</dd> 
<dt><code>cssurls</code></dt> 
<dd>This is a list of URLs to CSS files that will be inserted, in this order, in the HTML before the user CSS. Use these files to configure the global site layout.</dd> 
<dt><code>disable_cache</code></dt> 
<dd>If set to true, timeline caching is not done. This is only useful for debugging purposes; don't enable it unless you know what do you want, as it makes everything slower.</dd> 
<dt><code>disable_openbsd_security</code></dt> 
<dd>If running under OpenBSD, <code>snac</code> makes use of the enhanced security functions unveil(2) and pledge(2). Setting this to true disables their usage. These functions limit severely what an intruder can do in case of a security vulnerability, so only enable this option if something is very broken.</dd> 
<dt><code>num_threads</code></dt> 
<dd>By setting this value, you can specify the exact number of threads <code>snac</code> will use when processing connections. Values lesser than 4 will be ignored.</dd> 
<dt><code>disable_email_notifications</code></dt> 
<dd>By setting this to true, no email notification will be sent for any user.</dd> 
<dt><code>disable_inbox_collection</code></dt> 
<dd>By setting this to true, no inbox collection is done. Inbox collection helps being discovered from remote instances, but also increases network traffic.</dd> 
<dt><code>http_headers</code></dt> 
<dd>If you need to add more HTTP response headers for whatever reason, you can fill this object with the required header/value pairs.</dd> 
<dt><code>show_instance_timeline</code></dt> 
<dd>If this is set to true, the instance base URL will show a timeline with the latest user posts instead of the default greeting static page. If other information fields are set (see below), they are also shown.</dd> 
<dt><code>admin_email</code></dt> 
<dd>The email address of the instance administrator (optional).</dd> 
<dt><code>admin_account</code></dt> 
<dd>The user name of the instance administrator (optional).</dd> 
<dt><code>title</code></dt> 
<dd>The name of the instance (optional).</dd> 
<dt><code>short_description</code></dt> 
<dd>A textual short description about the instance (optional).</dd> 
<dt><code>short_description_raw</code></dt> 
<dd>Whether to interpret short_descript as raw string or convert to HTML (optional).</dd> 
<dt><code>fastcgi</code></dt> 
<dd>If set to true, <code>snac</code> will use the FastCGI interface to communicate with the upper level http server, that must be configured accordingly.</dd> 
<dt><code>disable_history</code></dt> 
<dd>If set to true, history monthly snapshots are not served nor their links shown.</dd> 
<dt><code>shared_inboxes</code></dt> 
<dd>This boolean value selects if shared inboxes are announced or not. Enabling shared inboxes helps (somewhat) in optimizing incoming traffic for instances with a large number of users.</dd> 
<dt><code>min_account_age</code></dt> 
<dd>If this numeric value (in seconds) is set, any activity coming from an account that was created more recently than that will be rejected. This may be used to mitigate spam from automatically created accounts.</dd> 
<dt><code>protocol</code></dt> 
<dd>This string value contains the protocol (schema) to be used in URLs. If not set, it defaults to &quot;https&quot;. If you run <code>snac</code> as part of a hidden network like Tor or I2P that doesn't have a TLS / Certificate infrastructure, you need to set it to &quot;http&quot;. Don't change it unless you know what you are doing.</dd> 
<dt><code>hide_delete_post_button</code></dt> 
<dd>If set to true, the button to delete a post is not shown. It's not very useful and somewhat clutters the already crowded button space.</dd> 
<dt><code>disable_block_notifications</code></dt> 
<dd>If set to true, notifications about 'Block' activities are never sent.</dd> 
<dt><code>strict_public_timelines</code></dt> 
<dd>If set to true, public timelines only show posts and boosts originating from an account (no conversation trees).</dd> 
<dt><code>proxy_media</code></dt> 
<dd>If set to true, links to all image, audio or video media from other accounts' posts will not be direct ones, but proxied by <code>snac</code>. This way, remote media servers will not see the user's IP, but the server one, improving privacy. Please take note that this will increase the server's incoming and outgoing traffic.</dd> 
<dt><code>badlogin_retries</code></dt> 
<dd>If incorrect logins from a given IP address reach this count, subsequent attempts from it are rejected until the lock expires (default: 5 retries).</dd> 
<dt><code>badlogin_expire</code></dt> 
<dd>The number of seconds a blocked IP address is ignored in login attempts (default: 300 seconds).</dd> 
<dt><code>disable_sandbox</code></dt> 
<dd>This boolean toggle allows disabling Linux Landlock sandboxing. Confining a program in a sandbox limits the directories and resources it can use, so it's recommended for security. Support for Linux sandboxing must be compiled in, and you need at least a Linux kernel version 5.13.0.</dd> 
<dt><code>max_public_entries</code></dt> 
<dd>The maximum number of entries (posts) to be returned in user RSS feeds and outboxes (default: 20).</dd> 
<dt><code>max_attachments</code></dt> 
<dd>The maximum number of attachments per post (default: 4).</dd> 
<dt><code>max_poll_options</code></dt> 
<dd>The maximum number of poll options in a poll (default: 8).</dd> 
<dt><code>max_poll_option_length</code></dt> 
<dd>The maximum length of a single poll option (default: 60).</dd> 
<dt><code>enable_svg</code></dt> 
<dd>Since version 2.73, SVG image attachments are hidden by default; you can enable them by setting this value to true.</dd> 
<dt><code>smtp_url</code></dt> 
<dd>Since version 2.76, email notifications can be sent via direct connection to an SMTP server instead of the traditional behaviour of piping the message to /usr/sbin/sendmail. Set this value to the SMTP url to be used for sending email notifications (for example, smtp://localhost). It may include a port number if it's not running on the usual one, like in smtp://mail.example.com:587.</dd> 
<dt><code>smtp_user</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>smtp_password</code></dt> 
<dd>To be filled if the SMTP server defined by the previous directive needs credentials.</dd> 
<dt><code>rss_hashtag_poll_hours</code></dt> 
<dd>The periodic number of hours hashtag RSS are polled (default: 4). It has a minimum value of 1 to avoid hammering servers.</dd> 
<dt><code>disable_notify_webhook</code></dt> 
<dd>Since version 2.78, users can set a webhook URL to receive notifications. Set this to true if you don't want your users to have this privilege.</dd> 
<dt><code>favicon_url</code></dt> 
<dd>The URL to a favicon. If it's not set, the default one is used instead.</dd> 
<dt><code>max_failing_days</code></dt> 
<dd>The maximum number of days an instance is considered down after continuous failed outgoing messages (default: 15). Anyway, whenever any incoming activity from a failed instance is detected, this counter is reset for it.</dd> 
<dt><code>vkey</code></dt> 
<dd>Public vapid key. Used for notification on some client.</dd> 
<dt><code>disable_emojireact</code></dt> 
<dd>If set to true, all EmojiReact support (for input and output) is disabled.</dd> 
<dt><code>strip_exif</code></dt> 
<dd>If set to true, EXIF and other metadata will be stripped from uploaded images (jpg, png, webp, heic, avif, tiff, gif, bmp) and videos (mp4, m4v, mov, webm, mkv, avi). This requires the <code>mogrify</code> (from ImageMagick) and <code>ffmpeg</code> tools to be installed. If <code>snac</code> cannot find or execute these tools at startup, it will refuse to run. <p>When enabled, registered users might pass arbitrary files to <code>mogrify</code> or <code>ffmpeg</code>. These commands are being executed outside the sandbox and have a huge attack surface. Exploits would be run as the <code>snac</code> system user. Reconsider enabling this on <code>snac</code> instances with unknown or untrusted users.</p> </dd> 
<dt><code>mogrify_path</code></dt> 
<dd>Overrides the default &quot;mogrify&quot; command name or path. Use this if the tool is not in the system PATH or has a different name.</dd> 
<dt><code>ffmpeg_path</code></dt> 
<dd>Overrides the default &quot;ffmpeg&quot; command name or path. Use this if the tool is not in the system PATH or has a different name.</dd> 
<dt><code>purge_static</code></dt> 
<dd>If set to true, user static directories are purged; any file stored in these subdirectories (usually images or other media) that is not attached to any post, not used as avatar, header or favicon, and not served as an emoji, is deleted from the filesystem. Don't enable this option if any of your users are serving other files (like, e.g., CSS assets) this way.</dd> 
<dt><code>keep_replied_posts</code></dt> 
<dd>If set to true, when you reply to a remote post, the parent remote post will be added to local public timeline.</dd> 
<dt><code>keep_replied_me</code></dt> 
<dd>If set to true, when a remote user replies to one of local posts, the remote reply will be added to local public timeline.</dd>
</dl>
<p>You must restart the server to make effective these changes.</p>
<p>If a file named greeting.html is present in the server base directory, it will be returned whenever the base URL of the server is requested. Fill it with whatever information about the instance you want to supply to people visiting the server, like sign up requirements, site policies and such. The special %userlist% mark in the file will cause the list of users in this instance to be inserted.</p>
<p>Users can change a bit of information about themselves from the web interface. See snac(1) for details. Further, every user can have a private CSS file in their static/style.css that will be served instead of the server-wide one. It's not modifiable from the web interface to avoid users shooting themselves in the foot by destroying everything.</p> <h3>Custom Emojis</h3>
<p>From version 2.51, support for customized Emojis in posts is available (previously, they were hardcoded). Emojis are read from the emojis.json file in the instance base directory, as a JSON object of key / value pairs (if this file does not exist, it will be created with the predefined set). Each key in the object contains the text to be found (e.g., the :-) for a smiling face), and its associated value, the text string that will replace it (in this example case, the HTML entity for the Unicode codepoint for the smiley or the Emoji itself as text).</p>
<p>Emoji values can also be URLs to image files; in this case, they will not be substituted in the post content, but added to the 'tag' array as an ActivityPub standard 'Emoji' object (it's recommendable that the Emoji key be enclosed in colons for maximum compatibility with other ActivityPub implementations, like e.g. :happydoggo:). These images can be served from an external source or from the static directory of the instance admin.</p>
<p>If you want to disable any Emoji substitution, change the file to contain just an empty JSON object ({}).</p> <h3>SPAM Mitigation</h3>
<p>There have been some SPAM attacks on the Fediverse and, as too many instances and server implementations out there still allow automatic account creation, it will only get worse. <code>snac</code> includes some (not very strong) tools for trying to survive the SPAM flood that will eventually happen.</p>
<p>The <code>min_account_age</code> field in the main configuration file allows setting a minimum age (in seconds) to consider too recently created accounts suspicious of being a potential source of SPAM. This is a naïve assumption, because spammers can create accounts, let them dormant for a while and then start to use them. Also, some ActivityPub implementations don't even bother to return a creation date for their accounts, so this is not very useful.</p>
<p>From version 2.50, post content can be filtered out by regular expressions. These weapons of mass destruction can be written into the <code>filter_reject.txt</code> file in the server base directory, one per line; if this file exists, all posts' content will be matched (after being stripped of HTML tags) against these regexes, one by one, and any match will make the post to be rejected. Use lower case, the regex will be case insensitive by default. If you don't know about regular expressions, don't use this option (or learn about them inw some tutorial, there are gazillions of them out there), as you and your users may start missing posts. Also, given that every regular expression implementation supports a different set of features, consider reading the documentation about the one implemented in your system.</p> <h3>ActivityPub Support</h3>
<p>These are the following activities and objects that <code>snac</code> supports:</p>
<dl> 
<dt><var>Follow</var></dt> 
<dd>Complete support, on input and output.</dd> 
<dt><var>Undo</var></dt> 
<dd>For <var>Follow</var>, <var>Like</var> and <var>Announce</var> objects, on input and output.</dd> 
<dt><var>Create</var></dt> 
<dd>For <var>Note</var>, <var>Question</var>, <var>Page</var>, <var>Article</var>, <var>Event</var> and <var>Video</var> objects on input, and for <var>Note</var> and <var>Question</var> on output.</dd> 
<dt><var>Accept</var></dt> 
<dd>For <var>Follow</var> objects, on input and output.</dd> 
<dt><var>Like</var></dt> 
<dd>For <var>Note</var> objects, on input and output.</dd> 
<dt><var>EmojiReact</var></dt> 
<dd>For <var>Note</var> objects, on input and output.</dd> 
<dt><var>Announce</var></dt> 
<dd>For <var>Note</var> objects, on input and output.</dd> 
<dt><var>Update</var></dt> 
<dd>For <var>Note</var>, <var>Question</var>, <var>Page</var>, <var>Article</var>, <var>Event</var> and <var>Video</var> objects on input, and for <var>Note</var> on output.</dd> 
<dt><var>Delete</var></dt> 
<dd>Supported for <var>Note</var> and <var>Tomsbtone</var> objects on input, and for <var>Note</var> objects on output.</dd> 
<dt><var>Move</var></dt> 
<dd>For actor-like objects, for input and output.</dd>
</dl>
<p>The rest of activities and objects are dropped on input.</p>
<p>There is partial support for <var>OrderedCollection</var> objects in the /outbox (with the last 20 entries of the local timeline shown). No pagination is supported. Intentionally, the /followers and /following paths return empty lists.</p> <h3>Migrating from snac to Mastodon</h3>
<p>Since version 2.60, you can migrate your <code>snac</code> account to other ActivityPub instances. What is described here is the process to do it from <code>snac</code> to Mastodon; on other software implementations, it will surely be somewhat different. All the steps regarding your <code>snac</code> account must be done from the command line. For the sake of the example, let's say that you want to migrate from an account named @origin@snac.example.org to another one named @destination@mastodon.example.com and that both of them already exist. I've used this very informative page as a guideline:</p>
<p><a href="https://fedi.tips/transferring-your-mastodon-account-to-another-server/">https://fedi.tips/transferring-your-mastodon-account-to-another-server/</a></p>
<p>1. On your <code>snac</code> server, first export your data to CSV by running:</p> <pre>snac export_csv $SNAC_BASEDIR origin</pre> <p>You'll find the following CSV files in the export/ subdirectory inside the user directory: bookmarks.csv, blocked_accounts.csv, lists.csv, and following_accounts.csv.</p>
<p>2. In the web interface of your new Mastodon account, click on <var>Preferences</var> &gt; <var>Import and Export</var> &gt; <var>Import</var> and upload the CSV files one at a time. You must specify the type of file you are uploading.</p>
<p>3. Still in the web interface of your new Mastodon account, click on <var>Preferences</var> &gt; <var>Account</var> &gt; <var>Moving From a Different Account</var>, then click on <var>Create an account alias</var> and follow the instructions. (When it asks you to write your old account’s handle, it needs to include the @ at the start as well as the @ in the middle; as of our example, @origin@snac.example.org). It seems this step is not performed immediately, you must wait an unspecified number of minutes for this to be effective.</p>
<p>4. Meanwhile, you must tell <code>snac</code> about your new account by creating an alias from your current one. So, on your <code>snac</code> server, run</p> <pre>snac alias $SNAC_BASEDIR origin &quot;@destination@mastodon.example.com&quot;</pre> <p>5. Finally, you must order <code>snac</code> to start the migration process, that will consist in iterating all the people that follows your account and sending them a <var>Move</var> message, that acts as a suggestion to unfollow your old account and follow the new one. The command is</p> <pre>snac migrate $SNAC_BASEDIR origin</pre> <p>This process can be very long and unreliable; any destination server may be down, too busy, disconnected or gone. I recommend you to read the document I linked above to know about all the sorrows awaiting.</p>
<p>Also, please take note that the <code>snac</code> account you migrated from is not disabled nor changed in any way, so can still use it as it no migration was done. This behaviour may or may not match what other ActivityPub implementations do.</p> <h3>Migrating from Mastodon to snac</h3>
<p>Since version 2.61, you can migrate accounts on other ActivityPub instances to your <code>snac</code> one. What is described here is the process to do it from Mastodon; on other software implementations, it will surely be somewhat different. All the steps regarding your <code>snac</code> account must be done from the command line. For the sake of the example, let's say that you want to migrate from an account named @origin@mastodon.example.com to another one named @destination@snac.example.org and that both of them already exist. I've used this very informative page as a guideline:</p>
<p><a href="https://fedi.tips/transferring-your-mastodon-account-to-another-server/">https://fedi.tips/transferring-your-mastodon-account-to-another-server/</a></p>
<p>1. On the web interface of your origin Mastodon account, click on <var>Preferences</var> &gt; <var>Import and Export</var> &gt; <var>Export</var> and download the CSV files under the &quot;Follows&quot;, &quot;Lists&quot;, &quot;You Block&quot; and &quot;Bookmarks&quot; labels. After being downloaded, you should find the following files on your download directory: bookmarks.csv, blocked_accounts.csv, lists.csv, and following_accounts.csv.</p>
<p>2. Copy all those files to the import/ subdirectory of the user's directory inside the server base directory, and run</p> <pre>snac import_csv $SNAC_BASEDIR destination</pre> <p>This process may take some time because it depends on the availability / responsiveness of all the ActivityPub servers involved (webfinger, accounts, posts, etc.). Some errors may be transient and retried later. Also, if <code>snac</code> complains that it can't find any of these files, please check that they are really stored in the import/ subdirectory and that their names match exactly. Some of them may be empty (for example, if you didn't create any list) and that's fine.</p>
<p>3. Again on your <code>snac</code> server, run</p> <pre>snac alias $SNAC_BASEDIR destination &quot;@origin@mastodon.example.com&quot;</pre> <p>Check that no errors were shown. If they do, the origin Mastodon server may be busy or down; try again later.</p>
<p>4. Move back to the web interface of the origin Mastodon account, go to <var>Preferences</var> &gt; <var>Account</var> &gt; <var>Move To A Different Account</var>, and follow the instructions there. Set the handle of the new account to your <code>snac</code> one; as of our example, @destination@snac.example.org. This will start the migration process: it's the duty of your old Mastodon instance to send an automatic <var>Move</var> message to every one of your followers. Eventually, you will start receiving follow notifications to your <code>snac</code> account from all accounts that followed the Mastodon one. According to the great document I linked above, this process may or may not start immediately, and its success may depend heavily on how all the servers involved behave. Just cross your fingers and hope for the best.</p> <h3>Instance blocking</h3>
<p>Full instances can be blocked. This operation must be done from the command-line tool. See snac(1).</p> <h3>Bad login throttling</h3>
<p>Since version 2.67, a simple logic to avoid brute force attacks against user passwords has been implemented: if, from a given IP address, the number of failed logins reaches a given threshold, further tries from that IP address are never successful until a timer expires. The maximum number of retries can be configured in the server.json file by setting the <code>badlogin_retries</code> variable, and the number of seconds the IP address unlock timer expires, in <code>badlogin_expire</code>. Please take note that, for this system to work, you must setup your web server proxy to pass the remote connection address in the <code>X-Forwarded-For</code> HTTP header (unless you use the FastCGI interface; if that's the case, you don't have to do anything).</p> <h3>Subscribing to Fediverse Relays</h3>
<p>Since version 2.69, a <code>snac</code> instance can subscribe to LitePub (Pleroma-style) Fediverse Relays. Doing this improves visibility and allows following hashtags. To do this, you must create a special user named relay and, from it, follow the relay actor(s) like you do with regular actor URLs. This special user will start receiving boosts from the relay server of posts from other instances also following it. If any other user of the same <code>snac</code> instance follows any of the hashtags included in these boosted posts coming from the relay, they will be received as if they were for them.</p>
<p>Example:</p> <pre>snac adduser $SNAC_BASEDIR relay # only needed once
snac follow $SNAC_BASEDIR relay https://relay.example.com/actor</pre> <p>Users on your instance do NOT need to follow the local relay user to benefit from following hashtags.</p>
<p>Please take note that subscribing to relays can increase the traffic towards your instance significantly. In any case, lowering the &quot;Maximum days to keep posts&quot; value for the relay special user is recommended (e.g. setting to just 1 day).</p> <h3>Web interface language</h3>
<p>Since version 2.73, the web UI can be localized via simple .po files (they are directly parsed, no support for gettext is needed).</p>
<p>No language file is installed by default; the administrator must copy any desired .po files to the lang/ subdirectory in the base directory. Once the server is restarted, users can select the new language from the user settings. The <code>snac</code> source distribution may include .po files in the po/ subdirectory. You don't need to copy the English language one, as it's the default.</p>
<p>To create new language files, create a copy of po/en.po, rename it to a reasonable value like pl.po or pt_BR.po, change the translator in the header to yourself and fill the msgstr strings with your translation. If you have any doubt on how to modify .po files, there are many tutorials out there. If you want your language file to be included in the standard <code>snac</code> distribution, please send me a link to it via the Fediverse to @grunfink@comam.es or make a PR via the Git repository.</p> <h3>Number of open files on OpenBSD and login classes</h3>
<p>Being a file intensive application, even a small <code>snac</code> instance might open lots of files, especially when forwarding a new post to other instances.</p>
<p>OpenBSD's daemon login class comes with a very low openfiles value, usually restricting the amount of open files to 128 (cur), 1024 (max). This can result in <code>snac</code> to stop working due to too many open files.</p>
<p>To continue operation, a new snac login class can be created. Please consult login.conf(5) and afterwards create a new login class as follows.</p> <pre>snac:\
    :openfiles=4096:\
    :tc=daemon:</pre> <p>After rebuilding the /etc/login.conf.db, ensure that your snac user's login class is set to snac:</p> <pre># cap_mkdb /etc/login.conf
# usermod -L snac SNACUSER</pre> <p>One restart later, the daemon should run with increased openfiles.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>DEBUG</code></dt> 
<dd>Overrides the debugging level from the server 'dbglevel' configuration variable. Set it to an integer value. The higher, the deeper in meaningless verbiage you'll find yourself into.</dd>
</dl> <h2>EXAMPLES</h2>
<p>You want to install the <code>snac</code> Fediverse daemon in the host example.com, that is correctly configured with a valid TLS certificate and running the nginx httpd server. The service will be installed under the fedi location. Two users, walter and jessie, will be hosted in the system. Their Fediverse presence addresses will be <a href="https://example.com/fedi/walter">https://example.com/fedi/walter</a> and <a href="https://example.com/fedi/jesse">https://example.com/fedi/jesse</a>, respectively. They will be known in the Fediverse as @walter@example.com and @jesse@example.com. The <code>snac</code> daemon will run as the user snacusr in the system and listen to the localhost:8001 network socket. All data will be stored in the /home/snacusr/fedidata directory.</p>
<p>Log into the system as snacusr and execute:</p> <pre>snac init /home/snacusr/fedidata</pre> <p>Answer &quot;example.com&quot; to the host name question, &quot;/fedi&quot; to the path prefix question, &quot;localhost&quot; to the address and &quot;8001&quot; to the port.</p>
<p>Create the users</p> <pre>snac adduser /home/snacusr/fedidata walter
snac adduser /home/snacusr/fedidata jesse</pre> <p>Answer the questions with reasonable values.</p>
<p>Execute the server:</p> <pre>snac httpd /home/snacusr/fedidata</pre> <p>Edit the nginx configuration and add the following snippet to the example.com server section:</p> <pre># nginx configuration example

# main web access point
location /fedi {
    proxy_pass http://localhost:8001;
    proxy_set_header Host $http_host;
    proxy_set_header X-Forwarded-For $remote_addr;
}
# webfinger
location /.well-known/webfinger {
    proxy_pass http://localhost:8001;
    proxy_set_header Host $http_host;
    proxy_set_header X-Forwarded-For $remote_addr;
}
# Mastodon API (entry points)
location /api/v1/ {
    proxy_pass http://localhost:8001;
    proxy_set_header Host $http_host;
    proxy_set_header X-Forwarded-For $remote_addr;
}
location /api/v2/ {
    proxy_pass http://localhost:8001;
    proxy_set_header Host $http_host;
    proxy_set_header X-Forwarded-For $remote_addr;
}
# Mastodon API (OAuth support)
location /oauth {
    proxy_pass http://localhost:8001;
    proxy_set_header Host $http_host;
    proxy_set_header X-Forwarded-For $remote_addr;
}
# optional
location /.well-known/nodeinfo {
    proxy_pass http://localhost:8001;
    proxy_set_header Host $http_host;
    proxy_set_header X-Forwarded-For $remote_addr;
}
# optional (needed by some Mastodon API clients)
location /.well-known/host-meta {
    proxy_pass http://localhost:8001;
    proxy_set_header Host $http_host;
    proxy_set_header X-Forwarded-For $remote_addr;
}
# optional (Mastodon-like link share entrypoint)
location /share {
    proxy_pass http://localhost:8001;
    proxy_set_header Host $http_host;
    proxy_set_header X-Forwarded-For $remote_addr;
}
# optional (Mastodon-like &quot;authorize interaction&quot; entrypoint)
location /authorize_interaction {
    proxy_pass http://localhost:8001;
    proxy_set_header Host $http_host;
    proxy_set_header X-Forwarded-For $remote_addr;
}</pre> <p>Restart the nginx daemon and connect to <a href="https://example.com/fedi/walter">https://example.com/fedi/walter</a>. The empty, default screen will be shown. Enter the admin section with the credentials defined for this user. Search people, start following them, engage in arid discussions and generally enjoy the frustrating experience of Social Media.</p>
<p>This is an example of a similar configuration for the Apache2 web server:</p> <pre># apache2 configuration example

ProxyPreserveHost On

# Main web access point
&lt;Location /fedi&gt;
    ProxyPass http://127.0.0.1:8001/social
&lt;/Location&gt;

# WebFinger
&lt;Location /.well-known/webfinger&gt;
    ProxyPass http://127.0.0.1:8001/.well-known/webfinger
&lt;/Location&gt;

# Mastodon API (entry points)
&lt;Location /api/v1/&gt;
    ProxyPass http://127.0.0.1:8001/api/v1/
&lt;/Location&gt;

&lt;Location /api/v2/&gt;
    ProxyPass http://127.0.0.1:8001/api/v2/
&lt;/Location&gt;

# Mastodon API (OAuth support)
&lt;Location /oauth&gt;
    ProxyPass http://127.0.0.1:8001/oauth
&lt;/Location&gt;

# NodeInfo (optional)
&lt;Location /.well-known/nodeinfo&gt;
    ProxyPass http://127.0.0.1:8001/.well-known/nodeinfo
&lt;/Location&gt;

# host-meta (optional, needed for some Mastodon API clients)
&lt;Location /.well-known/host-meta&gt;
    ProxyPass http://127.0.0.1:8001/.well-known/host-meta
&lt;/Location&gt;

# optional (Mastodon-like link share entrypoint)
&lt;Location /share&gt;
    ProxyPass http://127.0.0.1:8001/share
&lt;/Location&gt;

# optional (Mastodon-like &quot;authorize interaction&quot; entrypoint)
&lt;Location /authorize_interaction&gt;
    ProxyPass http://127.0.0.1:8001/share
&lt;/Location&gt;</pre> <p>Since version 2.43, <code>snac</code> supports communicating from / to the front end http server using the FastCGI protocol. There is no special advantage in using this, only that some servers allow for simpler configuration. For example, in the case of nginx, you can replace the two 'proxy_pass' and 'proxy_set_header' lines in the example above with just</p> <pre>fastcgi_pass localhost:8001;</pre> <p>The only thing to change on <code>snac</code> is to the set 'fastcgi' value to true in server.json.</p>
<p>Further, using the FastCGI interface allows a much simpler configuration under OpenBSD's native httpd, given that it's natively implemented there and you no longer need to configure the complicated relayd server. This is an example:</p> <pre># OpenBSD httpd configuration example

# other server configuration
[...]

location &quot;/fedi/*&quot; {
    fastcgi socket tcp &quot;127.0.0.1&quot; 8001
}

location &quot;/.well-known/webfinger&quot; {
    fastcgi socket tcp &quot;127.0.0.1&quot; 8001
}

location &quot;/oauth/*&quot; {
    fastcgi socket tcp &quot;127.0.0.1&quot; 8001
}

location &quot;/api/v1/*&quot; {
    fastcgi socket tcp &quot;127.0.0.1&quot; 8001
}

location &quot;/api/v2/*&quot; {
    fastcgi socket tcp &quot;127.0.0.1&quot; 8001
}

location &quot;/.well-known/nodeinfo&quot; {
    fastcgi socket tcp &quot;127.0.0.1&quot; 8001
}

location &quot;/.well-known/host-meta&quot; {
    fastcgi socket tcp &quot;127.0.0.1&quot; 8001
}

location &quot;/share&quot; {
    fastcgi socket tcp &quot;127.0.0.1&quot; 8001
}

location &quot;/authorize_interaction&quot; {
    fastcgi socket tcp &quot;127.0.0.1&quot; 8001
}</pre> <h2>SEE ALSO</h2>
<p>snac(1), snac(5)</p> <h2>AUTHORS</h2>
<p>grunfink <a href="https://comam.es/snac/grunfink">@grunfink@comam.es</a></p> <h2>LICENSE</h2>
<p>See the LICENSE file for details.</p> <h2>CAVEATS</h2>
<p>JSON files are fragile when modified by hand. Take care.</p>

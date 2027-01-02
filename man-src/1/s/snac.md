---
title: "snac(1)"
name: "snac"
section: "1"
letter: "s"
url: "/docs/linux/man/1-snac/"
description: "snac – A simple, minimalistic ActivityPub instance"
---

<p><code>snac</code> – A simple, minimalistic ActivityPub instance</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>snac</code></td> <td><code>command</code> <var>basedir</var> [<var>option ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>snac</code> daemon processes messages from other servers in the Fediverse using the ActivityPub protocol.</p>
<p>This is the user manual and expects an already running <code>snac</code> installation. For the administration manual, see snac(8). For file and data formats, see snac(5).</p> <h3>Web Interface</h3>
<p>The web interface provided by <code>snac</code> is split in three data streams: the public timeline, the private timeline and the instance timeline. There are no other feeds like the federated firehoses provided by other similar ActivityPub implementations like Mastodon or Pleroma.</p>
<p>The public timeline, also called the local timeline, is what an external visitor sees about the activity of a <code>snac</code> user: that is, only the list of public notes, boosts and likes the user generates or participates into. This is, obviously, read-only, and not very remarkable, unless the user publishes messages of staggering genius. A set of history links, grouped by month, will also be available at the bottom of the page.</p>
<p>The private timeline, or simply the timeline, is the private, password-protected area of a <code>snac</code> server where the user really interacts with the rest of the Fediverse.</p>
<p>The top area of the timeline provides a big text area to write notes for the public (i.e. for the user followers). As this is the second most important activity on the Fediverse, this is located in the most prominent area of the user page. You can enter plain text, @user@host mentions and other things. See the snac(5) manual for more information on the allowed markup.</p>
<p>Other fields immediately below the big text one allow some control about the post to be sent:</p> <dl> 
<dt>Sensitive content</dt> 
<dd>If you set this checkbox, your post will be marked with a content warning. The immediately following, optional text box allows you to write a description about why your content is so sensitive.</dd> 
<dt>Visibility</dt> 
<dd>From these radio button set you can select the scope of the new post. The available options are: Public, Unlisted, Followers-only and Direct Message (sent only to accounts mentioned in the post body).</dd> 
<dt>Reply to (URL)</dt> 
<dd>If you fill this optional text field with the URL of another one's post, your text will be considered as a reply to it, not a standalone one.</dd> 
<dt>Draft</dt> 
<dd>If you set this checkbox, your text will not be sent when you push the Post button, but stored for later modification in the &quot;Drafts&quot; section.</dd> 
<dt>Language</dt> 
<dd>A dropdown to select which language your post will be written in. This control only appears after you configure the set of languages you expect to use in the User Settings (see below).</dd> 
<dt>Scheduled post...</dt> 
<dd>This dropdown menu allows setting a date and time for the post publication.</dd> 
<dt>Attachments...</dt> 
<dd>This dropdown menu allows uploading media attachments (images, audio, video, etc.) to your post.</dd> 
<dt>Poll...</dt> 
<dd>this dropdown menu gives access to the voting options, that will make your post a poll. You can set the options to be voted, if it's a multiple choice poll and the due date.</dd>
</dl> <p>More options are hidden under dropdown menus. They are the following:</p> <dl> 
<dt>Follow (by URL or user@host)</dt> 
<dd>Fill the input area with a user 'actor' URL or a user@host Fediverse identifier to follow.</dd> 
<dt>Boost (by URL)</dt> 
<dd>Fill the input area with the URL of a Fediverse note to be boosted.</dd> 
<dt>Like (by URL)</dt> 
<dd>Fill the input area with the URL of a Fediverse note to be liked.</dd> 
<dt>User setup...</dt> 
<dd>This option opens the user setup dialog.</dd> 
<dt>Followed hashtags...</dt> 
<dd>Enter here the list of hashtags you want to follow, one per line, with or without the # symbol. Since version 2.78, URLs to RSS feeds of ActivityPub objects are also allowed (like e.g. https://mastodon.social/tags/bloomscrolling).</dd> 
<dt>Blocked hashtags...</dt> 
<dd>Enter here the list of hashtags you want to block, one per line, with or without the # symbol.</dd> 
<dt>Muted words...</dt> 
<dd>Enter here a list of words to be silenced. If a post includes any of this words, it's hidden behind a dropdown.</dd>
</dl> <p>The user setup dialog allows some user information to be changed, specifically:</p> <dl> 
<dt>User name</dt> 
<dd>Your user name, or not really that. People like to include emojis, flags and strange symbols for some reason.</dd> 
<dt>Avatar URL</dt> 
<dd>The URL of a picture to be used as your avatar in timelines around the world.</dd> 
<dt>Bio</dt> 
<dd>Enter here a bunch of self-indulgent blurb about yourself. The same markup options available for text notes apply here.</dd> 
<dt>Always show sensitive content</dt> 
<dd>By default, <code>snac</code> hides content marked as sensitive by their publishers. If you check this option, sensitive content is always shown.</dd> 
<dt>Email address for notifications</dt> 
<dd>If this field is not empty, an email message will be sent to this address whenever a post written by you is liked, boosted or replied to.</dd> 
<dt>Telegram notifications</dt> 
<dd>To enable notifications via Telegram, fill the two provided fields (Bot API key and Chat id). You need to create both a Telegram channel and a bot for this; the process is rather cumbersome but it's documented everywhere. The Bot API key is a long string of alphanumeric characters and the chat id is a big, negative number.</dd> 
<dt>ntfy notifications</dt> 
<dd>To enable notifications via ntfy (both self-hosted or standard ntfy.sh server), fill the two provided fields (ntfy server/topic and, if protected, the token). You need to refer to the https://ntfy.sh web site for more information on this process.</dd> 
<dt>Notify webhook</dt> 
<dd>If this is set to an URL, an HTTP POST will be sent to it whenever a new notification happens (see the 'Webhook for notifications' section below for more information).</dd> 
<dt>Maximum days to keep posts</dt> 
<dd>This numeric value specifies the number of days to pass before posts (yours and others') will be purged. This value overrides what the administrator defined in the global server settings only if it's lesser (i.e. you cannot keep posts for longer than what the admin desires). A value of 0 (the default) means that the global server settings will apply to the posts in your timeline. Also, if the administrator has configured it, purged local posts generate a Delete activity that is sent everywhere.</dd> 
<dt>Drop direct messages from people you don't follow</dt> 
<dd>Just what it says in the tin. This is to mitigate spammers coming from Fediverse instances with lax / open registration processes. Please take note that this also avoids possibly legitimate people trying to contact you.</dd> 
<dt>This account is a bot</dt> 
<dd>Set this checkbox if this account behaves like a bot (i.e. posts are automatically generated).</dd> 
<dt>Auto-boost all mentions to this account</dt> 
<dd>If this toggle is on, all mentions to this account are boosted to all followers. This can be used to create groups.</dd> 
<dt>This account is private</dt> 
<dd>If this toggle is on, posts are not published via the public web interface, only via the ActivityPub protocol.</dd> 
<dt>Collapse top threads by default</dt> 
<dd>If this toggle is on, the private timeline will always show conversations collapsed by default. This allows easier navigation through long threads.</dd> 
<dt>Follow requests must be approved</dt> 
<dd>If this toggle is on, follow requests are not automatically accepted, but notified and stored for later review. Pending follow requests will be shown in the people page to be approved or discarded.</dd> 
<dt>Publish follower and following metrics</dt> 
<dd>If this toggle is on, the number of followers and following accounts are made public (this is only the number; the specific lists of accounts are never published).</dd> 
<dt>Show unlisted posts in the public page and RSS feed</dt> 
<dd>If this toggle is on, posts with a scope set as 'unlisted' are shown both in the public page and the RSS feed. Please take note that, previous to version 2.92, these posts were always shown in these channels.</dd> 
<dt>Web interface language</dt> 
<dd>If the administrator has installed any language file, it can be selected here.</dd> 
<dt>Time zone</dt> 
<dd>The time zone the user is on (default: UTC). Only used for scheduled posts.</dd> 
<dt>Languages you usually post in</dt> 
<dd>Fill this string with the ISO 639 Language Codes you expect to write your posts in, space-separated (example: en fr pt_BR).</dd> 
<dt>Don't show posts written in these languages</dt> 
<dd>A space-separated string of ISO 639 Language Codes (example: en fr de).</dd> 
<dt>Password</dt> 
<dd>Write the same string in these two fields to change your password. Don't write anything if you don't want to do this.</dd>
</dl> <p>The rest of the page contains your timeline in reverse chronological order (i.e., newest interactions first). <code>snac</code> shows the conversations as nested trees, unlike other Fediverse software; every time you contribute something to a conversation, the full thread is bumped up, so new interactions are shown always at the top of the page while the forgotten ones languish at the bottom.</p>
<p>Private notes (a.k.a. direct messages) are also shown in the timeline as normal messages, but marked with a cute lock to mark them as non-public. Replies to direct messages are also private and cannot be liked nor boosted.</p>
<p>For each entry in the timeline, a set of reasonable actions in the form of buttons will be shown. These can be:</p> <dl> 
<dt>Reply...</dt> 
<dd>Unveils a text area to write your intelligent and acute comment to an uninformed fellow. This note is sent to the original author as well as to your followers. The note can include mentions in the @user@format; these people will also become recipients of the message. If you reply to a boost or like, you are really replying to the note, not to the admirer of it.</dd> 
<dt>Emoji react...</dt> 
<dd>Unveils a text area that allows a user to react with an emoji by typing its identifier, that should match one of the emojis defined in the emojis.json file. By now, only those emoji identifiers surrounded by colons can be used.</dd> 
<dt>Like</dt> 
<dd>Click this if you admire this post. The poster and your followers will be informed.</dd> 
<dt>Boost</dt> 
<dd>Click this if you want to propagate this post to all your followers. The original author will also be informed.</dd> 
<dt>Bookmark</dt> 
<dd>Click this to bookmark a post.</dd> 
<dt>Follow</dt> 
<dd>Click here if you want to start receiving all the shenanigans the original author of the post will write in the future.</dd> 
<dt>Unfollow</dt> 
<dd>Click here if you are fed up of this fellow's activities.</dd> 
<dt>Delete</dt> 
<dd>Click here to send this post to the bin. If it's an activity written by you, the appropriate message is sent to the rest of involved parts telling them that you no longer want your thing in their servers (not all implementations really obey this kind of requirements, though).</dd> 
<dt>MUTE</dt> 
<dd>This is the most important button in <code>snac</code> and the Fediverse in general. Click it if you don't want to read crap from this user again in the foreseeable future.</dd> 
<dt>Hide</dt> 
<dd>If a conversation is getting long and annoying but not enough to MUTE its author forever, click this button to avoid seeing the post and its children anymore.</dd> 
<dt>Edit</dt> 
<dd>Posts written by you on <code>snac</code> version 2.19 and later can be edited and resent to their recipients.</dd>
</dl> <h3>Command-line options</h3>
<p>The command-line tool provide the following commands:</p> <dl> 
<dt><code>init</code> [basedir]</dt> 
<dd>Initializes the data storage. This is an interactive command; necessary information will be prompted for. The <var>basedir</var> directory must not exist.</dd> 
<dt><code>upgrade</code> <var>basedir</var></dt> 
<dd>Upgrades the data storage after installing a new version. Only necessary if <code>snac</code> complains and demands it.</dd> 
<dt><code>httpd</code> <var>basedir</var></dt> 
<dd>Starts the daemon.</dd> 
<dt><code>purge</code> <var>basedir</var></dt> 
<dd>Purges old data from the timeline of all users.</dd> 
<dt><code>adduser</code> <var>basedir</var> [uid]</dt> 
<dd>Adds a new user to the server. This is an interactive command; necessary information will be prompted for.</dd> 
<dt><code>deluser</code> <var>basedir</var> <var>uid</var></dt> 
<dd>Deletes a user, unfollowing all accounts first.</dd> 
<dt><code>resetpwd</code> <var>basedir</var> <var>uid</var></dt> 
<dd>Resets a user's password to a new, random one.</dd> 
<dt><code>update</code> <var>basedir</var> <var>uid</var></dt> 
<dd>Sends a user's updated profile to following instances.</dd> 
<dt><code>queue</code> <var>basedir</var> <var>uid</var></dt> 
<dd>Processes the output queue of the specified user, sending all enqueued messages and re-enqueing the failing ones. This command must not be executed if the server is running.</dd> 
<dt><code>follow</code> <var>basedir</var> <var>uid</var> <var>actor</var></dt> 
<dd>Sends a Follow message for the specified actor URL.</dd> 
<dt><code>request</code> <var>basedir</var> <var>uid</var> <var>url</var></dt> 
<dd>Requests an object and dumps it to stdout. This is a very low level command that is not very useful to you.</dd> 
<dt><code>announce</code> <var>basedir</var> <var>uid</var> <var>url</var></dt> 
<dd>Announces (boosts) a post via its URL.</dd> 
<dt><code>note</code> <var>basedir</var> <var>uid</var> <var>text</var> [file file ... [-r inReplyTo [-d YYYYmmddHHMMSS]]]</dt> 
<dd>Enqueues a Create + Note message to all followers. If the <var>text</var> argument is -e, the external editor defined by the EDITOR environment variable will be invoked to prepare a message; if it's - (a lonely hyphen), the post content will be read from stdin. The rest of command line arguments are treated as media files to be attached to the post. The LANG environment variable (if defined) is used as the post language. An optional URL to a Fediverse post, prefixed by -r, can be specified for this note to be a reply to. If a date in YYYYmmddHHMMSS format is followed by -d, the note is scheduled for that moment instead of immediately posted (this date must be in the same timezone the user has configured in the web UI).</dd> 
<dt><code>note_unlisted</code> <var>basedir</var> <var>uid</var> <var>text</var> [file file ... [-r inReplyTo [-d YYYYmmddHHMMSS]]]</dt> 
<dd>Like the previous one, but creates an &quot;unlisted&quot; (or &quot;quiet public&quot;) post.</dd> 
<dt><code>note_mention</code> <var>basedir</var> <var>uid</var> <var>text</var> [file file ... [-r inReplyTo [-d YYYYmmddHHMMSS]]]</dt> 
<dd>Like the previous one, but creates a post only for accounts mentioned in the post body.</dd> 
<dt><code>block</code> <var>basedir</var> <var>instance_url</var></dt> 
<dd>Blocks a full instance, given its URL or domain name. All subsequent incoming activities with identifiers from that instance will be immediately blocked without further inspection.</dd> 
<dt><code>unblock</code> <var>basedir</var> <var>instance_url</var></dt> 
<dd>Unblocks a previously blocked instance.</dd> 
<dt><code>verify_links</code> <var>basedir</var> <var>uid</var></dt> 
<dd>Verifies all links or account handles stored as metadata for the given user. This verification is done by downloading the link content and searching for a link back to the <code>snac</code> user url that also contains a rel=&quot;me&quot; attribute. These links are specially marked as verified in the user's public timeline and also via the Mastodon API.</dd> 
<dt><code>export_csv</code> <var>basedir</var> <var>uid</var></dt> 
<dd>Exports some account data as Mastodon-compatible CSV files. After executing this command, the following files will be written to the export/ subdirectory inside the user directory: bookmarks.csv, blocked_accounts.csv, lists.csv, and following_accounts.csv.</dd> 
<dt><code>export_posts</code> <var>basedir</var> <var>uid</var></dt> 
<dd>Exports all posts written by the user to the file outbox.json inside the export/ subdirectory inside the user directory. The format is compatible with the one generated by the equivalent option in Mastodon.</dd> 
<dt><code>alias</code> <var>basedir</var> <var>uid</var> <var>@account@remotehost</var></dt> 
<dd>Sets an account as an alias of this one. This is a necessary step to migrate an account to a remote Mastodon instance (see snac(8), section 'Migrating from snac to Mastodon').</dd> 
<dt><code>migrate</code> <var>basedir</var> <var>uid</var></dt> 
<dd>Starts a migration from this account to the one set as an alias (see snac(8), section 'Migrating from snac to Mastodon').</dd> 
<dt><code>import_csv</code> <var>basedir</var> <var>uid</var></dt> 
<dd>Imports CSV data files from a Mastodon export. This command expects the following files to be inside the import/ subdirectory of a user's directory inside the server base directory: bookmarks.csv, blocked_accounts.csv, lists.csv, and following_accounts.csv.</dd> 
<dt><code>state</code> <var>basedir</var></dt> 
<dd>Dumps the current state of the server and its threads. For example: <pre>server: comam.es (snac/2.45-dev)
uptime: 0:03:09:52
job fifo size (cur): 45
job fifo size (peak): 1532
thread #0 state: input
thread #1 state: input
thread #2 state: waiting
thread #3 state: waiting
thread #4 state: output
thread #5 state: output
thread #6 state: output
thread #7 state: waiting</pre> <p>The job fifo size values show the current and peak sizes of the in-memory job queue. The thread state can be: waiting (idle waiting for a job to be assigned), input or output (processing I/O packets) or stopped (not running, only to be seen while starting or stopping the server).</p> </dd> 
<dt><code>import_list</code> <var>basedir</var> <var>uid</var> <var>file</var></dt> 
<dd>Imports a Mastodon list in CSV format. The file must be stored inside the import/ subdirectory of a user's directory inside the server base directory. This option can be used to import &quot;Mastodon Follow Packs&quot;.</dd> 
<dt><code>import_block_list</code> <var>basedir</var> <var>uid</var> <var>file</var></dt> 
<dd>Imports a Mastodon list of accounts to be blocked in CSV format. The file must be stored inside the import/ subdirectory of a user's directory inside the server base directory.</dd> 
<dt><code>lists</code> <var>basedir</var> <var>uid</var></dt> 
<dd>Prints the name of the user created lists.</dd> 
<dt><code>list_members</code> <var>basedir</var> <var>uid</var> <var>name</var></dt> 
<dd>Prints the list of actors in the named list.</dd> 
<dt><code>list_create</code> <var>basedir</var> <var>uid</var> <var>name</var></dt> 
<dd>Creates a new list.</dd> 
<dt><code>list_remove</code> <var>basedir</var> <var>uid</var> <var>name</var></dt> 
<dd>Removes an existing list.</dd> 
<dt><code>list_add</code> <var>basedir</var> <var>uid</var> <var>name</var> <var>account</var></dt> 
<dd>Adds an account (by its @name@host handle or actor URL) to a list.</dd> 
<dt><code>list_del</code> <var>basedir</var> <var>uid</var> <var>name</var> <var>actor_url</var></dt> 
<dd>Deletes an actor (by its actor URL) from a list.</dd> 
<dt><code>top_ten</code> <var>basedir</var> <var>uid</var> [N]</dt> 
<dd>Returns the ids of the top ten (or top N) most popular posts (considering the sum of likes and boosts).</dd>
</dl> <h3>Migrating an account to/from Mastodon</h3>
<p>See snac(8) for details.</p> <h3>Using Mastodon-compatible apps</h3>
<p>Since version 2.27, <code>snac</code> includes support for the Mastodon API, so you can use Mastodon-compatible mobile and desktop applications to access your account. Given a correctly configured server, the usage of these programs should be straightforward. Please take note that they will show your timeline in a 'Mastodon fashion' (i.e., as a plain list of posts), so you will lose the fancy, nested thread post display with the most active threads at the top that the web interface of <code>snac</code> provides.</p> <h3>Implementing post bots</h3>
<p><code>snac</code> makes very easy to post messages in a non-interactive manner. This example posts a string:</p> <pre>uptime | snac note $SNAC_BASEDIR $SNAC_USER -</pre> <p>You can setup a line like this from a <a href="/docs/linux/man/5-crontab/">crontab</a>(5) or similar. Take note that you need a) command-line access to the same machine that hosts the <code>snac</code> instance, and b) write permissions to the storage directories and files.</p>
<p>You can also post non-interactively using the Mastodon API and a command-line http tool like <a href="/docs/linux/man/1-curl/">curl</a>(1) or similar. This has the advantage that you can do it remotely from any host, anywhere; the only thing you need is an API Token. This is an example:</p> <pre>curl -X POST https://$SNAC_HOST/api/v1/statuses \
--header &quot;Authorization: Bearer ${TOKEN}&quot; -d &quot;status=$(uptime)&quot;</pre> <p>You can obtain an API Token by connecting to the following URL:</p> <pre>https://$SNAC_HOST/oauth/x-snac-get-token</pre> <h3>Webhook for notifications</h3>
<p>Since version 2.78, users can set the URL to a webhook that will receive an HTTP POST with every notification (in JSON format). This can be used to implement some automation whenever a new activity happens, like autorepliers, chatbots, interactive textual games or whatever. The examples/ subdirectory contains a tiny Python program that implements an auto-follower for every new follow. The JSON notification object includes the following data:</p> <dl> 
<dt>id</dt> 
<dd>a unique notification identifier</dd> 
<dt>actor</dt> 
<dd>the origin actor id</dd> 
<dt>target</dt> 
<dd>the target actor id</dd> 
<dt>date</dt> 
<dd>the notification date</dd> 
<dt>msg</dt> 
<dd>the full ActivityPub action JSON object</dd> 
<dt>objid</dt> 
<dd>the object identifier (extracted from msg, may be null)</dd> 
<dt>type</dt> 
<dd>the action type (extracted from msg)</dd> 
<dt>utype</dt> 
<dd>the action subtype (extracted from msg, may be null)</dd> 
<dt>uid</dt> 
<dd>the user identifier (account name)</dd> 
<dt>basedir</dt> 
<dd>the server base directory</dd> 
<dt>baseurl</dt> 
<dd>the server base URL</dd> 
<dt>account</dt> 
<dd>the origin actor object</dd> 
<dt>reply</dt> 
<dd>the activity this post is a reply to (may not exist)</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>SNAC_BASEDIR</dt> 
<dd>This optional environment variable can be set to the base directory of your installation; if set, you don't have to add the base directory as an argument to command-line operations. This may prove useful if you only have one <code>snac</code> instance in your system (which is probably your case).</dd> 
<dt><code>DEBUG</code></dt> 
<dd>Overrides the debugging level from the server 'dbglevel' configuration variable. Set it to an integer value. The higher, the deeper in meaningless verbiage you'll find yourself into.</dd> 
<dt><code>EDITOR</code></dt> 
<dd>The user-preferred interactive text editor to prepare notes.</dd> 
<dt><code>LANG</code></dt> 
<dd>The language of the post when sending notes from the command line.</dd>
</dl> <h2>SEE ALSO</h2>
<p>snac(5), snac(8)</p> <h2>AUTHORS</h2>
<p>grunfink <a href="https://comam.es/snac/grunfink">@grunfink@comam.es</a></p> <h2>LICENSE</h2>
<p>See the LICENSE file for details.</p> <h2>CAVEATS</h2>
<p>Use the Fediverse sparingly. Don't fear the MUTE button.</p> <h2>BUGS</h2>
<p>Probably many. Some issues may be even documented in the TODO.md file.</p>

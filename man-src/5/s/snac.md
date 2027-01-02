---
title: "snac(5)"
name: "snac"
section: "5"
letter: "s"
url: "/docs/linux/man/5-snac/"
description: "snac – message formatting and file format documentation"
---

<p><code>snac</code> – message formatting and file format documentation</p> <h2>DESCRIPTION</h2>
<p>The <code>snac</code> daemon processes messages from other servers in the Fediverse using the ActivityPub protocol.</p>
<p>This manual describes the allowed formatting of note messages and the disk storage layout of <code>snac</code> server and user data. For the operation manual, see snac(1). For the administration manual, see snac(8).</p> <h3>Message Formatting</h3>
<p>Message notes respect the entered new line breaks rigorously. A special subset of Markdown is allowed, including:</p>
<dl> 
<dt>bold</dt> 
<dd>**text between two pairs of asterisks**</dd> 
<dt>italic</dt> 
<dd>*text between a pair of asterisks*</dd> 
<dt>strikethrough text</dt> 
<dd>~~text between two pairs of tildes~~</dd> 
<dt>underlined text</dt> 
<dd>__text between two pairs of underscores__</dd> 
<dt>code</dt> 
<dd>Text `between backticks` is formatted as code. <pre>```
/* text between lines starting with three backticks is preformatted */
int main(int argc, char *argv[])
{
    return 0;
}

```</pre> </dd> 
<dt>links</dt> 
<dd>Standalone URLs are converted to links. Also, from version 2.54, markdown-style links in the form of [link label](url) are also supported.</dd> 
<dt>attached images</dt> 
<dd>Standalone URLs for which the final extension is recognized as an image (.jpg, .gif, .png, etc), are converted to ActivityPub image attachments. Also, from version 2.57, markdown-style image links in the form of ![alt text](image url) are also supported.</dd> 
<dt>line separators</dt> 
<dd>Horizontal rules can be inserted by typing three minus symbols alone in a line.</dd> 
<dt>quoted text</dt> 
<dd>Lines starting with &gt; (blockquotes).</dd> 
<dt>bullet points</dt> 
<dd>Lines starting with an asterisk or hyphen, plus a space (unsorted lists).</dd> 
<dt>headers</dt> 
<dd>One, two or three # at the beginning of a line plus a space plus some text are converted to HTML headers.</dd> 
<dt>user mentions</dt> 
<dd>Strings in the format @user@host are requested using the Webfinger protocol and converted to links and mentions if something reasonable is found.</dd> 
<dt>emoticons /emojis / smileys / silly symbols</dt> 
<dd>(Note: from version 2.51, these symbols are configurable by the instance administrator, so the available ones may differ). <p>The following traditional ASCII emoticons or special strings are converted to related emojis:</p> <pre>:-) :-D X-D ;-) B-) :-( :-* &lt;3 :-/ 8-o
%-) :_( :-| &gt;:-( :facepalm: :shrug: :shrug2:
:eyeroll: :beer: :beers: :munch: :thumb:</pre> </dd>
</dl> <h3>Accepted HTML</h3>
<p>All HTML tags in entries are neutered except the following ones:</p> <pre>a p br blockquote ul ol li cite small h2 h3
span i b u s pre code em strong hr img del</pre> <h3>Disk Layout</h3>
<p>This section documents version 2.7 of the disk storage layout.</p>
<p>The base directory contains the following files and folders:</p>
<dl> 
<dt>server.json</dt> 
<dd>Server configuration.</dd> 
<dt>user/</dt> 
<dd>Directory holding user subdirectories.</dd> 
<dt>object/</dt> 
<dd>Directory holding the ActivityPub objects. Filenames are hashes of each message Id, stored in subdirectories starting with the first two letters of the hash.</dd> 
<dt>queue/</dt> 
<dd>This directory contains the global queue of input/output messages as JSON files. File names contain timestamps that indicate when the message will be sent. Messages not accepted by their respective servers will be re-enqueued for later retransmission until a maximum number of retries is reached, then discarded.</dd> 
<dt>inbox/</dt> 
<dd>Directory storing collected inbox URLs from other instances.</dd> 
<dt>archive/</dt> 
<dd>If this directory exists, all input and output messages are logged inside it, including HTTP headers. Only useful for debugging. May grow to enormous sizes.</dd> 
<dt>error/</dt> 
<dd>If this directory exists, HTTP signature check error headers are logged here. Only useful for debugging.</dd> 
<dt>log/</dt> 
<dd>If this directory exists, log messages are also stored there in daily files.</dd> 
<dt>app/</dt> 
<dd>This directory stores Mastodon API apps.</dd> 
<dt>token/</dt> 
<dd>This directory stores Mastodon API tokens.</dd> 
<dt>style.css</dt> 
<dd>The server-wide CSS. The content of this file is inserted into the HTML output unless a user-specific one exist in the user's static/ folder.</dd> 
<dt>greeting.html</dt> 
<dd>This file is served when the server base URL is requested from a web browser. See snac(8) for more information about the customization options.</dd> 
<dt>public.idx</dt> 
<dd>This file contains the list of public posts from all users in the server.</dd> 
<dt>filter_reject.txt</dt> 
<dd>This (optional) file contains a list of regular expressions, one per line, to be applied to the content of all incoming posts; if any of them match, the post is rejected. This brings the flexibility and destruction power of regular expressions to your Fediverse experience. To be used wisely (see snac(8) for more information).</dd> 
<dt>announcement.txt</dt> 
<dd>If this file is present, an announcement will be shown to logged in users on every page with its contents. It is also available through the Mastodon API. Users can dismiss the announcement, which works by storing the modification time in the &quot;last_announcement&quot; field of the user.json file. When the file is modified, the announcement will then reappear. It can contain only text and will be ignored if it has more than 2048 bytes.</dd> 
<dt>server.pid</dt> 
<dd>This file stores the server PID in a single text line.</dd>
</dl>
<p>Each user directory is a subdirectory of BASEDIR/user/, has the user id as name and contains the following subdirectories and files:</p>
<dl> 
<dt>user.json</dt> 
<dd>User configuration file.</dd> 
<dt>user_o.json</dt> 
<dd>User configuration override file. This file is intended for administrators to override some user preferences. For current version, the fields that can be overridden are 'purge_days' and 'email'.</dd> 
<dt>key.json</dt> 
<dd>Secret/public key PEM data.</dd> 
<dt>followers.idx</dt> 
<dd>This file contains the list of followers as a list of hashed object identifiers.</dd> 
<dt>followers/</dt> 
<dd>This directory stores hard links to the actor objects in the object storage.</dd> 
<dt>following/</dt> 
<dd>This directory stores the users being followed as hard links to the 'Follow' or 'Accept' objects in the object storage. File names are the hashes of each actor Id.</dd> 
<dt>pending/</dt> 
<dd>This directory stores following requests not yet confirmed nor rejected.</dd> 
<dt>private/</dt> 
<dd>This directory stores hard links to the timeline entries in the object storage.</dd> 
<dt>private.idx</dt> 
<dd>This file contains the list of timeline entries as a list of hashed object identifiers.</dd> 
<dt>public/</dt> 
<dd>This directory stores hard links to the public timeline entries in the object storage.</dd> 
<dt>public.idx</dt> 
<dd>This file contains the list of public timeline entries as a list of hashed object identifiers.</dd> 
<dt>pinned/</dt> 
<dd>This directory stores hard links to pinned posts.</dd> 
<dt>pinned.idx</dt> 
<dd>This file contains the list of pinned posts as a list of hashed object identifiers.</dd> 
<dt>bookmark/</dt> 
<dd>This directory stores hard links to bookmarked posts.</dd> 
<dt>bookmark.idx</dt> 
<dd>This file contains the list of pinned posts as a list of hashed object identifiers.</dd> 
<dt>draft/</dt> 
<dd>This directory stores post drafts.</dd> 
<dt>draft.idx</dt> 
<dd>This file contains the list of drafts as a list of hashed object identifiers.</dd> 
<dt>muted/</dt> 
<dd>This directory contains files which names are hashes of muted actors. The content is a line containing the actor URL. Messages from these actors will be ignored on input and not shown in any timeline.</dd> 
<dt>hidden/</dt> 
<dd>This directory contains references to the hidden timeline entries.</dd> 
<dt>limited/</dt> 
<dd>This directory contains references to the actor URLs for limited users (those being followed but with their boosts blocked).</dd> 
<dt>queue/</dt> 
<dd>This directory contains the output queue of messages generated by the user as JSON files. File names contain timestamps that indicate when the message will be sent. Messages not accepted by their respective servers will be re-enqueued for later retransmission until a maximum number of retries is reached, then discarded.</dd> 
<dt>static/</dt> 
<dd>Files in this directory are served as-is when requested from the https://HOST/USER/s/... URL path. A special file named style.css can contain user-specific CSS code to be inserted into the HTML of the web interface.</dd> 
<dt>history/</dt> 
<dd>This directory contains generated HTML files. They may be snapshots of the local timeline in previous months or other cached data.</dd> 
<dt>export/</dt> 
<dd>This directory will contain exported data in Mastodon-compatible CSV format after executing the 'export_csv' command-line operation.</dd> 
<dt>import/</dt> 
<dd>Mastodon-compatible CSV files must be copied into this directory to use any of the importing functions.</dd>
</dl> <h2>SEE ALSO</h2>
<p>snac(1), snac(8)</p> <h2>AUTHORS</h2>
<p>grunfink <a href="https://comam.es/snac/grunfink">@grunfink@comam.es</a></p> <h2>LICENSE</h2>
<p>See the LICENSE file for details.</p>

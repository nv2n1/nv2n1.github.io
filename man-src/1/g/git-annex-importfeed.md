---
title: "git-annex-importfeed(1)"
name: "git-annex-importfeed"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-importfeed/"
description: "git-annex-importfeed – import files from podcast feeds"
---

<p>git-annex-importfeed – import files from podcast feeds</p> <h2>SYNOPSIS</h2>
<pre><code>git annex importfeed [url ...]</code></pre><h2>DESCRIPTION</h2>
<p>Imports the contents of podcasts and other rss and atom feeds. Only downloads files whose content has not already been added to the repository before, so you can delete, rename, etc the resulting files and repeated runs won't duplicate them.</p>
<p>When <b>yt-dlp</b> is installed, it can be used to download links in the feed. This allows importing e.g., YouTube playlists. (However, this is disabled by default as it can be a security risk. See the documentation of annex.security.allowed-ip-addresses in <a href="/docs/linux/man/1-git-annex/">git-annex</a>(1) for details.)</p>
<p>To make the import process add metadata to the imported files from the feed, <b>git config annex.genmetadata true</b></p>
<p>By default, the downloaded files are put in a directory with the title of the feed, and files are named based on the title of the item in the feed. This can be changed using the --template option.</p>
<p>Existing files are not overwritten by this command. If &quot;some feed/foo.mp3&quot; already exists, it will instead write to &quot;some feed/2_foo.mp3&quot; (or 3, 4, etc). Sometimes a feed will change an item's url, resulting in the new url being downloaded to such a filename.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--force</b></dt> 
 
 
<dd>Force downloading items it's seen before.</dd> 
<dt><b>--fast</b>, <b>--relaxed</b>, <b>--verifiable</b>, <b>--raw</b>, <b>--raw-except</b></dt> 
<dd>These options behave the same as when using git-annex-addurl(1).</dd> 
<dt><b>--fast</b></dt> 
<dd>Avoid immediately downloading urls. The url is still checked (via HEAD) to verify that it exists, and to get its size if possible.</dd> 
<dt><b>--relaxed</b></dt> 
<dd>Don't immediately download urls, and avoid storing the size of the url's content. This makes git-annex accept whatever content is there at a future point.</dd> 
<dt><b>--raw</b></dt> 
<dd>Prevent special handling of urls by yt-dlp, bittorrent, and other special remotes. This will for example, make importfeed download a .torrent file and not the contents it points to.</dd> 
<dt><b>--no-raw</b></dt> 
<dd>Require content pointed to by the url to be downloaded using yt-dlp or a special remote, rather than the raw content of the url. if that cannot be done, the import will fail, and the next import of the feed will retry.</dd> 
<dt><b>--scrape</b></dt> 
<dd>Rather than downloading the url and parsing it as a rss/atom feed to find files to import, uses yt-dlp to screen scrape the equivilant of a feed, and imports what it found.</dd> 
<dt><b>--template</b></dt> 
<dd>Controls where the files are stored.</dd> 
 
<dd>The default template is '${feedtitle}/${itemtitle}${extension}'</dd> 
 
<dd>The available variables in the template include these that are information about the feed: feedtitle, feedauthor, feedurl</dd> 
 
<dd>And these that are information about individual items in the feed: itemtitle, itemauthor, itemsummary, itemdescription, itemrights, itemid.</dd> 
 
<dd>Also, title is itemtitle but falls back to feedtitle if the item has no title, and author is itemauthor but falls back to feedauthor.</dd> 
 
<dd>(All of the above are also added as metadata when annex.genmetadata is set.)</dd> 
 
<dd>The extension variable is the extension of the file in the feed, or sometimes &quot;.m&quot; if no extension can be determined.</dd> 
 
<dd>The template also has some variables for when an item was published.</dd> 
 
<dd>itempubyear (YYYY), itempubmonth (MM), itempubday (DD), itempubhour (HH), itempubminute (MM), itempubsecond (SS), itempubdate (YYYY-MM-DD or if the feed's date cannot be parsed, the raw value from the feed).</dd> 
 
<dd>(These use the UTC time zone, not the local time zone.)</dd> 
<dt><b>--no-check-gitignore</b></dt> 
<dd>By default, gitignores are honored and it will refuse to download an url to a file that would be ignored. This makes such files be added despite any ignores.</dd> 
<dt><b>--jobs=N</b> <b>-JN</b></dt> 
<dd>Runs multiple downloads parallel. For example: <b>-J4</b></dd> 
 
<dd>Setting this to &quot;cpus&quot; will run one job per CPU core.</dd> 
<dt><b>--backend</b></dt> 
<dd>Specifies which key-value backend to use.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-progress</b></dt> 
<dd>Include progress objects in JSON output.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-addurl(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>

---
title: "git-annex-addurl(1)"
name: "git-annex-addurl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-addurl/"
description: "git-annex-addurl – add urls to annex"
---

<p>git-annex-addurl – add urls to annex</p> <h2>SYNOPSIS</h2>
<pre><code>git annex addurl [url ...]</code></pre><h2>DESCRIPTION</h2>
<p>Downloads each url to its own file, which is added to the annex.</p>
<p>When <b>yt-dlp</b> is installed, it can be used to check for a video embedded in a web page at the url, and that is added to the annex instead. (However, this is disabled by default as it can be a security risk. See the documentation of annex.security.allowed-ip-addresses in <a href="/docs/linux/man/1-git-annex/">git-annex</a>(1) for details.)</p>
<p>Special remotes can add other special handling of particular urls. For example, the bittorrent special remotes makes urls to torrent files (including magnet links) download the content of the torrent, using <b>aria2c</b>.</p>
<p>Normally the filename is based on the full url, so will look like &quot;www.example.com_dir_subdir_bigfile&quot;. In some cases, addurl is able to come up with a better filename based on other information. Options can also be used to get better filenames.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--fast</b></dt> 
 
 
<dd>Avoid immediately downloading the url. The url is still checked (via HEAD) to verify that it exists, and to get its size if possible.</dd> 
<dt><b>--relaxed</b></dt> 
<dd>Don't immediately download the url, and avoid storing the size of the url's content. This makes git-annex accept whatever content is there at a future point.</dd> 
 
<dd>This is the fastest option, but it still has to access the network to check if the url contains embedded media. When adding large numbers of urls, using <b>--relaxed --raw</b> is much faster.</dd> 
<dt><b>--verifiable</b> <b>-V</b></dt> 
<dd>This can be used with the <b>--fast</b> or <b>--relaxed</b> option. It improves the safety of the resulting annexed file, by letting its content be verified with a checksum when it is transferred between git-annex repositories, as well as by things like <b>git-annex fsck</b>.</dd> 
 
<dd>When used with --relaxed, content from the web special remote will always be accepted, even if it has changed, and the checksum recorded for later verification.</dd> 
 
<dd>When used with --fast, the checksum is recorded the first time the content is downloaded from the web special remote. Once a checksum has been recorded, subsequent downloads from the web special remote must have the same checksum.</dd> 
 
<dd>When addurl was used without this option before, the file it added can be converted to be verifiable by migrating it to the VURL backend. For example: <b>git-annex migrate foo --backend=VURL</b></dd> 
<dt><b>--raw</b></dt> 
<dd>Prevent special handling of urls by yt-dlp, and by bittorrent and other special remotes. This will for example, make addurl download the .torrent file and not the contents it points to.</dd> 
<dt><b>--no-raw</b></dt> 
<dd>Require content pointed to by the url to be downloaded using yt-dlp or a special remote, rather than the raw content of the url. if that cannot be done, the add will fail.</dd> 
<dt><b>--raw-except=remote</b></dt> 
<dd>Prevent special handling of urls by all special remotes except for the specified one. To allow special handling only by yt-dlp, use <b>--raw-except=web</b>.</dd> 
<dt><b>--file=name</b></dt> 
<dd>Use with a filename that does not yet exist to add a new file with the specified name and the content downloaded from the url.</dd> 
 
<dd>If the file already exists, addurl will record that it can be downloaded from the specified url(s).</dd> 
<dt><b>--preserve-filename</b></dt> 
<dd>When the web server (or torrent, etc) provides a filename, use it as-is, avoiding sanitizing unusual characters, or truncating it to length, or any other modifications.</dd> 
 
<dd>git-annex will still check the filename for safety, and if the filename has a security problem such as path traversal or a control character, it will refuse to add it.</dd> 
<dt><b>--pathdepth=N</b></dt> 
<dd>Rather than basing the filename on the whole url, this causes a path to be constructed, starting at the specified depth within the path of the url.</dd> 
 
<dd>For example, adding the url http://www.example.com/dir/subdir/bigfile with <b>--pathdepth=1</b> will use &quot;dir/subdir/bigfile&quot;, while <b>--pathdepth=3</b> will use &quot;bigfile&quot;.</dd> 
 
<dd>It can also be negative; <b>--pathdepth=-2</b> will use the last two parts of the url.</dd> 
<dt><b>--prefix=foo</b> <b>--suffix=bar</b></dt> 
<dd>Use to adjust the filenames that are created by addurl. For example, <b>--suffix=.mp3</b> can be used to add an extension to the file.</dd> 
<dt><b>--no-check-gitignore</b></dt> 
<dd>By default, gitignores are honored and it will refuse to download an url to a file that would be ignored. This makes such files be added despite any ignores.</dd> 
<dt><b>--jobs=N</b> <b>-JN</b></dt> 
<dd>Enables parallel downloads when multiple urls are being added. For example: <b>-J4</b></dd> 
 
<dd>Setting this to &quot;cpus&quot; will run one job per CPU core.</dd> 
<dt><b>--batch</b></dt> 
<dd>Enables batch mode, in which lines containing urls to add are read from stdin.</dd> 
<dt><b>-z</b></dt> 
<dd>Makes the <b>--batch</b> input be delimited by nulls instead of the usual newlines.</dd> 
<dt><b>--with-files</b></dt> 
<dd>When batch mode is enabled, makes it parse lines of the form: &quot;$url $file&quot;</dd> 
 
<dd>That adds the specified url to the specified file, downloading its content if the file does not yet exist; the same as <b>git annex addurl $url --file $file</b></dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-progress</b></dt> 
<dd>Include progress objects in JSON output.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt><b>--backend</b></dt> 
<dd>Specifies which key-value backend to use.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>CAVEATS</h2>
<p>If annex.largefiles is configured, and does not match a file, git annex addurl will add the non-large file directly to the git repository, instead of to the annex. However, this is not done when --fast or --relaxed is used.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-rmurl(1)</p>
<p>git-annex-registerurl(1)</p>
<p>git-annex-importfeed(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>

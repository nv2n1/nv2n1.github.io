---
title: "vf1(1)"
name: "vf1"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vf1/"
description: "vf1 – command line gopher client"
---

<p><code>vf1</code> – command line gopher client</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>vf1</code></td> <td>[<code>-h</code>] [<code>--bookmarks</code>] [<code>--debug</code>] [<code>--download</code>] [<code>--output</code> <var>filename</var>] [<code>--tls</code>] [<code>--version</code>] [<var>url ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>vf1</code> is an interactive command line gopher client. It presents a prompt to the user, who can then enter commands to perform actions.</p>
<p>Only a small number of commands are needed to get around, and most of them can be abbreviated to one or two chars, so with practice very quick navigation of gopherspace is possible. See the COMMANDS section for more details.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Display a short help message and exit.</dd> 
<dt><code>--bookmarks</code></dt> 
<dd>Immediately navigate to bookmarks upon starting.</dd> 
<dt><code>--debug</code></dt> 
<dd>Start with debug mode enabled.</dd> 
<dt><code>-dl</code>, <code>--download</code></dt> 
<dd>Download a single URL and quit.</dd> 
<dt><code>--output</code></dt> 
<dd>Filename to save --download URL to.</dd> 
<dt><code>--tls</code></dt> 
<dd>Start in TLS mode. See the TLS MODE section for more details.</dd> 
<dt><code>--version</code></dt> 
<dd>Display version information and quit.</dd> 
<dt><var>url ...</var></dt> 
<dd>The Gopher URL(s) to open. If more than one URL is provided, these are queued in a <code>tour</code>.</dd>
</dl> <h2>COMMANDS</h2>
<p>All <code>vf1</code> commands are listed below. Most commands operate on an implicit operand from the very limited internal state which <code>vf1</code> maintains.</p>
<p>This state includes the “lookup,” which is a list of items (locations) in Gopherspace with numeric indices attached. Indices begin from 1. Upon startup, the lookup is empty. Whenever a gopher menu is visited, the contents of that menu become the contents of the lookup, replacing any previous contents. Some commands, such as <code>search</code>, <code>history</code>, or <code>links</code> overwrite the lookup with their results. At any time, the lookup can be reset to the contents of the most recently visited gopher menu with the <code>ls</code> command.</p>
<p>In addition to the lookup, <code>vf1</code> is aware of exactly one active item (the item the user is currently viewing). Usually, the active item is one of the items in the lookup, and if so <code>vf1</code> knows its index.</p>
<p>Most <code>vf1</code> commands operate on either the lookup, or the active item.</p>
<p>In addition to the commands listed below, users can enter a numeric index. <code>vf1</code> will then navigate to the corresponding item in the lookup, and that item will become the active item.</p>
<dl> 
<dt><code>a</code>, <code>add</code></dt> 
<dd>Add the URL of the current item to the bookmarks menu.</dd> 
<dt><code>b</code>, <code>back</code></dt> 
<dd>Go back to the previous item in the history.</dd> 
<dt><code>bb</code>, <code>blackbox</code></dt> 
<dd>Display contents of flight recorder, showing statistics for the current gopher browsing session.</dd> 
<dt><code>bm</code>, <code>book</code>, <code>bookmarks</code></dt> 
<dd>Show the current bookmarks menu.</dd> 
<dt><code>cat</code></dt> 
<dd>Process the text of the current item with the <a href="/docs/linux/man/1-cat/">cat</a>(1) command.</dd> 
<dt><code>exit</code></dt> 
<dd>Exit VF-1.</dd> 
<dt><code>/</code>, <code>fi</code>, <code>filter</code> <var>pattern</var></dt> 
<dd>Filter lookup for items whose name matches a pattern (case insensitive). Go forward to the next item in the history.</dd> 
<dt><code>fo</code>, <code>fold</code></dt> 
<dd>Process the text of the current item with the <a href="/docs/linux/man/1-fold/">fold</a>(1) command, wrapping lines at 70 characters.</dd> 
<dt><code>f</code>, <code>forward</code></dt> 
<dd>Go forward to the next item in the history.</dd> 
<dt><code>g</code>, <code>go</code> <var>url</var> | <var>mark</var></dt> 
<dd>Visit a gopher URL or marked item, making it the active item.</dd> 
<dt><code>handler</code> [<var>mimetype</var> <var>program</var>]</dt> 
<dd>List or set handlers for different MIME types. See HANDLERS section below for more details.</dd> 
<dt><code>help</code> [<var>command</var>]</dt> 
<dd>Display help information for a command, or list all commands with help information available.</dd> 
<dt><code>h</code>, <code>hist</code>, <code>history</code></dt> 
<dd>Display the history.</dd> 
<dt><code>l</code>, <code>less</code></dt> 
<dd>Process the text of the current item with the <a href="/docs/linux/man/1-less/">less</a>(1) command.</dd> 
<dt><code>li</code>, <code>links</code></dt> 
<dd>Extract URLs from the text of the current item, and populate the lookup with them.</dd> 
<dt><code>ls</code> [-l]</dt> 
<dd>Set the lookup to the contents of the most recently visited gopher menu and then list the lookup's contents. If invoked as <code>ls -l</code> the listing will include the URL of each menu item.</dd> 
<dt><code>m</code>, <code>mark</code> <var>mark</var></dt> 
<dd>Mark the current item with a single letter. This letter can then be passed to the <code>go</code> command to return to the current item later. Lists all defined marks when no argument is given.</dd> 
<dt><code>n</code>, <code>next</code></dt> 
<dd>Go to the item which is after the current item in the lookup.</dd> 
<dt><code>p</code>, <code>prev, previous</code></dt> 
<dd>Go to the item which is before the current item in the lookup.</dd> 
<dt><code>q</code>, <code>quit</code></dt> 
<dd>Exit VF-1.</dd> 
<dt><code>r</code>, <code>reload</code></dt> 
<dd>Reload the current item.</dd> 
<dt><code>root</code></dt> 
<dd>Visit the root gopher item of the server hosting the current item.</dd> 
<dt><code>s</code>, <code>save</code> [<var>n</var>] [<var>filename</var>]</dt> 
<dd>Save an item to the filesystem. <code>save</code> saves the current item with an automagic filename derived from its gopher selector. <code>save</code> <code>filename</code> saves the current item with the specified filename. <code>save</code> <code>n</code> saves the item at lookup index n with an automagic filename. <code>save</code> <code>n</code> <code>filename</code> saves the item at lookup index n with the specified filename.</dd> 
<dt><code>se</code>, <code>search</code> <var>query</var></dt> 
<dd>Submit a search query to the configured search URL. See the SETTINGS section below for details on setting a custom search URL.</dd> 
<dt><code>set</code> [<var>option</var> [<var>value</var>]]</dt> 
<dd>Change the value of a setting, or view its current value. Shows all current value options if no arguments are given. See the SETTINGS section below for more details.</dd> 
<dt><code>tls</code></dt> 
<dd>Toggle TLS mode on or off. See the TLS MODE section for more details.</dd> 
<dt><code>t</code>, <code>tour</code> [<var>item ...</var> | <var>ls</var> | <var>clear</var>]</dt> 
<dd>Visit the next item in, or add an item to, the “tour” - a FIFO queue of gopher items. If no arguments are provided, the next item in the tour is visited. Items from the lookup can be added with a list of indices like <code>tour</code> <code>1 2 3 4</code>, or consecutive ranges like <code>tour</code> <code>1-4</code>. All items in the lookup can be added with <code>tour</code> <code>*</code>. Items not in the lookup can be added by their URL with <code>tour</code> <var>url</var>. The current tour queue can be listed with <code>tour</code> <code>ls</code> and scrubbed with <code>tour</code> <code>clear</code>.</dd> 
<dt><code>up</code>, <code>u</code></dt> 
<dd>Go up one directory in the path.</dd> 
<dt><code>url</code></dt> 
<dd>Show the URL of the current item.</dd> 
<dt><code>user</code></dt> 
<dd>Go to the top of the user directory hosting the current item, i.e. jump from <a href="gopher://host/0/~user/some/deep/directory/file">gopher://host/0/~user/some/deep/directory/file</a> to <a href="gopher://host/1/~user/">gopher://host/1/~user/</a>.</dd> 
<dt><code>v</code>, <code>veronica</code> <var>query</var></dt> 
<dd>Submit a search query to the Veronica 2 search engine.</dd>
</dl> <h2>HANDLERS</h2>
<p><code>vf1</code> uses external programs as “handlers” to present different gopherspace content to the user. Even when visiting a plain text file with item type 0, <code>vf1</code> uses (by default) the unix command <a href="/docs/linux/man/1-cat/">cat</a>(1) to display that file on the screen, rather than using a Python <code>print</code>() call. Users have full control over which external programs are used for different content, so the user experience can be customised to taste.</p>
<p>Handlers are assigned on the basis of MIME types. The gopher protocol has no concept of MIME type, so <code>vf1</code> assigns each item a MIME type itself in the manner described in the section MIME type assignment below.</p>
<p>A list of the current handler assignments can be viewed at any time by running the <code>handler</code> command. The default handlers that ship with <code>vf1</code> are:</p>
<table> <tr> <td><b>MIME type</b></td> <td><b>handler</b></td> </tr> <tr> <td>application/pdf:</td> <td>xpdf %s</td> </tr> <tr> <td>audio/mpeg:</td> <td>mpg123 %s</td> </tr> <tr> <td>audio/ogg:</td> <td>ogg123 %s</td> </tr> <tr> <td>image/*:</td> <td>feh %s</td> </tr> <tr> <td>text/*:</td> <td>Ta cat %s</td> </tr> <tr> <td>text/html:</td> <td>lynx -dump -force_html %s</td> </tr>
</table>
<p>The <code>handler</code> command can be used to change these handlers, or set handlers for new MIME types. For example, users who prefer <a href="/docs/linux/man/1-w3m/">w3m</a>(1) over <a href="/docs/linux/man/1-lynx/">lynx</a>(1) for handling HTML content could run:</p>

<p><code>VF-1&gt; handler text/html w3m -dump %s</code></p>
<p>The specified handler will be run as a shell command, with the temporary file containing the content of the current gopher item replacing any occurrences of %s. Pipe syntax can be used to pass gopher content through multiple text filters to achieve the desired appearance.</p>
<p>The ‘<code>*</code>’ wildcard can be used when specifying handler MIME types, e.g. ‘<code>image/*</code>’ allows using a single program to handle any kind of image. Handlers without wildcards take precedence over handlers with wildcards. In other words, if one handler is specified for ‘<code>image/jpeg</code>’ and a different handler for ‘<code>image/*</code>’, the ‘<code>image/jpeg</code>’ handler will be used for JPEGs and the ‘<code>image/*</code>’ handler will be used for all other images.</p> <h3>MIME type assignment</h3>
<p><code>vf1</code> assigns MIME types to gopher items as follows:</p>
<ul> <li>Item types 0 and 1 are assigned MIME type ‘<code>text/plain</code>’</li> <li>Item type h is assigned MIME type ‘<code>text/html</code>’</li> <li>Item type g is assigned MIME type ‘<code>image/gif</code>’</li>
</ul>
<p>For all other item types, <code>vf1</code> attempts to guess a MIME type from the file extension of the last component of the selector, using the ‘<code>mimetypes</code>’ module from the Python standard library. This usually results in a reliable identification assuming the file has an extension and the author of the gopher content is not being deliberately deceptive.</p>
<p>If the selector has no file extension, or the extension is not recognised by the ‘<code>itemtypes</code>’ module, <code>vf1</code> will use the unix program <a href="/docs/linux/man/1-file/">file</a>(1) to attempt to guess a MIME type by actually inspecting the content of the file.</p>
<p>In accordance with the idea that gopher item types, which are a standard part of the protocol, should take precedence over any other attempt at inferring MIME type, which is not a standard part of the protocol, if an item in gopherspace is listed with itemtype ‘<code>I</code>’ or ‘<code>s</code>’ and one of the above methods returns a MIME type which does not begin with ‘<code>image/</code>’ or ‘<code>sound/</code>’ respectively, <code>vf1</code> will default to ‘<code>image/jpeg</code>’ or ‘<code>audio/mpeg</code>’ respectively. This should only happen in highly unusual circumstances and suggests a poorly or maliciously configured gopher server.</p> <h2>TEXT ENCODING</h2>
<p><code>vf1</code> attempts to decode the content received for any text-based item types (e.g. 0, 1, 7, h) as UTF-8. Most content in gopherspace is ASCII-encoded, and since UTF-8 is backward compatible with ASCII, this will generally “just work”. If the received content <i>cannot</i> be decoded as UTF-8, one of two possible things will happen:</p>
<p>If the ‘<code>chardet</code>’ Python module is installed, <code>vf1</code> will use it to attempt to automatically detect the encoding used and decode the text appropriately. Note that pip etc. will not install ‘<code>chardet</code>’ automatically when installing <code>vf1</code>, as <code>vf1</code> does not formally depend on ‘<code>chardet</code>’. It uses it opportunistically, so that it can still be easily installed and used on systems where ‘<code>chardet</code>’ is not or cannot be installed.</p>
<p>If ‘<code>chardet</code>’ is not installed, or if ‘<code>chardet</code>’ cannot identify an encoding with confidence exceeding 0.5, <code>vf1</code> will attempt to fall back to a single, user-specified alternative encoding. This encoding can be set as follows:</p>

<p><code>VF-1&gt; set encoding koi8-r</code></p>
<p>The default fall back encoding is iso-8559-1, which is used by the popular gopher site <a href="floodgap.com">floodgap.com</a>. Users who routinely visit gopher sites encoded with some other encoding may consider using an RC file (see below) to automatically set the alternative encoding at start up.</p> <h2>TLS MODE</h2>
<p><code>vf1</code> supports TLS connections. This is an experimental feature, and TLS connections are not supported by the majority of gopher servers. As such, TLS support must be explicitly activated by using the <code>tls</code> command to enable TLS mode (aka &quot;Battloid mode&quot;). When TLS mode is enabled, <i>all</i> gopher requests will be made over TLS, so most requests will fail when a connection to the server cannot be established. TLS mode must be explicitly deactivated to resume browsing unencrypted gopherspace.</p> <h2>SETTINGS</h2>
<p>The following miscellaneous settings can be adjusted with the <code>set</code> command.</p>
<dl> 
<dt><code>color_menus</code></dt> 
<dd>If set to true, items in gopher menus will be color coded according to item type, using ANSI escape codes. Default value is false.</dd> 
<dt><code>debug</code></dt> 
<dd>If set to true, detailed debugging information will be printed to stdout when commands are run. Default value is false.</dd> 
<dt><code>encoding</code></dt> 
<dd>Fallback text encoding to use if received gopher content cannot be decoded as UTF-8. See the TEXT ENCODING section for more details. Default value is iso-8859-1.</dd> 
<dt><code>ipv6</code></dt> 
<dd>If set to true, <code>vf1</code> will preferentially attempt to connect to gopher servers via IPv6 if a AAAA DNS record is found. If the IPv6 connection fails, <code>vf1</code> will automatically retry with IPv4. Default value is true.</dd> 
<dt><code>search_url</code></dt> 
<dd>What this is. Default value is <a href="gopher://gopher.floodgap.com:70/7/v2/vs">gopher://gopher.floodgap.com:70/7/v2/vs</a> meaning <code>search</code> and <code>veronica</code> function identically until an alternative <code>search_url</code> is supplied.</dd> 
<dt><code>timeout</code></dt> 
<dd>Time to wait, in seconds, when trying to connect to a gopher server before giving up. Default value is 10.</dd>
</dl> <h2>FILES</h2>
<p><code>vf1</code> uses two files in the user's home directory. One is a so-called RC file for scripting commands to run on start up (see below). The other stores the user's bookmarks, in Gophermap format. Two sets of locations for these files are supported; a &quot;simple&quot; set, where both files are just &quot;dotfiles&quot; in the user's home directory, ~/.vf1rc and ~/.vf1-bookmarks.txt, plus a set based on the XDG Base Directory Specification, ~/.config/vf1rc and ~/.local/share/vf1-bookmarks.txt.</p>
<p>The RC file must be created manually by the user with a text editor, and the choice between the simple path and the XDG path is left to the user. Note that if both ~/.config/vf1rc and ~/.vf1rc exist, only the former will be used and the latter is ignored.</p>
<p>The bookmark file on the other hand is created by <code>vf1</code> the first time the <code>add</code> command is used to bookmark a location in Gopherspace. If an RC file exists at this moment, <code>vf1</code> will use either the simple path or the XDG path according to whichever the user chose for the RC file. If no RC file exists and <code>vf1</code> has to decide for itself, it will use the XDG path if ~/.local/ already exists and the simple path otherwise. Whenever the <code>bookmark</code> command is used to access the bookmarks, the location of the bookmark file is printed at the top of the menu, so it's easy to know how to manually change the file.</p> <h3>RC FILE</h3>
<p>If an RC file is found, each line of the file will be executed as a <code>vf1</code> command before the prompt is displayed.This allows users to script certain commands that should be run every time <code>vf1</code> is started. This permits, for example:</p>
<ul> <li>Permanently configuring item type handlers by putting <code>handler</code> commands in the RC file.</li> <li>Permanently configuring the preferred non-UTF-8 encoding, or other options, by putting <code>set</code> commands in the RC file.</li> <li>Setting a “home page” by putting a <code>go</code> command in the RC file.</li> <li>Starting a tour through a list of favourite sites by putting <code>tour</code> commands in the RC file.</li>
</ul>
<p>Note that if <code>vf1</code> is started with either the <code>--bookmarks</code> option or with URLs provided, then any <code>go</code> or <code>tour</code> lines in the RC file will be ignored.</p> <h2>EXAMPLES</h2>
<p>See the vf1-tutorial(7) for a gentle introduction to the work flow of <code>vf1</code></p>
<p>Start <code>vf1</code>:</p>

<p><code>vf1</code></p>
<p>Start <code>vf1</code> and immediately open to bookmark list:</p>

<p><code>vf1 --bookmarks</code></p>
<p>Visit the Mare Tranquillitatis People's Circumlunar Zaibatsu:</p>

<p><code>vf1 zaibatsu.circumlunar.space</code></p> <h2>SEE ALSO</h2>
<p>vf1-tutorial(7)</p>
<ul> <li><a href="https://docs.python.org/3.5/library/mimetypes.html">mimetypes</a></li> <li><a href="https://pypi.python.org/pypi/chardet">chardet</a></li> <li><a href="https://specifications.freedesktop.org/basedir-spec/latest/">https://specifications.freedesktop.org/basedir-spec/latest/</a></li>
</ul> <h2>STANDARDS</h2>
<p><code>vf1</code> is a gopher client conforming to RFC 1436 ⟨<a href="https://tools.ietf.org/html/rfc1436">https://tools.ietf.org/html/rfc1436</a>⟩ and RFC 4266 ⟨<a href="https://tools.ietf.org/html/rfc4266">https://tools.ietf.org/html/rfc4266</a>⟩.</p> <h2>TRIVIA</h2>
<p><code>vf1</code> is named after the VF-1 Valkyrie aircraft from the classic '80s anime series Super Dimension Fortress Macross, in recognition of the role that the SDF Public Access Unix system ⟨<a href="gopher://sdf.org">gopher://sdf.org</a>⟩, named after the same series, has played in keeping Gopherspace alive in the 21st century.</p> <h2>AUTHORS</h2>
<p>Solderpunk &lt;<a href="mailto:solderpunk@posteo.net">solderpunk@posteo.net</a>&gt; <br/> Alex Schroeder &lt;<a href="mailto:alex@gnu.org">alex@gnu.org</a>&gt; <br/> Joseph Lyman &lt;<a href="mailto:tfurrows@sdf.org">tfurrows@sdf.org</a>&gt; <br/> Adam Mayer ⟨<a href="https://github.com/phooky">https://github.com/phooky</a>⟩ <br/> Paco Esteban &lt;<a href="mailto:paco@onna.be">paco@onna.be</a>&gt;</p>

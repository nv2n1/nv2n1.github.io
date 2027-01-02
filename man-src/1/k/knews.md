---
title: "knews(1)"
name: "knews"
section: "1"
letter: "k"
url: "/docs/linux/man/1-knews/"
description: "knews – Karl's threaded newsreader for X"
---

<p>knews – Karl's threaded newsreader for X</p> <h2>SYNOPSIS</h2>
<pre><code>knews [ options ]</code></pre><h2>DESCRIPTION</h2>
<p>Knews is a threaded newsreader with an X Window interface that uses NNTP to get news. This manual is intended to explain things that are not apparent from the interface, so if you just want to get started, you probably don't need to read this.</p> <h2>OPTIONS</h2>
<p>In addition to the standard X Toolkit options knews accepts the following options, which set various X resources. For an explanation of what the resources do, see the sections on resources and the config file.</p>
<p>You don't have to type out the entire name of the option, as long as it is unique.</p>
<p><b>-nntpServer hostname</b></p>
<p>Sets the resource 'Knews.nntpServer' to 'hostname'. This will cause knews to connect to this server on startup.</p>
<p><b>+/-bell</b></p>
<p>Sets the resource 'Knews.bell' to True/False.</p>
<p><b>+/-separate</b></p>
<p>Sets the resource 'Knews.separateWindows' to True/False.</p>
<p><b>+/-active</b></p>
<p>Sets the resource 'Knews.readActiveFile' to True/False.</p>
<p><b>+/-descriptions</b></p>
<p>Sets the resource 'Knews.retrieveDescriptions' to True/False.</p>
<p><b>+/-fill</b></p>
<p>Sets the resource 'Knews.fillNewsrcFile' to True/False.</p>
<p><b>+/-keep</b></p>
<p>Sets the resource 'Knews.keepThreadInfo' to True/False.</p>
<p><b>-install</b></p>
<p>This will make knews install its own colormap.</p>

<pre><b>-visual class</b>
<b>-depth bits</b></pre>
<p>These will set the resources 'Knews.visualClass' and 'Knews.visualDepth'.</p>
<p><b>+/-icase</b></p>
<p>Will set the resource 'Knews.icaseRegexps' to True/False.</p>
<p><b>+/-images</b></p>
<p>This will turn on/off inline images and color allocation.</p>
<p><b>-ncols number</b></p>
<p>Sets the resource Knews.nCols to 'number', which is the max number of colors knews will allocate for inline images.</p>
<p><b>-version</b></p>
<p>Prints out the version and compile time to stderr and quits.</p>
 <h2>THE THREAD TREE</h2>
<p>The articles in a thread are displayed as nodes in a tree. A border inside a node indicates that the article is unread, a border outside a node indicates that the article is 'tagged', and a dashed branch in the tree indicates a change of subject. By default, you can scroll around in the tree with the middle mouse button. An empty box in the tree indicates a 'fake' article, i.e. one that has expired on the server, has not yet arrived or was posted in a different newsgroup.</p>
 <h2>TAGGING ARTICLES</h2>
<p>Articles in the thread tree can be tagged with the third mouse button. Clicking on a subject with the third mouse button causes the unread articles in that thread to be tagged in preorder (depth first). Once you have tagged the articles, you can mark then read/unread, save or pipe them in order, and so on.</p>
 <h2>CLICKING ON URLS</h2>
<p>Knews supports a simple form of clicking on URLs. It works by selecting a piece of text in the article text window and clicking on it with the middle mouse button. If there is no selection, knews will make a crude guess as to what the URL might be. The resource Knews.urlCommand must be set for this to work, see the section on X resources for details.</p>
 <h2>DRAG AND DROP</h2>
<p>The all groups list and the kill list can be reordered by drag'n'drop. The default translation is the second mouse button.</p>
 <h2>ABORT</h2>
<p>You may abort the interaction with the NNTP server at any time. This causes the connection to be closed, and a new one to be opened. Note that this puts a certain load on the server.</p>
 <h2>THREAD AHEAD</h2>
<p>Knews is capable of threading groups in the background while you are e.g. reading another group. To do this you click on one or more groups in the group list with the right mouse button. Knews then opens a second connection to the server and uses it to thread the selected groups. The status of the thread ahead is shown in the group list as a character:</p>

<pre>-       The group is scheduled for thread ahead.
*       The group is being threaded.
+       The group has been threaded.</pre>
 <h2>REGULAR EXPRESSIONS</h2>
<p>The regular expressions used by knews are POSIX.2 extended regular expressions, similar to those used by <a href="/docs/linux/man/1-egrep/">egrep</a>(1), by default case insensitive. Note that these are not anchored by default, so that e.g. the expression 'alt' will match any string containing the three character sequence 'alt'. See Henry Spencer's excellent man-page for details, <a href="/docs/linux/man/7-regex/">regex</a>(7).</p>
 <h2>SEARCHING</h2>
<p>Article heads and bodies may be searched for regular expressions. Searching applies to read or unread articles as specified with the 'only unread' toggle, and starts with the 'next' article. The newsgroup list may also be searched.</p>
<p>Note: the 'Stop' button stops the search as soon as the current article has been retrieved from the server. This is different from 'Abort' which requires closing and reopening the connection to the server.</p>
<p>It is also possible to use XPAT searching, if the nntp server supports it. To do this, you fill in the 'Header' field on the search popup with the header you're interested in (e.g. 'Content-Type') and the wildcard field with a wildcard expression. Pressing 'Submit' then sends this to the server, and after a while it responds with a list of matching articles. You can then move between those articles with the 'Next' and 'First' buttons on the search popup.</p>
 <h2>FILE NAME EXPANSION</h2>
<p>In most places where knews uses file names, such as the save/pipe popup, the save/pipe action procedures, and the newsrcFile options etc, ~ is expanded to $HOME, and the following %'s are expanded:</p>

<pre>%%      %
%n      The name of the current group.
%N      The name of the current group, capitalized.
%g      The name of the current group, slashed.
%G      The name of the current group, capitalized and slashed.
%s      The name of the nntp server.
%p      The number of the port the server listens to.
%a      The number of the currently selected article.</pre>
<p>Slashed means that the dots are replaced with slashes. Note that if you save an entire thread to a file continaing %a, the number will not change with the article.</p>
 <h2>THE KILL FILE</h2>
<p>The kill file may be used to 'kill' (mark read) or 'hot' (mark interesting) articles, subjects and threads based on different criteria.</p>
<p>Each line in the kill file specifies an entry according to the following syntax:</p>

<pre>(F)(S)(A)[Col] || Group regexp || Field expression</pre>
<p><b>(F)</b></p>
<p>This is a character specifying to which header this entry applies. Legal values are:</p>
<pre>'M'     The 'Message-ID:' header, by far the most efficient.
'S'     The 'Subject:' header.
'F'     The 'From:' header.
'X'     The 'Xref:' header.</pre>
<p>Note that 'X' only works if the 'Xref:' header is included in the overview files from the server. Also note that the 'Re: ' prefix is not considered part of the subject.</p>
<p>Entries applying to a message-id automatically expire when the relevant article has expired.</p> <p><b>(S)</b></p>
<p>This is a character specifying the scope of the entry, i.e. what articles are killed/'hotted' when this entry applies to an article. Legal values are:</p>
<pre>'A'     This article.
'S'     All articles with the same subject.
'T'     The entire thread.
't'     The subthread starting with this article.</pre> <p><b>(A)</b></p>
<p>This is a character specifying the action of the entry. Legal values are:</p>
<pre>'K'     Kill, which means mark read.
'H'     Hot, which means mark interesting.</pre> <p><b>[col]</b></p>
<p>In 'hot' entries, this is the color used to mark the relevant articles with.</p>
<p><b>||</b></p>
<p>This two character sequence is used as a separator.</p>
<p><b>Group regexp</b></p>
<p>Only newsgroups matching this regular expression will be affected by this entry. This field is empty in the per-group kill files.</p>
<p><b>Field expression</b></p>
<p>If the header field is 'S', 'F' or 'X', this is a regular expression, and the entry applies to all matching articles. If the header field is 'M', this is a message id; this id is probably the fastest type of kill entry, since it can be checked with a single hash lookup.</p>
<p>To see what articles were killed: when you have read all unread articles, or marked them read, use the 'mark unread, killed' feature on the misc menu.</p>
<p>When a kill rule is applied, hot articles are not killed. Since the entries in the kill file are processed in order, it is possible to put kills at the beginning, so that the articles are killed before they have a chance to become hot.</p>
<p>There is one global kill file (~/.knews/.kill-%s by default) and one kill file per group (~/.knews/%s/%g/KILL by default). The rules in the global kill file are applied before the per-group kill file.</p>
 <h2>MIME VIEWERS AND MAILCAP FILES</h2>
<p>Knews has internal support for content-types text/plain, message/rfc822, message/partial, multipart/mixed and multipart/digest. For other types, knews will look for a mailcap entry for that type (see <a href="/docs/linux/man/5-mailcap/">mailcap</a>(5)). If one is found, a clickable line will be inserted in the article text window that is used to start the viewer. If there is no viewer, then if the type is a subtype of text, knews will display it, if it is a subtype of multipart, knews will treat it as multipart/mixed, and otherwise knews will give the user opportunity to 'Save or Pipe'.</p>
<p>Mailcap files are found via the environment variable MAILCAPS, which is a colon separated list of path names. If this variable is not set, a default list of</p>

<pre>$HOME/.mailcap:/etc/mailcap:/usr/etc/mailcap:/usr/local/etc/mailcap</pre>
<p>will be used. Note that all files found will be merged to produce the mailcap database.</p>
<p>As a hack around miss/over designed mailcap files, knews will ignore entries for text/plain and multipart/mixed.</p>
 <h2>TEXT/PLAIN ARTICLES</h2>
<p>The following resources determine how knews will display an article of type text/plain with a particular charset:</p>

<pre>Knews.charset.headerFont
Knews.charset.bodyFont
Knews.charset.quoteFont
Knews.charset.listFont
Knews.charset.treeFont
Knews.charset.encoding
Knews.charset.headEncHack</pre>
<p>The header, body and quote fonts are used for displaying headers, ordinary text and quoted text in the article window. Knews also has some support for encoded 16-bit charsets, this is specified with the encoding resource. Legal values for this are:</p>

<pre>utf-7       The encoding specified for unicode in rfc 1642.
16-bit      Straight 16-bit network byte order.
hz-gb-2312  The encoding for chinese described in rfc 1842.
ksc-5601    Also called iso-2022-kr, described in rfc 1557.
big5        Another encoding for chinese.</pre>
<p>Note that due to the authors non-existent understanding of asian languages these encodings have not been extensively tested. Lots of guess work here.</p>
<p>For every newsgroup it is possible to specify a default charset (see the section on THE CONFIG FILE). The fonts for this charset will be used to display articles without proper MIME-headers. Also, the listFont and treeFont (which may not be encoded) will be used in the thread list and article tree, respectively.</p>
<p>When specifying an encoded charset as defaultCharset, it may be desirable to still assume that headers are ascii. This may be accomplished by setting the 'headEncHack' resource listed above, and setting the headerFont to an ascii (superset) font.</p>
 <h2>MESSAGE/PARTIAL</h2>
<p>Unless the config option assemblePartials is False (see the section on THE CONFIG FILE), when knews encounters an article of type message/partial, it will be rememberered. When all the parts have been seen, a notice will be popped up offering to assemble the parts.</p>
<p>There is also an entry on the misc menu that allows a number of articles to be tagged and processed to look for message/partial articles.</p>
 <h2>POSTING MIME</h2>
<p>When you post an article containing 8 bit characters that doesn't have a Content-Type header, knews will add such a header with charset equal to the value of the defaultCharset config option. Also, when quoting articles with Content-Type: text/plain and charset equal to the defaultCharset, knews will decode the article before quoting. In both these contexts, the charset iso-8859-1 will be used if defaultCharset is not set.</p>
 <h2>READING THE SPOOLDIR</h2>
<p>Knews supports a rather obscure mechanism for communicating with an arbitrary program instead of an nntp server. Using knewsd(1), this can be used for reading news (in)directly from the spool dir, or even mail folders if they are in the correct format. This is how it works: If the nntp server is given as #str, where str is an arbitrary string not containing white space or the characters '/', '.' or '*', knews finds the value of the resource <b>Knews.#str</b> and tries to execute that program. The program has its standard input and output connected to knews. If you use this resource setting:</p>

<pre>Knews.#spool: knewsd -spool /var/spool/news \
        -active /usr/local/news/active</pre>
<p>with the appropriate paths for your system, you can read the spool directory by specifying the nntp server as '#spool' in e.g. the connect dialogue. This could easily be used to read mh(1) style mail folders too.</p>
 <h2>X RESOURCES</h2>
<p>There are a number of X resources that affect the behaviour and appearance of knews. Most widgets in the widget hierarchy has resources named <b>background</b> , <b>foreground</b> , <b>shadowWidth</b> , and so on. For more information see the application defaults file Knews.ad included in the distribution. To get a feeling for resources, try <a href="/docs/linux/man/1-editres/">editres</a>(1).</p>
<p>Knews contains a small xpm-file to pixmap converter, so it is possible to use settings like e.g.</p>

<pre>Knews*backgroundPixmap:	~/pixmaps/texture.xpm</pre>
<p><b>Knews.nntpServer</b></p>
<p>If this resource is set, knews automatically connects to this nntp server on startup. This overrides the NNTPSERVER environment variable. If the server listens to a non-standard port, you may specify this e.g as foo.bar:1234. If you don't want knews to autoconnect, don't set this or $NNTPSERVER.</p>
<p><b>Knews.editCommand</b></p>
<p>This resource specifies the editor used to edit posts. Possible values include:</p>
<pre>Knews.editCommand:  xemacs +%i %s
Knews.editCommand:  emacs +%i %s
Knews.editCommand:  xterm -e vi +%i %s</pre>
<p>%s stands for the name of a temporary file, and %i for the line where editing should begin. The default value of this resource is a compile time option.</p> <p><b>Knews.urlCommand</b></p>
<p>This command is used for clicking on URLs. %s is expanded to the URL, and the result is passed to the shell. As a simple security measure, URLs will not be allowed to contain quotes, parentheses, whitespace or ampersands.</p>
<p><b>Knews.printCommand</b></p>
<p>If this resource is set, the misc menu will have a print option which invokes this command.</p>

<pre><b>Knews.needsTerminal</b>
<b>Knews.copiousOutput</b></pre>
<p>These are two shell command templates that will be used for mailcap viewers that have the <b>needsterminal</b> or the <b>copiousoutput</b> flag set, respectively. In these, %C will be expanded to the relevant mailcap command. An example should explain it:</p>
<pre>Knews.needsTerminal:	exec xterm -e /bin/sh -c '%C'
Knews.copiousOuptut:	exec xterm -e /bin/sh '(%C) | less'</pre> <p><b>Knews.mimeTypes</b></p>
<p>This should point to a file whose contents maps filename extensions to mime types. The syntax of this file is examplified by the following list of compiled in types:</p>
<pre>image/jpeg              jpg jpeg
image/gif               gif
application/postscript  ps</pre>
<p>This is used to guess the Content-Type of attachments.</p> <p><b>Knews.bell</b></p>
<p>Setting this resource to False will turn off the bell.</p>
<p><b>Knews.sortGroups</b></p>
<p>If this is set to True, knews will keep newsgroups alphabetically sorted when new groups are subscribed.</p>
<p><b>Knews.separateWindows</b></p>
<p>Setting this resource to True will make knews use a different top level window for the article text widget.</p>
<p><b>Knews.stderrTimeout</b></p>
<p>When knews starts a pipe or similar, it captures the standard error output and displays it in a notice popup. This resource is the time in milliseconds this popup should stay up. The default is 10000. Setting this to 0 means stay up indefinitely, and negative means no popups.</p>
<p><b>Knews.showCache</b></p>
<p>If this is True, knews will show the state of the article caches in a small popup. See the config options cacheAheadSize and cacheTrailSize for details.</p>
<p><b>Knews.mailName</b></p>
<p>If you have a mail address which isn't of the form 'userid@domain.name', you can set this to the part of the address that goes before the '@', e.g.</p>
<pre>Knews.mailName:      FirstName.LastName</pre>
<p>Note that your userid will still be used for the 'Sender' header if necessary.</p> <p><b>Knews.useIcon</b></p>
<p>If this is set to True (the default), knews will use an icon.</p>
<p><b>Knews.confirmQuit</b></p>
<p>Setting this to True will make knews ask for confirmation before disconnecting or quitting.</p>
<p><b>Knews.confirmCatchup</b></p>
<p>If this is set to True, knews will ask for confirmation before catching up a group.</p>
<p><b>Knews.confirmQuitGroup</b></p>
<p>If this is set to 'True', knews will ask for confirmation before leaving a group. If set to 'tagged', knews will ask confirmation when exiting a group if there are tagged articles.</p>

<pre><b>Knews.visualClass	class</b>
<b>Knews.visualDepth	bits</b></pre>
<p>If these are set knews will use a visual of the specified class and depth. Typical values for depth are 8 or 24. Legal values for class are 'StaticGray)', 'GrayScale', 'StaticColor', 'PseudoColor', 'TrueColor' and 'DirectColor'. The depth will be ignored if no class is specified.</p>
<p><b>Knews.installCmap</b></p>
<p>If this is set to True, knews will create its own colormap.</p>
<p><b>Knews.inlineImages</b></p>
<p>This boolean resource turns on/off inline images and color allocation. Knews can show jpeg, gif and png images (if compiled with support for this).</p>
<p><b>Knews.nCols</b></p>
<p>This is the maximum number of colors knews will allocate for inline images. The default is 137 (17 greys and a 5x5x5 color cube minus the 5 greys in that cube).</p>
<p><b>Knews.colorHack</b></p>
<p>If this is set to True, knews try to allocate the same colors as other programs have already allocated, thus increasing the chances for color sharing. The number of colors is controlled by the resource Knews.nCols.</p>

<p>The following resources can be used to change various color, font and geometry settings:</p>

<pre><b>Knews*grouplist.preferredLines</b>
<b>Knews*grouplist.preferredColumns</b></pre>
<p>These resources specify the number of lines and columns the grouplist widget will start up with. The default is 14 for lines and 84 for columns.</p>

<pre><b>Knews*text.preferredLines</b>
<b>Knews*text.preferredColumns</b></pre>
<p>These resources specify the number of lines and columns the article text widget start up with. The default is 32 for lines and 84 for columns.</p>
<p><b>Knews*ArtTree.nodeColumns</b></p>
<p>The width of the nodes in the article tree in characters. The default is 16.</p>
<p><b>Knews*rubberColor</b></p>
<p>The color used for rubberbanding in one or two widgets. The default is red.</p>

<pre><b>Knews.headerColor</b>
<b>Knews.bodyColor</b>
<b>Knews.quoteColor</b></pre>
<p>The colors used for headers, ordinary text and quoted text respectiely in the article window.</p>

<pre><b>Knews*innerColor</b>
<b>Knews*innerDashed</b></pre>
<p>The color and line style used for the border of unread articles in the article tree. The defaults are Red and False.</p>

<pre><b>Knews*outerColor</b>
<b>Knews*outerDashed</b></pre>
<p>The color and line style used for the border of tagged articles in the article tree. The defaults are foreground and False.</p>
<p><b>Knews*ScrList.font</b></p>
<p>The font used in the lists.</p>
<p><b>Knews.defaultHotColor</b></p>
<p>The color used for hot entries in the kill file when the specified color is invalid or cannot be allocated.</p>

<p>Some miscellaneous resources:</p>
<p><b>Knews.icaseRegexps</b></p>
<p>Setting this to False will make regular expressions case sensitive. They are case insensitive by default.</p>

<pre><b>Knews.readActiveFile</b>
<b>Knews.retrieveDescriptions</b>
<b>Knews.fillNewsrcFile</b>
<b>Knews.showNumberLines</b>
<b>Knews.keepThreadInfo</b>
<b>Knews.checkForNewGroups</b></pre>
<p>These set the default values for the corresponding configuration options. Their main purpose is to allow command line arguments. Read the section on the config file for details.</p>

<pre><b>Knews.newsrcTemplate</b>
<b>Knews.oldNewsrcTemplate</b></pre>
<p>These set the default values for the configuration options newsrcFile and oldNewsrcFile, the default values are ~/.newsrc-%s and ~/.oldnewsrc-%s. A value not containing %s will not be accepted; if you want the traditional ~/.newsrc for a particular server, see the resource Knews.configNntpServer below.</p>
<p><b>Knews.killFileTemplate</b></p>
<p>This sets the default value of the config option killFile. The default value is ~/.knews/.kill-%s.</p>
<p><b>Knews.groupKillFileTemplate</b></p>
<p>This is the template for the per-group kill file. The default is ~/.knews/%s/%g/KILL, so that e.g. the newsgroup news.software.readers will have ~/.knews/%s/news/software/readers/KILL as kill file, where %s is the name of the server, as usual.</p>
<p><b>Knews.configFile</b></p>
<p>The configuration file used by knews. The default value is ~/.knews/config-%s, a value not containing %s will not be accepted.</p>

<pre><b>Knews.configNntpServer</b>
<b>Knews.configPostingAgent</b></pre>
<p>Setting configNntpServer will make knews Do The Right Thing when the user first connects to this server, which means setting the newsrc file for this server to ~/.newsrc when creating the config file.</p><p>If the configPostingAgent is set this will be used for the postingAgent config option for the configNntpServer.</p> <p><b>Knews.generatePath</b></p>
<p>If this is set to True, knews will generate a Path header for articles. The header will be 'Path: d!u' where d and u are such that the From header generated by knews would be 'From: u@d'.</p>
<p><b>Knews.autoSubscribe</b></p>
<p>The value of this resource will be used when creating a new newsrc file. If it starts with a '/', it is taken as a pathname of a file whose contents will be inserted into the new newsrc file, otherwise the literal value of this resource will be inserted into the newsrc file. The default value is</p>
<pre>   news.answers:\nnews.newusers.questions:\n</pre> <p><b>Knews.bogusFileSystem</b></p>
<p>When knews checks for new groups, it uses the atime (time of last access) of the config file. Some filesystems (e.g. AFS) have no concept of atime, but fakes it with mtime (time of last modification) instead. Setting this resource to True will make knews forcibly update the mtime of the config file.</p>

 <h2>THE CONFIG FILE</h2>
<p>When knews connects to an NNTP server it reads a configuration file that will affect its behavior. This file is by default called ~/.knews/config-%s where %s expands to the name of the server, but this may be changed with the Knews.configFile resource.</p>
<p>The syntax of the config file is the same as for X resource files. When knews can't find the configure file, a new one will be created containing some default settings and a few examples settings that should be sufficient to clue you in as to how it works.</p>
<p>It is possible to used #include statements in the config file to include other files. Relative pathnames are considered relative to the current working directory, which for knews is always $HOME. ~ pathnames are not handled in #includes (if you want that you have to hack Xlib).</p>
<p>The following global (i.e. per server) options exist.</p>

<pre><b>newsrcFile</b>
<b>oldNewsrcFile</b></pre>
<p>These specify the newsrc file and oldnewsrc file for this server. ~ pathnames and the same % expansions as for saving are handled. If oldnewsrc is set to an empty string, no backup of the newsrc file will be created.</p><p>The default values for these are the values of the resources Knews.newsrcTemplate and Knews.oldNewsrcTemplate, whose default values are ~/.newsrc-%s and ~/.oldnewsrc-%s, respectively.</p>
<p>For a way of automatically using the standard file ~/.newsrc for a specific server, see the resource Knews.configNntpServer above.</p> <p><b>killFile</b></p>
<p>The kill file. The default value is the value of the resource Knews.killFileTemplate, whose default value is ~/.kill-%s.</p>
<p><b>cacheDir</b></p>
<p>This directory is used for storing cached articles and thread data for groups. The default is ~/.knews/cache-%s.</p>
<p><b>readActiveFile</b></p>
<p>Setting this to False will stop knews from reading the active file when connecting, using the groups in the newsrc file instead. This will speed up connection on slow lines if you don't have too many subscribed groups. The default is the value of the resource Knews.readActiveFile, whose default is True.</p>
<p><b>retrieveDescriptions</b></p>
<p>A boolean option indicating whether to retrieve newsgroup descriptions from the server. The default is the value of the resource Knews.retrieveDescriptions, whose default is True. Setting this to False may slightly speed up connection time.</p>
<p><b>descriptionsFile</b></p>
<p>If this is set, the given file will be used to cache group descriptions: when retrieveDescriptions is True, knews saves the descriptions to this file and when retrieveDescriptions is False, knews reads descriptions from this file instead of from the server.</p>
<p><b>fillNewsrcFile</b></p>
<p>Setting this to True will make knews write all groups it knows about to the newsrc file, which may be a good idea if the option readActiveFile is set to False. The default is the value of the resource Knews.fillNewsrcFile, whose default is False, which means only put information in the newsrc file.</p>
<p><b>tryListActive</b></p>
<p>When this is True (the default) and readActiveFile is False, knews will try the &quot;LIST ACTIVE wildmat&quot; nntp extension. If this fails knews will complain and fall back to the old &quot;GROUP&quot; stuff.</p>
<p><b>checkForNewGroups</b></p>
<p>This is a boolean option indicating whether to check for new groups when connecting to this server. The default is True. The atime (time of last access) of the config file will be used for the check.</p>
<p><b>threadAheadGroups</b></p>
<p>This is a white-space separated list of groups to be automatically scheduled for thread ahead when connecting. The special values 'all' and 'All' may be used to designate all subscribed groups with unread articles and all subscribed groups, respectively.</p>
<p><b>saveThreadInfo</b></p>
<p>Setting this to True will allow 'thread ahead' data to be saved between sessions: knews will not remove the files with this data when quitting, and when connecting knews will check for these files for all subscribed groups. If this is set, the options threadAheadGroups and keepThreadInfo will be ignored.</p>
<p><b>rescanTimeout</b></p>
<p>This indicates the time in minutes between automatic rescans. The default is 60 minutes, 0 means no automatic rescans. Regardless of this, rescans will only be performed at special points, to prevent a 'rescan-idle-rescan' loop.</p>
<p><b>groupNameColumns</b></p>
<p>The width of the group name in the group list, default is 42.</p>
<p><b>askHowMany</b></p>
<p>Setting this to True will make knews ask at which article the threading of a group should start. A hack.</p>
<p><b>postingAgent</b></p>
<p>If this is specified, knews will use this for posting, instead of posting via NNTP. If your server requires some kind of authentication that only inews understands, you could set this to 'inews -h'. Note that inews appends the signature, so you don't want knews to add one too.</p><p>Also see the resource Knews.configPostingAgent above.</p> 
<pre><b>authInfoPass</b>
<b>authInfoUser</b></pre>
<p>These are used to implement the NNTP AUTHINFO USER/PASS protocol if required by the server. These exist mostly for backward compatibility; authentication is usually only required when posting, and then it is better to use inews for postingAgent, since presumably inews knows all about the required authentication.</p>
<p>Here is an example of some settings that will improve things over a slow network connection:</p>

<pre>readActiveFile:          False
retrieveDescriptions:    False
descriptionsFile:        ~/.knews/cache-%s/descriptions
fillNewsrcFile:          True</pre>
<p>but note that you will probably want to read the active file and group descriptions at least the first time you connect to a server.</p>

<p>The following resources may be set on a per group basis; they should be prefixed with the name of the group they apply to.</p>
<p><b>keepThreadInfo</b></p>
<p>This tells knews whether to keep thread information in memory after the group is exited. This will make reentering the group fast. Legal values are: True, Subscribed and False. 'Subscribed' means only do it if the group is subscribed, and exists to allow settings such as:</p>
<pre>*keepThreadInfo:    Subscribed</pre>
<p>to keep thread info for all subscribed groups. The default value for this option is 'Subscribed' if the resource Knews.keepThreadInfo is set to True and 'False' otherwise.</p> 
<pre><b>cacheAheadSize</b>
<b>cacheTrailSize</b></pre>
<p>These two set the sizes of the two article caches, the defaults are 0. The 'ahead cache' is used to prefetch articles from the server in the background using a second connection. The 'trail cache' is used to keep articles that you have already read, so that going back, saving or uudecoding will be faster. The maximum values for these are 32.</p>
<p><b>sortThreads</b></p>
<p>This indicates how the threads should be sorted. A thread consists of several subjects. These are sorted within the thread according to the order they occur. Then the threads are sorted according to the setting of this option. The legal values and their meanings are:</p>
<pre>subject       Alphabetically by the first subject in the thread.
size          Number of unread articles in the thread.
full-size     Number of articles in the thread.
hot           Number of hot articles in the thread.
date          The date of the first unread article.
average-date  The average date of unread articles in the thread.
author        Alphabetically by the first From: line in the thread.
none          No sorting.</pre>
<p>All these values may be prefixed with a minus sign to indicate a reversal of the order, or a plus sign which is a no-op. The default value is none.</p> <p><b>expireKills</b></p>
<p>Setting this to False will stop expirations from the kill file. The default is True, which means that Message-id kills will expire when you enter a group where the kill entry would have been applicable, but the article with that message-id was not found.</p>
<p><b>attribution</b></p>
<p>This string is used to attribute quotations when you post a followup. The default is</p>
<pre>In article %m,\n     %f writes:</pre>
<p>where \n is a newline. The following %'s are expanded:</p>

<pre>%%    %
%d    The date of the quoted article in the form 01 Jan.
%f    The From: line of the article replied to.
%i    The initials of the previous poster.
%I    The initials of the previous poster, capitalized.
%m    The message-id of the article replied to.
%n    The current newsgroup.
%r    The real name of the previous poster.
%s    The subject of the quoted article.
%t    The time of the quoted article in the form 18:24:02.
%w    The week day of the quoted article.
%y    The year of the quoted article.</pre>
<p>Thus '%w, %d %y %t GMT' will give the date in standard rfc822 format.</p> <p><b>fullName</b></p>
<p>This is the full name used in the 'From:' header in the articles you post. The default is $NAME, if set, otherwise the gecos field from the password file, suitably truncated.</p>
<p><b>headerFormat</b></p>
<p>A colon and white-space separated list specifying which headers to show in the article window, and in what order. The default is</p>
<pre>Subject:Newsgroups:Followup-To:Reply-To:\
Content-Description:Date:Organization:From:</pre>
<p>If the name of the header starts with a capital letter (From: as opposed to from:), knews will decode rfc1522 encoded words encountered in this header. (Those are the weird things that look like =?iso-8859-1?q?stuff_here?=.) Encoded 16-bit charsets are not decoded in headers yet.</p> <p><b>assemblePartials</b></p>
<p>This boolean tells whether message/partial articles will be remembered and offered for assembly.</p>
<p><b>quoteRegexp</b></p>
<p>Lines in an article matching this regular expression will be considered quoted lines, and may be marked with a different color and font. The default is</p>
<pre>^[ \t]*[:&gt;|]</pre>
<p>which matches lines beginning with an arbitrary amount of white space (the \t denotes a tab, note that \t won't actually work) followed by a &gt;, : or | character.</p>
<p>You will probably want to have this expression anchored...</p> <p><b>defaultCharset</b></p>
<p>The fonts for this charset will be used to display articles that lack MIME-headers. If this is not set, us-ascii will be assumed.</p><p>Also, rfc1522 encodings of this charset in the From and Subject header will be decoded when displayed in the article tree and the thread list. In this case, iso-8859-1 is the default.</p> <p><b>showNumberLines</b></p>
<p>A boolean option indicating whether to show the number of lines in articles in the thread tree. The default is the value of the resource Knews.showNumberLines, whose default is False.</p>
<p><b>signatureFile</b></p>
<p>The contents of this file will be used to sign the articles you post (before editing). The default is ~/.signature.</p>
<p><b>subjectColumns</b></p>
<p>The width of the subject in the thread list, default is 56.</p>

<pre><b>quoteString</b>
<b>quoteQuoteString</b></pre>
<p>These strings are used for quoting when posting a followup article; the first one are used to quote lines that were not quoted in the original article, and the second one is used for lines that were already quoted. What lines are considered quoted is determined by the quoteRegexp. The defaults are &quot;&gt; &quot; and &quot;&gt;&quot; respectively. In these strings, %i is expanded to the initials of the previous author and %I to the initials, capitalized.</p>
<p><b>postedAndMailed</b></p>
<p>This string will be instered into articles that are also mailed to the previous author. The default is &quot;[posted and mailed]&quot;.</p>
<p><b>distribution</b></p>
<p>If this is set, it will be used as the content of a 'Distribution' header. The default value is the value of the environment variable DEFNEWSDIS if set, otherwise empty.</p>
<p><b>fullHeader</b></p>
<p>A boolean specifying whether to show all headers in the article window. It also means turn off all MIME transformations. The default is False.</p>
<p><b>replyTo</b></p>
<p>A string used to construct the 'Reply-To:' header in the articles you post. The default is the value of the environment variable REPLYTO if set, otherwise empty.</p>
<p><b>organization</b></p>
<p>A string used to construct the 'Organization:' header in the articles you post. The default is $NEWSORG if set, otherwise $ORGANIZATION if set, otherwise nothing.</p>
<p><b>processXrefs</b></p>
<p>If this boolean is True, as it is by default, articles that are crossposted will be marked read in all groups when you read them, mark them read, kill them or catch them up.</p><p>Note that this only applies to subscribed groups, and will only work if the server's overview file contains the Xref: headers.</p> <p><b>extraHeaders</b></p>
<p>This string is inserted into the head of all articles you post (before editing). The default is empty. This could be used to put in Mime headers, like this:</p>
<pre>*extraHeaders:   Content-Type: text/plain; charset=iso-8859-1</pre> <p><b>followupHeaders</b></p>
<p>This is a combination of extraHeaders and attribution: it is inserted in the headers of replies and followups and the same %'s as in attribution are expanded. An example:</p>
<pre>*followupHeaders:	X-Comment-To: %r</pre> <p><b>uuDir</b></p>
<p>Uudecoded files will end up in this directory. Or rather, the forked off uudecoding process will be given this as its current working directory. The default is ~/News.</p>
<p><b>uuProgram</b></p>
<p>This program will be used to uudecode files: it will be given the bodies of the relevant articles on standard input. The default is NULL, which means that knews will do its best to filter out garbage and then pipe the rest to 'uudecode'.</p>
<p>Here is an example of how to set different signatures for different newsgroups:</p>

<pre>swnet*signatureFile:     ~/.signature-svensk
de*signatureFile:        ~/.signature-deutsch
*linux*signatureFile:    ~/.signature-linux</pre>
<p>The first sets the file ~/.signature-svensk for all groups in the swnet hierarchy, the second one sets the file ~/.signature-deutsch for the de hierarchy, and the last one sets the file ~/.signature-linux for any group containing linux as a component (not merely a substring). The file ~/.signature will be used for all other groups.</p>

 <h2>ACTIONS</h2>
<p>Knews defines a number of actions that can be tied to keys and buttons via translations. For the default translations, see the application defaults file.</p>
<p><b>do-the-right-thing()</b></p>
<p>Does the right thing.</p>

<pre><b>kill-append(field, scope [, color])</b>
<b>kill-prepend(field, scope [, color])</b></pre>
<p>These action procedures append and prepend respectively entries to the kill file for the current group according to the currently selected article.</p><p>Valid values for the 'field' parameter are &quot;From&quot;, &quot;Subject&quot; and &quot;Message-Id&quot;, and valid values for 'scope' are &quot;Thread&quot;, &quot;Subthread&quot; and &quot;Subject&quot;. If the color parameter is present, the entry added is a hot-entry with that color, otherwise it is a kill-entry.</p>
<p>It is probably a good idea to use these with field = &quot;message-id&quot;, since message-id kills are very efficient and expire with the corresponding article.</p> <p><b>popup-kill([group])</b></p>
<p>This will popup a kill file editor for the supplied group. If no group is given, the editor for the global kill file is popped up.</p>
<p><b>mime-hack(content-type, content-transfer-encoding)</b></p>
<p>This action procedure reloads the current article, pretending it had the specified Content-Type and Content-Transfer-Encoding headers. For example mime-hack(image/jpeg, uue) reloads the current article pretending it has Content-Type image/jpeg and is uuencoded, thus making knews display it as an inline image.</p><p>The default key-bindings have the following:</p>
<pre>ctrl-J      mime-hack(image/jpeg, uue)
ctrl-G      mime-hack(image/gif, uue)
ctrl-P      mime-hack(image/png, uue)</pre> 
<pre><b>tree-up(arg)</b>
<b>tree-down(arg)</b>
<b>tree-left(arg)</b>
<b>tree-right(arg)</b>
<b>tree-down-right(arg)</b></pre>
<p>These move around in the thread tree. If the arg is 'read', they will also read in the relevant article, if arg is 'fake', they will also try to read 'fake' articles.</p>

<pre><b>list-up(arg)</b>
<b>list-down(arg)</b></pre>
<p>These move up and down in the lists. If arg is given, it is the number of steps, or if it contains a '.', the fraction of the window to move.</p>

<pre><b>enter-mode()</b>
<b>exit-mode()</b></pre>
<p>These two actions moves between modes.</p>

<pre><b>tree-or-list-up(arg)</b>
<b>tree-or-list-down(arg)</b>
<b>tree-left-or-exit-mode(arg)</b>
<b>tree-right-or-enter-mode(arg)</b></pre>
<p>These are combination actions. E.g. tree-or-list-up(arg) does tree-up or list-up(1), depending on which is relevant.</p>
<p><b>read-article(arg)</b></p>
<p>This rereads the current article. If arg is given, the article is displayed with full header and no MIME transformations.</p>
<p><b>view-thread(arg)</b></p>
<p>This moves between the subject list and the thread tree. If arg is 'toggle', it toggles, if arg is 'yes' it goes to the tree, and if arg is 'no', it goes to the subject list.</p>

<pre><b>followup(arg)</b>
<b>reply(arg)</b>
<b>followup-and-reply(arg)</b>
<b>post-new()</b></pre>
<p>These correspond to the options on the post menu. If arg is given as 'yes' or 'no', it indicates whether to include quoted text.</p>

<pre><b>uudecode()</b>
<b>clear-tagged()</b>
<b>mark-read-article()</b>
<b>mark-read-subject()</b>
<b>mark-read-thread()</b>
<b>mark-read-subthread()</b>
<b>mark-read-to-current()</b>
<b>mark-read-all()</b>
<b>mark-read-tagged()</b>
<b>mark-read-non-tagged()</b>
<b>mark-read-cold()</b>
<b>mark-unread-article()</b>
<b>mark-unread-subject()</b>
<b>mark-unread-thread()</b>
<b>mark-unread-subthread()</b>
<b>mark-unread-all()</b>
<b>mark-unread-tagged()</b>
<b>mark-unread-killed()</b></pre>
<p>These perform the corresponding functions on the misc menu.</p>

<pre><b>pipe(command, parts [, scope])</b>
<b>save(filename, parts [, scope])</b></pre>
<p>Pipe and save actions. The argument 'parts' is a combination of the characters 'f', 's', 'h', 'b', 'e', corresponding to the 'bogus from', 'bogus subject', 'head', 'body' and 'empty line' options on the save popup window. The 'scope' parameter is optional, and is one of 'window', 'article', 'subject', 'thread', 'subthread' and 'tagged', corresponding to those options on the save popup.</p>

<pre><b>tag-thread([all])</b>
<b>tag-subject([all])</b></pre>
<p>These tag the unread articles in a thread or subject. If 'all' is specified, they tag all articles in the thread or subject.</p>

<pre><b>untag-thread()</b>
<b>untag-subject()</b></pre>
<p>These untag the tagged articles in a thread or subject.</p>
<p><b>tag-hot()</b></p>
<p>This action tags all unread hot articles, same as on the misc menu.</p>

<pre><b>catchup()</b>
<b>unsubscribe()</b>
<b>subscribe()</b></pre>
<p>Guess what.</p>
<p><b>change-size(pixels)</b></p>
<p>Changes the size of the upper portion of the main window by the specified number of pixels.</p>
<p><b>schedule-thread-ahead()</b></p>
<p>Causes a group to be scheduled for 'thread ahead'.</p>
<p><b>popup-find-group()</b></p>
<p>Popups the 'find group' popup, same as the 'find group' option on the misc menu.</p>
 <h2>WIDGETS</h2>
<p>The X interface of knews is built with its own widget set plus the Layout Widget. You are welcome to use it if you like. Unfortunately there is no documentation.</p>
 <h2>AUTHOR</h2>
<p>This software is Copyright 1995, 1996 by Karl-Johan Johnsson.</p>
 <h2>ACKNOWLEDGMENTS</h2>
<p>The threading algorithm was inspired from trn. Thanks to Wayne Davison.</p>
<p>Knews uses Keith Packard's Layout Widget.</p>
<p>The distribution includes Henry Spencer's regex package for environments that do not have the POSIX.2 regular expression functions.</p>
<p>Thanks to Mattias Jonsson for ardent testing.</p>

<pre>From the gif89a spec:
&quot;The Graphics Interchange Format(c) is the Copyright property of
 CompuServe Incorporated. GIF(sm) is a Service Mark property of
 CompuServe Incorporated.&quot;</pre>

<p>Any problems are of course entirely due to me.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-egrep/">egrep</a>(1), knewsd(1), trn(1), <a href="/docs/linux/man/1-uudecode/">uudecode</a>(1), <a href="/docs/linux/man/5-mailcap/">mailcap</a>(5), newsrc(5), <a href="/docs/linux/man/7-regex/">regex</a>(7).</p>
 <h2>KNOWN PROBLEMS</h2>
<p>If the server doesn't support XOVER, threading will be very slow.</p>
<p>The uudecode function may not recognize or correctly handle all cases.</p>
<p>The dithering algorithm used for grayscale images and color gifs (essentially 'closest match') is very poor.</p>
<p>AUTHINFO SIMPLE doesn't work for the second connection.</p>
<p>When the last article in a group has been cancelled, the number of unread articles may be incorrect.</p>
 <h2>BUGS</h2>
<p>Send bug reports to kjj@matematik.su.se</p>

---

title: "manweb(1)"
name: "manweb"
section: "1"
letter: "m"
url: "/docs/linux/man/1-manweb/"
description: "manweb – browse netpbm (and other) documentation"
---

<p> manweb &#8211; browse netpbm (and other) documentation</p>
<h2>SYNOPSIS</h2>
<p> <code>manweb</code> <code>-help</code> </p>
<p> <code>manweb</code> [<code>-config=</code><i>configfile</i>] [<i>topic</i> [ <i>subtopic</i> &#8230; ] ] </p>
<h2>EXAMPLES</h2>
<pre>
manweb
</pre>
<p> This gets a master index of documentation. </p>
<pre>
manweb netpbm
</pre>
<p> This gets the main documentation page for the Netpbm package, with hyperlinks to the rest of the documentation. </p>
<pre>
manweb netpbm pngtopam
</pre>
<p> This goes directly to the documentation page for the Pngtopam program in the Netpbm package. </p>
<pre>
manweb pngtopam
</pre>
<p> This also goes directly to the documentation page for the Pngtopam program in the Netpbm package, if that&#8217;s what would run in response to a <code>pngtopam</code> shell command (your <code>PATH</code> environment variable is involved). </p>
<pre>
manweb 3 fopen
</pre>
<p> This gets the traditional man page for the fopen() subroutine using <code>man</code>. </p>
<pre>
manweb cp
</pre>
<p> This gets the GNU Info manual for the <code>cp</code> program, using <code>info</code>. </p>
<h2>DESCRIPTION</h2>
<p> <code>manweb</code> displays reference documentation via quick shell commands. It is a replacement for the well-known <code>man</code>. </p>
<h2>Differences Between Man and Manweb</h2>
<p> <code>manweb</code>&#8216;s advantages over <code>man</code> are: </p>
<dl>
<dt>&bull;</dt>
<dd>
<p>&nbsp;You can access documentation that is on the worldwide web instead of<br/>
&nbsp;having locally installed copies.&nbsp;&nbsp;This saves installation work and gets<br/>
&nbsp;you more current documentation. </p>
</dd><dt>&bull;</dt>
<dd>
<p>&nbsp;Documentation can be in HTML, which is more widely known, more widely<br/>
&nbsp;useful, and more expressive than the nroff/troff format used by<br/>
&nbsp;<code>man</code>. </p>
</dd><dt>&bull;</dt>
<dd>
<p>&nbsp;<code>manweb</code>&nbsp;puts your topics in a tree for multilevel documentation.<br/>
&nbsp;<code>man</code>&nbsp;is intended for a single level of documentation.&nbsp;&nbsp;For<br/>
&nbsp;example, you can have a man page for each shell command, but not for<br/>
&nbsp;the subcommands of a shell command.&nbsp;&nbsp;And you cannot properly have<br/>
&nbsp;man pages for the members of multiple subroutine libraries. </p>
</dd><dt>&bull;</dt>
<dd>
<p>&nbsp;Documentation can be hyperlinked. </p>
</dd></dl>
<p> Web servers need not be involved &#8212; the documentation can be in local files. Graphics need not be involved &#8212; the <code>lynx</code> browser works fine in the same kind of terminals in which <code>man</code> works. </p>
<p> <code>manweb</code> finds the documentation you specify and calls a web browser of your choice to display it. The documentation <code>manweb</code> finds can be either an HTML file on your system, in which case, <code>manweb</code> gives a <code>file:</code> URL to your browser, or an explicit URL. That explicit URL might be an <code>http:</code> URL referring to an HTML file on a web server somewhere, or anything else your browser understands. </p>
<p> If <code>manweb</code> finds neither an HTML file nor a URL, but your parameters look like they could mean something to <code>man</code>, <code>manweb</code> calls <code>man</code>. Therefore, you can use a single command to access the vast body of traditional man pages, plus any newer <code>manweb</code> documentation. You can make &quot;man&quot; a shell alias of &quot;manweb&quot;. </p>
<p> <code>manweb</code> finds Info documentation as well. It looks for the topic you specify as an Info topic after looking for HTML and URL documentation and before running <code>man</code>. If <code>manweb</code> finds a corresponding Info topic, it runs the program <code>info</code> on it. Info is the documentation system that the GNU project invented to, among other things, replace traditional Unix man pages. However, HTML and the Worldwide Web were invented shortly afterward, so Info fizzled. But there is still a lot of GNU software that is documented as Info topics. </p>
<h3>How Manweb Finds Documentation</h3>
<p> <code>manweb</code> passes a URL to a web browser. This section tells how your <code>manweb</code> invocation parameters turn into that URL. </p>
<p> <code>manweb</code>&#8216;s search starts in the &quot;web directory&quot; directory. That&#8217;s either the value of the <code>webdir</code> keyword in your <code>manweb</code> configuration file, or the default <code>/usr/man/web</code>. </p>
<p> Your invocation parameters form a &quot;topic chain.&quot; Going from left to right, the first parameter is the main topic, the 2nd is a subtopic of the main topic, and so on. </p>
<p> Let&#8217;s look at the simple case where you specify exactly one parameter &#8212; a main topic. We&#8217;ll call it <i>maintopic</i> and look at 4 ways <code>manweb</code> might find it: </p>
<dl>
<dt>&bull;</dt>
<dd>
<p> If <code>manweb</code> finds a file named <i>maintopic</i><code>.html</code><br/>
&nbsp;in the web directory, the URL&nbsp;<code>manweb</code>&nbsp;passes to the<br/>
&nbsp;browser is just a&nbsp;<code>file:</code>&nbsp;URL that specifies that .html<br/>
&nbsp;file. </p>
</dd><dt>&bull;</dt>
<dd>
<p> If there&#8217;s no .html file, but there is a file named<br/>
&nbsp;<i>maintopic</i><code>.url</code>, the contents of the first line of<br/>
&nbsp;that .url file is what&nbsp;<code>manweb</code>&nbsp;passes to the browser.&nbsp;&nbsp;It<br/>
&nbsp;doesn&#8217;t interpret the contents at all.&nbsp;&nbsp;If it&#8217;s garbage, the<br/>
&nbsp;browser chokes on it. </p>
</dd><dt>&bull;</dt>
<dd>
<p> If there&#8217;s neither a .html nor a .url file, but there is a<br/>
&nbsp;directory named&nbsp;<i>maintopic</i>,&nbsp;<code>manweb</code>&nbsp;looks in the<br/>
&nbsp;directory for a file named&nbsp;<i>index.html</i>.&nbsp;&nbsp;If there is one,<br/>
&nbsp;<code>manweb</code>&nbsp;passes a&nbsp;<code>file:</code>&nbsp;URL specifying that<br/>
&nbsp;index.html file to the browser.&nbsp;&nbsp;If there&#8217;s no<br/>
&nbsp;<i>index.html</i>,&nbsp;<code>manweb</code>&nbsp;uses a&nbsp;<code>file:</code>&nbsp;URL that<br/>
&nbsp;specifies the directory itself. </p>
</dd><dt>&bull;</dt>
<dd>
<p> If <code>manweb</code> doesn&#8217;t find documentation in any of the<br/>
&nbsp;above ways, it searches your executable search path&nbsp;(as defined<br/>
&nbsp;by your&nbsp;<code>PATH</code>&nbsp;environment variable)&nbsp;for a program named<br/>
&nbsp;<i>maintopic</i>.&nbsp;&nbsp;If it finds one, it looks in the directory<br/>
&nbsp;that contains the program for a file named&nbsp;<code>doc.url</code>.&nbsp;&nbsp;If<br/>
&nbsp;it finds one, it appends&nbsp;<i>maintopic</i><code>.html</code>&nbsp;to the<br/>
&nbsp;first line of the file and passes that to the browser.&nbsp;&nbsp;Unless&nbsp;<br/>
&nbsp;the first line does&nbsp;<i>not</i>&nbsp;end with a slash &#8212; in that&nbsp;<br/>
&nbsp;case,&nbsp;<code>manweb</code>&nbsp;passes the first line of the file unmodified<br/>
&nbsp;to the browser.<br/>
&nbsp;</dd></dl>
<p> It gets a little more interesting when you have subtopics. Looking at each of the 4 cases above: </p>
<dl>
<dt>&bull;</dt>
<dd>
<p>&nbsp;Where&nbsp;<i>maintopic</i><code>.html</code>&nbsp;exists, subtopics are invalid.<br/>
&nbsp;You get a warning message and the subtopics are ignored. </p>
</dd><dt>&bull;</dt>
<dd>
<p>&nbsp;Where there&#8217;s no .html file but&nbsp;<i>maintopic</i><code>.url</code>&nbsp;exists,<br/>
&nbsp;<code>manweb</code>&nbsp;appends the subtopic chain to the URL it gets from the<br/>
&nbsp;.url file as in the following example:&nbsp;&nbsp;.url file contains<br/>
&nbsp;<code><a rel="nofollow" href="http://acme.com/productxyz/">http://acme.com/productxyz/</a></code>&nbsp;and subtopics are<br/>
&nbsp;<code>create</code>&nbsp;and<br/>
&nbsp;<code>database</code>.&nbsp;&nbsp;The URL&nbsp;<code>manweb</code>&nbsp;passes to the browser is<br/>
&nbsp;<code><a rel="nofollow" href="http://acme.com/productxyz/create/database.html">http://acme.com/productxyz/create/database.html</a></code>. </p>
<p> <code>manweb</code> doesn&#8217;t check that this kind of appendage makes<br/>
&nbsp;any sense for the URL in question, except that if the URL in the<br/>
&nbsp;.url file doesn&#8217;t end with a slash&nbsp;(<code>/</code>),&nbsp;<code>manweb</code><br/>
&nbsp;issues a warning and doesn&#8217;t append anything&nbsp;(ignores the subtopics).</p>
</dd><dt>&bull;</dt>
<dd>
<p>&nbsp;Where there&#8217;s neither a .html file nor a .url file, but there&#8217;s a<br/>
&nbsp;<i>maintopic</i>&nbsp;directory,&nbsp;<code>manweb</code>&nbsp;recurses into that<br/>
&nbsp;directory and begins a whole new search using the first subtopic<br/>
&nbsp;as the main topic and the rest of the subtopics as subtopics of that.</p>
</dd><dt>&bull;</dt>
<dd>
<p>&nbsp;When there are subtopics, the&nbsp;<code>PATH</code>&nbsp;thing doesn&#8217;t make sense,<br/>
&nbsp;so&nbsp;<code>manweb</code>&nbsp;doesn&#8217;t do it. </p>
<p> If you give subtopics, the <code>PATH</code> thing described above for one topic doesn&#8217;t apply.</dd></dl>
<p> If you give no parameters at all, <code>manweb</code> generates a URL for the web directory itself as described above for subdirectories. </p>
<p> The above is simplified by the assumption of a single web directory. In reality, the <code>webdir</code> keyword in the configuration file can specify a chain of web directories. <code>manweb</code> searches each one in turn, doing all the kinds of searches in each web directory before moving on to the next one. </p>
<h3>The Configuration File</h3>
<p> The default location of the <code>manweb</code> configuration file is <code>/etc/manweb.conf</code>. But you can override this with the environment variable <code>MANWEB_CONF_FILE</code>, and override that with the <code>-config</code> invocation option. </p>
<p> Lines starting with &quot;#&quot; are comments and are ignored, as are blank lines. </p>
<p> All other lines have the format <i>keyword</i>=<i>value</i>. The keywords defined are: </p>
<dl>
<dt>webdir</dt>
<dd>
&nbsp;&nbsp;<br/>
&nbsp;A colon-delimited sequence of directories to search for<br/>
&nbsp;documentation as described above.&nbsp;&nbsp;If you<br/>
&nbsp;don&#8217;t specify this, the default is&nbsp;<code>/usr/man/web</code>&nbsp;alone.</dd>
<dt>browser</dt>
<dd>
&nbsp;&nbsp;<br/>
&nbsp;The file specification&nbsp;<code>manweb</code>&nbsp;of the web browser&nbsp;<code>manweb</code><br/>
&nbsp;is to invoke<br/>
&nbsp;to display documentation&nbsp;(except when it uses&nbsp;<code>man</code>&nbsp;to display<br/>
&nbsp;a conventional man page).<br/>
&nbsp;If the file specification does not include a slash,&nbsp;<code>manweb</code><br/>
&nbsp;searches for the file in the PATH search path. </dd>
<p> If you don&#8217;t specify this, the default is the value of the<br/>
&nbsp;<code>BROWSER</code>&nbsp;environment variable, and if that is not set,<br/>
&nbsp;<code>lynx</code>. </p>
<p> Example: </p>
<pre>
# Configuration file for Manweb
webdir=/usr/share/manweb
browser=netscape
</pre>
<p>&nbsp; </p>
</dl>

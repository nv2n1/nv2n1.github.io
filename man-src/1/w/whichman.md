---

title: "whichman(1)"
name: "whichman"
section: "1"
letter: "w"
url: "/docs/linux/man/1-whichman/"
description: "whichman – show the location of a man page using a fault tolerant approximate matching algorithm"
---

<p>whichman – show the location of a man page using a fault tolerant approximate matching algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>whichman [-#ehIp][-t#] man-page-name</code></pre><h2>DESCRIPTION</h2>
<p><b>whichman</b> is a &quot;which&quot; alike search command for man pages. <b>whichman</b> searches the <b>MANPATH</b> environment variable. If this variable is not defined, then it uses <i>/usr/share/man:/usr/man:/usr/X11R6/man:</i> <i>/usr/local/share/man:/usr/local/man</i> by default.</p>
<p>Unlike &quot;which&quot; this program does not stop on the first match. The name should probably have been something like whereman as this is not a &quot;which&quot; at all. whichman shows all man-pages that match and allows you to identify the different sections to which the pages belong.</p>
<p><b>whichman</b> can handle international manpage path names for different languages. Man pages in different languages may be stored in .../man/&lt;country_code&gt;/man[1-9]/...</p>
<p>By default, <b>whichman</b> does fault tolerant approximate string matching. With a default tolerance level of: (strlen(searchpattern) - number of wildcards)/6 + 1</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-h</i></dt> 
<dd>Prints a little help/usage information.</dd> 
<dt><i>-I</i></dt> 
<dd>Do case sensitive search (default is case in-sensitive)</dd> 
<dt><i>-e</i></dt> 
<dd>Use exact matching when searching for a given man-page and the wildcards * and ? are disabled.</dd> 
<dt><i>-p</i></dt> 
<dd>print the actual tolerance level in front of the man page name.</dd> 
<dt><i>-# or -t#</i></dt> 
<dd>Set the fault tolerance level to #. The fault tolerance level is a integer # in the range 0-255. It specifies the maximum number of errors permitted in finding the approximate match. A tolerance_level of zero allows exact matches only but does NOT disable the wildcards * and ?.</dd>
</dl>
<p>The search key may contain the wildcards * and ? (but see -e option):</p>
<dl> 
<dt><b>'*'</b></dt> 
<dd>any arbitrary number of character</dd> 
<dt><b>'?'</b></dt> 
<dd>one character</dd>
</dl>
<p>The last argument to whichman is not parsed for options as the program needs at least one man-page-name argument. This means that <i>whichman -x</i> will not complain about a wrong option but search for the man-page named -x.</p> <h2>EXAMPLE</h2>
<p><i>whichman</i> print</p>
<p>This will e.g. find the man-pages: <br/> /usr/share/man/man1/printf.1.gz <br/> /usr/share/man/man3/printf.3.gz <br/> /usr/share/man/man3/rint.3.gz</p> <h2>BUGS</h2>
<p>The wildcards <b>'?'</b> and <b>'*'</b> can not be escaped. These characters function always as wildcards. This is however not a big problem since there is hardly any man-page that has these characters in its name.</p> <h2>AUTHOR</h2>
<p>Guido Socher (guido@linuxfocus.org)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ftff/">ftff</a></b>(1), <b><a href="/docs/linux/man/1-man/">man</a></b>(1)</p>

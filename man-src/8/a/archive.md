---
title: "archive(8)"
name: "archive"
section: "8"
letter: "a"
url: "/docs/linux/man/8-archive/"
description: "archive – Usenet article archiver"
---

<p>archive – Usenet article archiver</p> <h2>SYNOPSIS</h2>
<pre><code>archive [-cfr] [-a archive] [-i index] [-p pattern] [input]</code></pre><h2>DESCRIPTION</h2>
<p><b>archive</b> makes copies of files specified on its standard input. It is normally run either as a channel feed under <b>innd</b> or by a script before <b>news.daily</b> is run.</p>
<p><b>archive</b> reads the named <i>input</i> file, or standard input if no file is given. The input is taken as a sequence of lines; blank lines and lines starting with a number sign (&quot;#&quot;) are ignored. All other lines should specify the token of an article to archive. Every article is retrieved from a token, and the Xref header field is used to determine the target file in the archive directory. You can limit the targets taken from the Xref header field with the <b>-p</b> option.</p>
<p>Files are copied to a directory within the archive directory, <i>patharchive</i> in <i>inn.conf</i> (or some other directory given with <b>-a</b>). The default is to create a hierarchy that mimics a traditional news spool storage of the given articles; intermediate directories will be created as needed. For example, if the input token represents article 2211 in the newsgroup comp.sources.unix, <b>archive</b> will by default store the article as:</p>

<pre>    comp/sources/unix/2211
</pre>
<p>in the archive area. This can be modified with the <b>-c</b> and <b>-f</b> options.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b> <i>archive</i></dt> 
<dd>If the <b>-a</b> flag is given, its argument specifies the root of the archive area, instead of <i>patharchive</i> in <i>inn.conf</i>.</dd> 
<dt><b>-c</b></dt> 
<dd>If the <b>-c</b> flag is given, directory names will be flattened as described under the <b>-f</b> option. Then, additionally, all posts will be concatenated into a single file, appending to that file if it already exists. The file name will be &quot;YYYYMM&quot;, formed from the current time when <b>archive</b> is run. In other words, if given an article in comp.sources.unix on December 14th, 1998, the article would be appended to the file:  <pre>    comp.sources.unix/199812
    </pre> <p>in the archive area.</p> <p>Articles will be separated by a line containing only &quot;-----------&quot;.</p> </dd> 
<dt><b>-f</b></dt> 
<dd>If the <b>-f</b> flag is used, directory names will be flattened, replacing the slashes with the periods. In other words, article 2211 in comp.sources.unix will be written to:  <pre>    comp.sources.unix/2211
    </pre> <p>in the archive area.</p> </dd> 
<dt><b>-i</b> <i>index</i></dt> 
<dd>If the <b>-i</b> flag is used, <b>archive</b> will append one line to the file <i>index</i> for each article that it archives. This line will contain the destination file name, the Message-ID header field, and the Subject header field of the message, separated by spaces. If either header is missing (normally not possible if the article was accepted by <b>innd</b>), it will be replaced by &quot;&lt;none&gt;&quot;. The headers will be transformed using the same rules as are used to generate overview data (unfolded and then with tabs, CR, and LF replaced by spaces).</dd> 
<dt><b>-p</b> <i>pattern</i></dt> 
<dd>Limits the targets taken from the Xref header field to the groups specified in <i>pattern</i>. <i>pattern</i> is a <i>uwildmat</i> pattern matching newsgroups that you wish to have <b>archive</b> handle.</dd> 
<dt><b>-r</b></dt> 
<dd>By default, <b>archive</b> sets its standard error to <i>pathlog</i>/errlog. To suppress this redirection, use the <b>-r</b> flag.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>If the input is exhausted, <b>archive</b> will exit with a zero status. If an I/O error occurs, it will try to spool its input, copying it to a file. If there was no input filename, the standard input will be copied to <i>pathoutgoing</i>/archive and the program will exit. If an input filename was given, a temporary file named <i>input</i>.bch (if <i>input</i> is an absolute pathname) or <i>pathoutgoing</i>/<i>input</i>.bch (if the filename does not begin with a slash) is created. Once the input is copied, <b>archive</b> will try to rename this temporary file to be the name of the input file, and then exit.</p> <h2>EXAMPLES</h2>
<p>A typical <a href="/docs/linux/man/5-newsfeeds/">newsfeeds</a>(5) entry to archive most source newsgroups is as follows:</p>

<pre>    source-archive!\
        :!*,*sources*,!*wanted*,!*.d\
        :Tc,Wn\
        :&lt;pathbin&gt;/archive -f -i &lt;patharchive&gt;/INDEX
</pre>
<p>Replace &lt;pathbin&gt; and &lt;patharchive&gt; with the appropriate paths.</p> <h2>HISTORY</h2>
<p>Written by Rich $alz &lt;rsalz@uunet.uu.net&gt; for InterNetNews. Converted to POD by Russ Allbery &lt;eagle@eyrie.org&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), libinn_uwildmat(3), <a href="/docs/linux/man/5-newsfeeds/">newsfeeds</a>(5).</p>

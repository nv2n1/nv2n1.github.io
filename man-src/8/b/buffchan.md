---
title: "buffchan(8)"
name: "buffchan"
section: "8"
letter: "b"
url: "/docs/linux/man/8-buffchan/"
description: "buffchan – Buffered file-writing backend for INN"
---

<p>buffchan – Buffered file-writing backend for INN</p> <h2>SYNOPSIS</h2>
<pre><code>buffchan [-bru] [-c lines] [-C seconds] [-d directory] [-f num-fields] [-l lines] [-L seconds] [-m map] [-p pid-file] [-s format]</code></pre><h2>DESCRIPTION</h2>
<p><b>buffchan</b> reads lines from standard input and copies the initial fields in each line to the files named by the remaining fields on the line. <b>buffchan</b> is intended to be called by <b>innd</b> as an exploder feed.</p>
<p>The input is interpreted as a sequence of lines. Each line contains a fixed number of initial fields, followed by a variable number of filename fields. All fields in a line are separated by whitespace and do not contain any whitespace. The default number of initial fields is one.</p>
<p>For each line of input, <b>buffchan</b> writes the initial fields, separated by a space and followed by a newline, to each of the files named in the filename fields. The output files are kept open and are only flushed or closed based on the schedule given by the <b>-c</b>, <b>-C</b>, <b>-l</b>, and <b>-L</b> options.</p>
<p>As an exploder feed (see <a href="/docs/linux/man/5-newsfeeds/">newsfeeds</a>(5) for an explanation), <b>buffchan</b> interprets lines beginning with an exclamation point as commands. Besides &quot;!begin&quot; (which only marks the start of the feed), there are three supported commands:</p>
<dl> 
<dt>!flush [<i>site</i>]</dt> 
<dd>The flush command closes and reopens all open files. An optional site can be specified, in which case <b>buffchan</b> flushes only that file. This command is analogous to the &quot;ctlinnd flush&quot; command. This command can be sent via <b>innd</b> using &quot;ctlinnd send <i>buffchan-site</i> 'flush <i>site</i>'&quot;. <p>Applications can tell that flush has completed by renaming the file before issuing the command. When the original file name has reappeared, the flush is complete. If <a href="/docs/linux/man/3-fchmod/">fchmod</a>(3) is available, <b>buffchan</b> also changes the file to read-only while it's actively writing to it and changes it back to read/write once it has been closed. It will change the mode back to read-only only if it reopens the same file.</p> </dd> 
<dt>!drop [<i>site</i>]</dt> 
<dd>The drop command is similar to the flush command, except that no files are reopened. If given an argument, only the specified site is dropped; otherwise, all sites are dropped. (Note that a site will be restarted if the input stream mentions the site again.) <p>When a &quot;ctlinnd drop site&quot; command is sent, <b>innd</b> will automatically forward the command to <b>buffchan</b> if the site is listed as a funnel feeding into the <b>buffchan</b> exploder. To drop all sites, use &quot;ctlinnd send <i>buffchan-site</i> drop&quot;.</p> </dd> 
<dt>!readmap</dt> 
<dd>The map file specified with the <b>-m</b> option, if given, will be reloaded.</dd>
</dl>
<p>Once <b>buffchan</b> opens a file, it keeps it open (in the absence of a drop command). The input must therefore never specify more files than the maximum number of files a process may open.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Force the output to be buffered. (This is generally the default, but it may depend on the operating system.) If <b>-b</b> is given, a buffer size of BUFSIZ (a constant of the system standard I/O library) is used.</dd> 
<dt><b>-c</b> <i>lines</i></dt> 
<dd>If the <b>-c</b> flag is given, <b>buffchan</b> will close and reopen a file after every <i>lines</i> lines are written to the file.</dd> 
<dt><b>-C</b> <i>seconds</i></dt> 
<dd>If the <b>-C</b> flag is given, <b>buffchan</b> will close and reopen a file if it has been open for more than <i>seconds</i> seconds.</dd> 
<dt><b>-d</b> <i>directory</i></dt> 
<dd>By default, <b>buffchan</b> writes its output into the <i>pathoutgoing</i> directory. This flag may be used to specify a directory the program should change to before starting. If this flag is used, the default for the <b>-s</b> flag (see below) is changed to be a simple &quot;%s&quot; (in other words, output files are considered to be relative to <i>directory</i>).</dd> 
<dt><b>-f</b> <i>num-fields</i></dt> 
<dd>By default, each line is expected to contain one fixed field followed by some number of filename fields. If this flag is given, <i>num-fields</i> will be used as the number of initial fixed fields.</dd> 
<dt><b>-l</b> <i>lines</i></dt> 
<dd>If the <b>-l</b> flag is given, <b>buffchan</b> will flush the output after every <i>lines</i> lines are written to a file.</dd> 
<dt><b>-L</b> <i>seconds</i></dt> 
<dd>If the <b>-L</b> flag is given, <b>buffchan</b> will flush each output file every <i>seconds</i> seconds.</dd> 
<dt><b>-m</b> <i>map</i></dt> 
<dd>Map files translate the names in the filename fields on each line into filenames that should be used instead. It's used primarily when short names are used in <i>newsfeeds</i>, but the output files should use the full domain names of remote peers. <p>In the map file, blank lines and lines starting with a number sign (&quot;#&quot;) are ignored. All other lines should have two host names separated by a colon. The first field is the name that may appear in the input stream; the second field names the file to be used when the name in the first field appears.</p> <p>For example, the following map file may be used to map the short names used in the example below to the full domain names:</p>  <pre>    # This is a comment
    uunet:news.uu.net
    foo:foo.com
    munnari:munnari.oz.au
    </pre> </dd> 
<dt><b>-p</b> <i>pid-file</i></dt> 
<dd>If the <b>-p</b> option is given, <b>buffchan</b> will write a line containing its process ID (in text) to the specified file when it starts.</dd> 
<dt><b>-r</b></dt> 
<dd>By default, <b>buffchan</b> sends its error messages to <i>pathlog</i>/errlog. To suppress this redirection and send error messages to standard error, use the <b>-r</b> flag.</dd> 
<dt><b>-s</b></dt> 
<dd>The <b>-s</b> flag may be used to specify a format that maps a filename from the filename fields at the end of each line to an actual filename. This is a <a href="/docs/linux/man/3-sprintf/">sprintf</a>(3) format string that should contain a single instance of &quot;%s&quot;, which will be replaced with the value of the filename field (possibly after mapping with the map file from <b>-m</b>). The default value is <i>pathoutgoing</i>/&quot;%s&quot;.</dd> 
<dt><b>-u</b></dt> 
<dd>If the <b>-u</b> flag is used, the output will be unbuffered.</dd>
</dl> <h2>EXAMPLES</h2>
<p>If <b>buffchan</b> is invoked with &quot;-f 2&quot; and given the following input:</p>

<pre>    news.software.nntp &lt;1643@munnari.oz.au&gt; foo uunet
    news.software.nntp &lt;102060@litchi.foo.com&gt; uunet munnari
    comp.sources.unix &lt;999@news.foo.com&gt; foo uunet munnari
</pre>
<p>then the file <i>foo</i> in <i>pathoutgoing</i> will have these lines:</p>

<pre>    news.software.nntp &lt;1643@munnari.oz.au&gt;
    comp.sources.unix &lt;999@news.foo.com&gt;
</pre>
<p>the file <i>munnari</i> in <i>pathoutgoing</i> will have these lines:</p>

<pre>    news.software.nntp &lt;102060@litchi.foo.com&gt;
    comp.sources.unix &lt;999@news.foo.com&gt;
</pre>
<p>and the file <i>uunet</i> in <i>pathoutgoing</i> will have these lines:</p>

<pre>    news.software.nntp &lt;1643@munnari.oz.au&gt;
    news.software.nntp &lt;102060@litchi.foo.com&gt;
    comp.sources.unix &lt;999@news.foo.com&gt;
</pre>
<p>Using <b>buffchan</b> this way can be done in <i>newsfeeds</i> with for instance:</p>

<pre>    foo:*,@misc.*:Ap,Tm:buffchan!
    munnari:*,@rec.*:Ap,Tm:buffchan!
    uunet:*:Ap,Tm:buffchan!
    buffchan!:*:Tx,WGm*:&lt;pathbin&gt;/buffchan -f 2
</pre>
<p>It will generate the examples above. See the &quot;W&quot; flag in <a href="/docs/linux/man/5-newsfeeds/">newsfeeds</a>(5) for how to parameterize the output.</p> <h2>HISTORY</h2>
<p>Written by Rich $alz &lt;rsalz@uunet.uu.net&gt; for InterNetNews. Converted to POD by Russ Allbery &lt;eagle@eyrie.org&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ctlinnd/">ctlinnd</a>(8), <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), <a href="/docs/linux/man/8-innd/">innd</a>(8), <a href="/docs/linux/man/5-newsfeeds/">newsfeeds</a>(5).</p>

---
title: "batcher(8)"
name: "batcher"
section: "8"
letter: "b"
url: "/docs/linux/man/8-batcher/"
description: "batcher – Article batching for InterNetNews"
---

<p>batcher – Article batching for InterNetNews</p> <h2>SYNOPSIS</h2>
<pre><code>batcher [-rv] [-a articles] [-A total-articles] [-b size] [-B total-size] [-i string] [-N batches] [-p process] [-s separator] host [input]</code></pre><h2>DESCRIPTION</h2>
<p><b>batcher</b> reads a list of files and prepares news batches for the specified host. It is generally used to prepare UUCP feeds, but the resulting batches can be used by any application that uses <a href="/docs/linux/man/1-rnews/">rnews</a>(1) to inject the articles. It is normally invoked by a script run out of cron that uses <b>shlock</b> to lock the host, followed by <b>ctlinnd</b> to flush the batch file. See <a href="/docs/linux/man/8-send-uucp/">send-uucp</a>(8) for a front-end for <b>batcher</b>.</p>
<p><b>batcher</b> reads the file <i>input</i>, or standard input if no file is given. If <i>input</i> is a relative file name, it is assumed to be in <i>pathoutgoing</i> as set in <i>inn.conf</i>. Blank lines and lines starting with a number sign (&quot;#&quot;) are ignored. All other lines in the input should consist of one or two fields separated by a single space. The first field is the storage API token of an article. The second field, if present, specifies the size of the article in bytes.</p>
<p>By default, batches are written to standard output (which isn't very useful if more than one batch is output), but see the <b>-p</b> option.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b> <i>articles</i></dt> 
<dd>This flag limits the number of articles included in each batch. The default is no limit. A new batch will be started when either the total bytes or the number of articles written exceeds the specified limits.</dd> 
<dt><b>-A</b> <i>total-articles</i></dt> 
<dd>Limits the total number of articles written for all batches. As soon as the total number of articles written to batches reaches or exceeds <i>total-articles</i>, all additional articles in the input will be deferred. The default is no limit.</dd> 
<dt><b>-b</b> <i>size</i></dt> 
<dd>This flag sets the size limit for each batch; as soon as at least this much data has been written out, a new batch will be started. The default size is 60 KB. Using &quot;-b 0&quot; will allow unlimited batch sizes.</dd> 
<dt><b>-B</b> <i>total-size</i></dt> 
<dd>Limits the total number of bytes written for all batches. As soon as the total bytes written to batches reaches or exceeds <i>total-size</i>, all additional articles in the input will be deferred. The default is no limit.</dd> 
<dt><b>-i</b> <i>string</i></dt> 
<dd>A batch starts with an identifying line to specify the unpacking method to be used on the receiving end. When this flag is used, <i>string</i>, followed by a newline, will be output at the start of each batch. The default is to have no initial string (under the assumption that either the processor specified with the <b>-p</b> flag or some other later process will add the appropriate line).</dd> 
<dt><b>-N</b> <i>batches</i></dt> 
<dd>Limits the total number of batches written. As soon as the number of batches written reaches or exceeds <i>batches</i>, all additional articles in the input will be deferred. The default is no limit.</dd> 
<dt><b>-p</b> <i>process</i></dt> 
<dd>By default, batches are written to standard output, which is not useful when more than one output batch is created. If this option is given, each batch will instead be fed via a pipe to the shell command <i>process</i>. The <i>process</i> argument must be an <a href="/docs/linux/man/3-sprintf/">sprintf</a>(3) format string, which may have a single &quot;%s&quot; parameter that will be replaced with the host name. <p>A common value is:</p>  <pre>    ( echo '#! gunbatch' ; exec gzip -c ) | uux - -r -z %s!rnews
    </pre> <p>which generates gzip-compressed batches and feeds them to <b>uux</b>.</p> </dd> 
<dt><b>-r</b></dt> 
<dd>By default, <b>batcher</b> reports errors to <i>pathlog</i>/errlog. To suppress this redirection and report errors to standard error, use the <b>-r</b> flag.</dd> 
<dt><b>-s</b> <i>separator</i></dt> 
<dd>Each article in a batch starts with a separator line that indicates the size of the article. <i>separator</i> must be an <a href="/docs/linux/man/3-sprintf/">sprintf</a>(3) string, which may have a single &quot;%ld&quot; in the string that will be replaced with the size of the article. If the separator is not empty, a newline will also be appended to it when it is added to the beginning of each article. <p>The default separator is:</p>  <pre>    #! rnews %ld
    </pre> <p>and this should rarely be changed.</p> </dd> 
<dt><b>-v</b></dt> 
<dd>Upon exit, <b>batcher</b> reports statistics via syslog. With this flag, the statistics will also be printed to standard output.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>If the input is exhausted and all batches are created successfully, <b>batcher</b> will exit with a zero status.</p>
<p>If any of the limits specified with <b>-A</b>, <b>-B</b>, or <b>-N</b> flags are reached, or if there is an error in writing a batch, <b>batcher</b> will try to spool the remaining input by copying it to a file as follows:</p>
<ul> <li>If there was no input filename, the remaining input will be copied to <i>pathoutgoing</i>/<i>host</i>.</li> <li>If an input filename was given, the remaining input will be copied to a temporary file named by appending &quot;.bch&quot; to the end of <i>input</i> (and qualified by adding <i>pathoutgoing</i> if <i>input</i> was not a fully qualified path). If this happens successfully, <b>batcher</b> will then try to rename this temporary file to <i>input</i> (thus replacing <i>input</i> with a copy of itself with all of lines for the successfully batched articles removed).</li>
</ul>
<p>Upon receipt of an interrupt or termination signal, <b>batcher</b> will finish batching the current article, close the batch, and then rewrite the batch file as described above.</p> <h2>HISTORY</h2>
<p>Written by Rich $alz &lt;rsalz@uunet.uu.net&gt; for InterNetNews. Rewritten by Russ Allbery &lt;eagle@eyrie.org&gt; in POD.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ctlinnd/">ctlinnd</a>(8), <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), <a href="/docs/linux/man/5-newsfeeds/">newsfeeds</a>(5), <a href="/docs/linux/man/1-rnews/">rnews</a>(1), <a href="/docs/linux/man/8-send-uucp/">send-uucp</a>(8), shlock(8).</p>

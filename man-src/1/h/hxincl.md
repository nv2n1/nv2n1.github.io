---
title: "hxincl(1)"
name: "hxincl"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hxincl/"
description: "hxincl – expand included HTML or XML files"
---

<p>hxincl – expand included HTML or XML files</p> <h2>SYNOPSIS</h2>
<p>hxincl [ -x ] [ -f ] [ -s name=subst ] [ -s name=subst ]... [ -b base ] [ file-or-URL ]</p><p>hxincl -M target [ -s name=subst ] [ -s name=subst ]... [ -b base ] [ -G ] [ file-or-URL ]</p><h2>DESCRIPTION</h2>
<p>Without <b>-M</b>, the <b>hxincl</b> command copies an HTML or XML file to standard output, looking for comments with a certain structure. Such a comment is replaced by the file whose name is given as the attribute of the directive. For example:</p>

<pre>...&lt;!-- include &quot;foo.html&quot; --&gt;...
</pre>
<p>will be replaced by the content of the file <i>foo.html</i>.</p>
<p>The comment is replaced by</p>

<pre>&lt;!-- begin-include &quot;foo.html&quot; --&gt;
</pre>
<p>before the included text and</p>

<pre>&lt;!-- end-include &quot;foo.html&quot; --&gt;
</pre>
<p>after it. These comments make it possible to run <b>hxincl</b> on the resulting file again to update the inclusions.</p>
<p>Single quotes are allowed instead of double quotes. And if the file name contains no spaces, the quotes may also be omitted.</p>
<p>With <b>-M</b>, the <b>hxincl</b> command outputs a line of dependencies that is suitable for inclusion in a Makefile. The <i>target</i> is the target of the Makefile rule and <b>hxincl</b> will list after the ':' all the files that are included, recursively. E.g., the result of</p>

<pre>hxincl -M myfile.html inputfile
</pre>
<p>might be</p>

<pre>myfile.html: foo.html bar.html
</pre>
 <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-x</b></dt> 
<dd>Use XML conventions: empty elements are written with a slash at the end: &lt;IMG /&gt;.</dd> 
<dt><b>-b</b><i> base</i></dt> 
<dd>Sets the base URL for resolving relative URLs. By default the file given as argument is the base URL.</dd> 
<dt><b>-f</b></dt> 
<dd>Removes the comments after including the files. This means <b>hxincl</b> cannot be run on the resulting file later to update the inclusions. (Mnemonic: <b>f</b>inal or <b>f</b>rozen.)</dd> 
<dt><b>-s</b><i> name=substitution</i></dt> 
<dd>Include a different file than the one mentioned in the directive. If the comment is  <pre>&lt;!-- include &quot;name&quot; --&gt;
    </pre> <p>the file <i>substitution</i> is included instead. And if the file name in the comment includes a variable called <i>name</i> delimited by %, e.g.,</p>  <pre>&lt;!-- include &quot;xxx-%name%&quot; --&gt;
    </pre> <p>then %<i>name</i>% is replaced by <i>substitution</i> and thus the file xxx-<i>substitution</i> is included. The option <b>-s</b> may occur multiple times. %-delimited variables are expanded recursively, i.e., if the substitution text contains a variable, that variable is expanded, too. E.g., if the two options <b>-s name=%p1%.rrr</b> and <b>-s p1=subst</b> are given, then the &quot;xxx-%name%&quot; will expand to &quot;xxx-subst.rrr&quot;.</p> </dd> 
<dt><b>-M</b><i> target</i></dt> 
<dd>Instead of outputting the input file with all inclusions expanded, output just the list of all files that the input includes, recursively, in the form of a rule that is suitable for a Makefile. The <i>target</i> is printed as the target of that rule.</dd> 
<dt><b>-G</b></dt> 
<dd>Suppress error messages if a file to include cannot be found. (Only with <b>-M</b>.)</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operand is supported:</p>
<dl> 
<dt><i>file-or-URL</i></dt> 
<dd>The name of an HTML or XML file or the URL of one. If absent, standard input is read instead.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The following exit values are returned:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful completion.</dd> 
<dt><b>&gt; 0</b></dt> 
<dd>An error occurred in the parsing of one of the HTML or XML files.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>To use a proxy to retrieve remote files, set the environment variables <b>http_proxy</b> or <b>ftp_proxy</b>. E.g., <b>http_proxy=&quot;http://localhost:8080/&quot;</b></p> <h2>BUGS</h2>
<p>Assumes UTF-8 as input. Doesn't expand character entities. Instead pipe the input through <b>hxunent</b>(1) and <b>asc2xml</b>(1) to convert it to UTF-8.</p>
<p>Remote files (specified with a URL) are currently only supported for HTTP. Password-protected files or files that depend on HTTP &quot;cookies&quot; are not handled. (You can use tools such as <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) or <b><a href="/docs/linux/man/1-wget/">wget</a></b>(1) to retrieve such files.)</p> <h2>SEE ALSO</h2>
<p><b>asc2xml</b>(1), <b>hxnormalize</b>(1), <b>hxnum</b>(1), <b>hxprune</b>(1), <b>hxtoc</b>(1), <b>hxunent</b>(1), <b>xml2asc</b>(1), <b>UTF-8</b> (RFC 2279)</p>

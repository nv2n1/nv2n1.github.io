---

title: "eruby(1)"
name: "eruby"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eruby/"
description: "eruby – Embedded Ruby Language"
---

<p> eruby &#8211; Embedded Ruby Language</p>
<h2>SYNOPSIS</h2>
<p> eruby [options] [inputfile]</p>
<h2>DESCRIPTION</h2>
<p> eruby interprets a Ruby code embedded text file. For example, eruby enables you to embed a Ruby code to a HTML file. A Ruby block starts with `&lt;%&#8217; and ends with `%&gt;&#8217;. eRuby replaces the block with its output. If `&lt;%&#8217; is followed by `=&#8217;, eRuby replaces the block with a value of the block. If `&lt;%&#8217; is followed by `#&#8217;, the block is ignored as a comment.</p>
<h2>OPTIONS</h2>
<dl>
<dd> <code>-d, --debug</code> set debugging flags (set $DEBUG to true)</dd>
<dd> <code>-Kkcode</code> specifies KANJI (Japanese) code-set</dd>
<dd> <code>-Mmode</code> specifies runtime mode </dd>
<pre>
    f: filter mode
    c: CGI mode
    n: NPH-CGI mode
</pre>
<dd> <code>-C charset</code> specifies charset parameter for Content-Type</dd>
<dd> <code>-n, --noheader</code> disables CGI header output</dd>
<dd> <code>-v, --verbose</code> enables verbose mode</dd>
<dd> <code>--version </code> print version information and exit</dd></dl>
<h2>AUTHOR</h2>
<p> Shugo Maeda &lt;shugo [at] ruby-lang.org&gt; </p>

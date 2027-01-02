---
title: "sgmlpre(1)"
name: "sgmlpre"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sgmlpre/"
description: "sgmlpre – handle SGML conditionalization for SGML-tools"
---

<p>sgmlpre – handle SGML conditionalization for SGML-tools</p> <h2>SYNOPSIS</h2>
<pre><code>sgmlpre [options] ...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>sgmlpre</b> commands. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page for sgmlpre.</p>
<p><b>sgmlpre</b> is a program that handle SGML conditionalization for SGML-tools</p>
<p>It is used by other programs in sgml-tools (v1), and usually normal user does not need to use this program directly by himself.</p>
<p>Following is quoted from the header in the source code.</p>
<dl> 
<dt>(Begin Quotes)</dt> 
<dd> <p><b>sgmlpre</b> -- handle SGML conditionalization for SGML-tools by Eric S. Raymond &lt;esr@thyrsus.com&gt;, 3 Nov 1997</p> <p>Filter SGML according to conditionalizing markup. Argument/value pairs from the command line are matched against the attributes of &lt;#if&gt; and &lt;#unless&gt; tags. Spans between &lt;#if&gt;/&lt;/#if&gt; are passed through unaltered if there is no attribute mismatch; spans between &lt;#unless&gt;&lt;/#unless&gt; are passed if there is at least one attribute mismatch. An attribute mismatch happens if an attribute occurs in both the command-line arguments and the tag, but the values do not match. Value matching is by string equality, except that &quot;|&quot; is interpreted as an alternation character. Even if a span is not passed through, its newlines are (this to avoid messing up the line numbers in error messages).</p> <p>This lexer requires flex. Limitations; attribute names may only be 256 chars long, values may be only 16384 (YY_BUF_SIZE) characters long. Doesn't do checking that only &lt;/if&gt; matches &lt;if&gt; and &lt;/unless&gt; matches &lt;unless&gt; (that would need a stack and introduce another limit).</p> </dd> 
<dt>(End Quotes)</dt> 

</dl> <h2>OPTIONS</h2>
<p>The program does not support normal command line options.</p> <h2>SEE ALSO</h2>
<p>For a complete description, see the header in the source archive.</p> <h2>AUTHOR</h2>
<p><b>sgmlpre</b> was written by Eric S. Raymond &lt;esr@thyrsus.com&gt;, 3 Nov 1997.</p>
<p>This manual page was written by Taketoshi Sano &lt;sano@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others). Currently maintained by Agustin Martin &lt;agustin6martin AT gmail com&gt;.</p>

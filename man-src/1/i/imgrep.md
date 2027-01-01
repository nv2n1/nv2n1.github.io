---
title: "imgrep(1)"
name: "imgrep"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imgrep/"
description: "imgrep – search for mail/news messages"
---

<p>imgrep – search for mail/news messages</p> <h2>SYNOPSIS</h2>
<pre><code>imgrep [OPTIONS] [FOLDER] [RANGE]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>imgrep</i> command enumerates mail/news messages matched given patterns.</p>
<p>This command is provided by IM (Internet Message).</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-s, --src=FOLDER,FOLDER...</i></dt> 
<dd>message source: &quot;+folder:[range[,range..]]&quot;. <p>&quot;--src=+xxx&quot; is equivalent to &quot;+xxx&quot;.</p> </dd> 
<dt><i>-f, --format=STRING</i></dt> 
<dd>Output format: &quot;number&quot;, &quot;folder&quot;, or &quot;path&quot;. <p>(default: &quot;number&quot; for single target folder, &quot;path&quot; for multiple target folders)</p> </dd> 
<dt><i>-c, --casefold={on,off}</i></dt> 
<dd>Case sensitivity. (This option affects both fieldname and pattern.) <p>Default value is &quot;on&quot;.</p> </dd> 
<dt><i>-e, --expression=STRING</i></dt> 
<dd>Search expression: <p>Usable keyword</p>  <pre>        &amp; &amp;&amp;    logical AND
        | ||    logical OR
        !       logical NOT
        ( )     parens
        fieldname=pattern       search pattern for the field
    </pre> <p>Special fieldname:</p>  <pre>        head    Entire header
        body    Entire body
        all     Entire message
    </pre> </dd> 
<dt><i>-d, --delimiter=STRING</i></dt> 
<dd>Mail header delimiter. <p>Default value is &quot;\n\n|\n----\n&quot;.</p> </dd> 
<dt><i>-D, --dupchecktarget=STRING</i></dt> 
<dd>Duplicate check target ('none', 'message-id', or 'message-id+subject'). Default value is 'none'.</dd> 
<dt><i>-q, --quiet={on,off}</i></dt> 
<dd>Do not show any messages.</dd> 
<dt><i>-v, --verbose={on,off}</i></dt> 
<dd>Print verbose messages when running.</dd> 
<dt><i>--debug=DEBUG_OPTION</i></dt> 
<dd>Print debug messages when running.</dd> 
<dt><i>-h, --help</i></dt> 
<dd>Display help message and exit.</dd> 
<dt><i>--version</i></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>IM (Internet Message) is copyrighted by IM developing team. You can redistribute it and/or modify it under the modified BSD license. See the copyright file for more details.</p>

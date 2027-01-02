---
title: "x2gooptionsstring(1)"
name: "x2gooptionsstring"
section: "1"
letter: "x"
url: "/docs/linux/man/1-x2gooptionsstring/"
description: "x2gooptionsstring – X2Go Agent Options String Manipulator and Extractor"
---

<p>x2gooptionsstring – X2Go Agent Options String Manipulator and Extractor</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>x2gooptionsstring</b> <b>--help</b>|<b>-h</b>|<b>-?</b></dt> 
 
<dt><b>x2gooptionsstring</b> <b>--man</b></dt> 
 
<dt><b>x2gooptionsstring</b> [&lt;<b>--mode</b>|<b>-m</b>&gt;&lt;<b>=</b>| &gt;<b>t</b>[<b>ransform</b>]|<b>-t</b>] [<b>--compact</b>|<b>-c</b>] [<b>--base64</b>|<b>-b</b>] [<b>--debug</b>|<b>-d</b>] [<b>--</b>] <i>options_string</i> [<b>+</b>]|<b>-</b><i>key</i>[<b>=</b><i>value</i>] ...</dt> 
 
<dt><b>x2gooptionsstring</b> &lt;<b>--mode</b>|<b>-m</b>&gt;&lt;<b>=</b>| &gt;<b>e</b>[<b>xtract</b>]|<b>-e</b> [<b>--base64</b>|<b>-b</b>] [<b>--debug</b>|<b>-d</b>] [<b>--</b>] <i>options_string</i> <i>key</i>[<b>=</b><i>value</i>] ...</dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>x2gooptionsstring</b> is a utility for manipulating and extracting data from options strings as passed to <b>X2Go/NX Agent</b>. For more information about supported options strings, refer to the OPTIONS STRINGS section in the X2Go::Server::Agent::NX::Options documentation.</p>
<p>For full support of options string, which are allowed (but not recommended) to include binary data, the special <b>--base64</b>|<b>-b</b> switch is supported. If given, all arguments other than flags must be base64-encoded (making it possible to pass binary data via shells, for instance). The program's output, minus potentially debugging messages, will also be base64-encoded.</p>
<p>Currently, two modes are supported:</p>
<dl> 
<dt>Transform (default)</dt> 
<dd>Transformation mode is enabled by default if no mode has been explicitly selected. <p>Call this program with optional flags, the options string as the first parameter and the transformations to be carried out as additional parameters. At least one additional parameter (i.e., a transformation) must be provided. Transformations are described here briefly, but also in the TRANSFORMATIONS section in the X2Go::Server::Agent::NX::Options documentation.</p> <p>It can either add, remove or replace components.</p> <p>To add or replace a component, pass <i>key</i>[<b>=</b><i>value</i>] or <b>+</b><i>key</i>[<b>=</b><i>value</i>] as a parameter. The latter syntax is useful if <i>key</i> starts with a dash and would therefore be interpreted as a removal operation. If the options string does not include a <b>key</b> key, it will be appended to the end of the options string. If it already exists, either with no value or a different value, the component will be replaced with the provided value.</p> <p>To fully remove a component, pass <b>-</b><i>key</i>. To only remove it if it is set to a specific value, pass <b>-</b><i>key</i><b>=</b><i>value</i>.</p> <p>Use the <b>--compact</b> option to minimize the original options string, removing duplicated and empty entries.</p> <p>Assuming no error happened, the resulting options string is written to <b>stdout</b>.</p> </dd> 
<dt>Extract</dt> 
<dd>Extraction mode must be explicitly requested using the <b>-e</b> or &lt;<b>--mode</b>|<b>-m</b>&gt;&lt;<b>=</b>| &gt;<b>e</b>[<b>xtract</b>] flags. <p>Call this program with optional flags, the options string as the first parameter and key-value pairs to be extracted as additional parameters. At least one additional parameter (i.e., a key-value pair to extract) must be provided.</p> <p>A degenerated key-value pair without an explicit value can be used to test for the existence of a key and extract its value at the same time.</p> <p>A full, proper key-value pair can be used to test for the existence of a key-value pair exactly as provided.</p> <p>Assuming no error happened, the extracted key-value pairs will be written to <b>stdout</b>. Each pair will be base64-encoded and, if multiple key-value pairs to extract have been provided, delimited via <b>pipe</b> characters (&quot;|&quot;).</p> <p>Key-value pairs which haven't been found in the original options string, as well as potentially an empty key-value pair, will be represented as empty fields.</p> </dd>
</dl>
<p>Refer to the OPTIONS PARSING section for a description of when and how to terminate options passed to this program.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b>|<b>-?</b>|<b>-h</b></dt> 
<dd>Print a brief help message and exits.</dd> 
<dt><b>--man</b></dt> 
<dd>Prints the manual page and exits.</dd> 
<dt><b>--debug</b>|<b>-d</b></dt> 
<dd>Enables noisy debug output.</dd> 
<dt><b>-t</b></dt> 
<dd>Shorthand for <b>--mode=transform</b>.</dd> 
<dt><b>-e</b></dt> 
<dd>Shorthand for <b>--mode=extract</b>.</dd> 
<dt>&lt;<b>--mode</b>|<b>-m</b>&gt;&lt;<b>=</b>| &gt;<i>mode string</i></dt> 
<dd>Selects a specific program mode. <p>Currently, the following mode strings are supported:</p> </dd>
</dl> <ul> <li>transform</li> <li>extract</li>
</ul> <p>Mode strings can be abbreviated, as long as the abbreviation is uniquely selecting one mode exactly.</p> <dl> 
<dt><b>--compact</b>|<b>-c</b></dt> 
<dd>Remove duplicate and empty entries after the initial parsing. The order of arguments is preserved in a first-seen fashion. <p>This option is only available in <b>transformation mode</b>. It will be silently ignored in <b>extraction mode</b>, as compaction is a pre-requisite and done automatically during extraction.</p> </dd> 
<dt><b>--base64</b>|<b>-b</b></dt> 
<dd>Enable a special full base64 mode. <p>Any binary data can be given and output by this program in this mode, even when operating on a shell.</p> <p>Input parameters must always be provided encoded in base64 form.</p> <p>Likewise, the program will always output data encoded in a base64 form. Since key-value pairs returned in extraction mode are already base64-encoded and delimited with a character that is not legal in the base64 encoding, this flag does not modify the extraction's mode output (i.e., you will <b>not</b> have to decode the output data twice).</p> </dd>
</dl> <h3>OPTIONS PARSING</h3>
<p>You can terminate program options parsing via a standard double-dash (<b>--</b>) pseudo-option. It is <b>highly recommended</b> to always do so.</p>
<p>If you pass removal transformation operations or an extraction key-value pair starts with a dash (<b>-</b>), passing the options terminator is <b>mandatory</b>, even if no actual options are used. Otherwise, transformation operations or extraction key-value pairs will be interpreted as options to the program, which will almost certainly lead to an error.</p>
<p>For example, passing &quot;-clipboard&quot; as a transformation operation without a previous options terminator will be interpreted as the option &quot;-c&quot;, with the rest of the string modified into &quot;-lipboard&quot;. Since this program does not accept an option called &quot;-l&quot;, it will terminate with an error. Even if the program does not terminate with an error due to an unknown option being supplied, a degradation into options is certainly not what the original transformation operation was supposed to represent.</p> <h2>EXAMPLES</h2> <h3>TRANSFORMATIONS</h3>
<p>For an options string such as</p>

<pre> nx/nx,clipboard=both,foo:50
</pre>

<p>calling x2gooptionsstring '--' 'nx/nx,clipboard=both,foo:50' '-clipboard' shall return</p>
<pre> nx/nx,foo:50
</pre>
<p>while calling x2gooptionsstring '--' 'nx/nx,clipboard=both,foo:50' '-clipboard=server' shall return</p>

<pre> nx/nx,clipboard=both,foo:50
</pre>
<p>Calling &quot;x2gooptionsstring '--' 'nx/nx,clipboard=both,foo:50' 'bar'&quot; shall return</p>

<pre> nx/nx,clipboard=both,foo,bar:50
</pre>
<p>and calling x2gooptionsstring '--' 'nx/nx,clipboard=both,foo:50' '+-bar' 'foo=gulp' '-clipboard=client' shall return</p>

<pre> nx/nx,clipboard=both,foo=gulp,-bar:50
</pre> <p>For an options string such as</p>

<pre> nx/nx,clipboard=both,foo=bar,bar=baz,foo=oof:50
</pre>

<p>you can get a compacted version by cheating a bit and providing a transformation which will certainly be a no-operation using x2gooptionsstring '-c' '--' 'nx/nx,clipboard=both,foo=bar,bar=baz,,foo=oof,:50' '-', which shall return</p>
<pre> nx/nx,clipboard=both,foo=oof,bar=baz:50
</pre> <h3>EXTRACTIONS</h3>
<p>For an options string such as</p>

<pre> nx/nx,clipboard=both,foo=bar,-=-,,bar=baz,foo=oof:50
</pre>

<p>Calling x2gooptionsstring '-e' '--' 'nx/nx,clipboard=both,foo=bar,-=-,bar=baz,foo=oof,:50' 'foo' shall return</p>
<pre> Zm9vPW9vZg==
</pre>
<p>while calling x2gooptionsstring '-e' '--' 'nx/nx,clipboard=both,foo=bar,-=-,bar=baz,foo=oof,:50' 'bar' '' 'clipboard=none' '-' shall return</p>

<pre> YmFyPWJheg==|||LT0t
</pre> <h2>AUTHOR</h2>
<p>This manual has been written by Mihai Moldovan &lt;ionic@ionic.de&gt; &lt;mailto:ionic@ionic.de&gt; for the X2Go project (&lt;https://www.x2go.org&gt;).</p>

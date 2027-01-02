---
title: "fy-testsuite(1)"
name: "fy-testsuite"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fy-testsuite/"
description: "fy-tool – fy-tool documentation"
---

<p>fy-tool – fy-tool documentation</p> <h2>SYNOPSIS</h2>
<p>fy-tool [OPTIONS] [&lt;file&gt; ...]</p><p>fy-dump [OPTIONS] [&lt;file&gt; ...]</p><p>fy-testsuite [OPTIONS] &lt;file&gt;</p><p>fy-filter [OPTIONS] [-f*FILE*] [&lt;path&gt; ...]</p><p>fy-join [OPTIONS] [-T*PATH*] [-F*PATH*] [-t*PATH*] [&lt;file&gt; ...]</p><p>fy-ypath [OPTIONS] &lt;ypath-expression&gt; [&lt;*file&gt; ...]</p><p>fy-compose [OPTIONS] [&lt;file&gt; ...]</p><h2>DESCRIPTION</h2>
<p><b>fy-tool</b> is a general YAML/JSON manipulation tool using <i>libfyaml</i>. Its operation is different depending on how it's called, either via aliases named <i>fy-dump</i>, <i>fy-testsuite</i>, <i>fy-filter</i>, <i>fy-join</i>, or via the <i>--dump</i>, <i>--testsuite</i>, <i>--filter</i>, <i>--join</i>, <i>--ypath</i> and <i>--compose</i> options.</p> <ul> <li>In <i>dump</i> mode it will parse YAML/JSON input files and output YAML/JSON according to the output format options.</li> <li>In <i>testsuite</i> mode it will parse a single YAML input file and output yaml testsuite reference output.</li> <li>In <i>filter</i> mode it will parse YAML/JSON files and output YAML/JSON output filtered according to the given option.</li> <li>In <i>join</i> mode it will parse YAML/JSON files and join them into a single YAML/JSON document according to the given command line options.</li> <li>In <i>ypath</i> mode it will parse YAML/JSON files and execute a ypath query which will output a document stream according to the results. This is an experimental mode under development, where the syntax is not yet decided completely.</li> <li>In <i>compose</i> mode, it operates similarly to dump, but the document tree is created using the built-in composer API.</li>
</ul><h2>OPTIONS</h2>
<p>A number of options are common for all the different modes of operation and they are as follows: Common options.INDENT 0.0</p>
<dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Quiet operation, does not output informational messages at all.</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display usage information.</dd>
</dl><dl> 
<dt><b>-v, --version</b></dt> 
<dd>Display version information.</dd>
</dl><dl> 
<dt><b>-I DIR, --include=DIR</b></dt> 
<dd>Add the <i>DIR</i> directory to the search path which will be used to locate a YAML/JSON file. The default path is set to &quot;&quot;</dd>
</dl><dl> 
<dt><b>-d LEVEL, --debug-level=LEVEL</b></dt> 
<dd>Set the minimum numeric debug level value of the library to <i>LEVEL</i>. The numeric value must be in the range of 0 to 4 and their meaning is as follows:</dd>
</dl> <ul> <li><b>0</b> (<i>DEBUG</i>) <p>Internal library debugging messages. No output is produced when the library was compiled with <i>--disable-debug</i></p> </li> <li><b>1</b> (<i>INFO</i>) <p>Informational messages about the internal operation of the library.</p> </li> <li><b>2</b> (<i>NOTICE</i>) <p>Messsages that could require attention.</p> </li> <li><b>3</b> (<i>WARNING</i>) <p>A warning message, something is wrong, but operation can continue. This is the default value.</p> </li> <li><b>4</b> (<i>ERROR</i>) <p>A fatal error occured, it is impossible to continue.</p> </li>
</ul>
<p>The default level is 3 (<i>WARNING</i>), which means that messages with level 3 and higher will be displayed.</p><p><br/>
Parser Options.INDENT 0.0</p><dl> 
<dt><b>-j JSONOPT, --json=JSONOPT</b></dt> 
<dd>Marks the input files as JSON or YAML accordingly to:</dd>
</dl> <ul> <li><b>no</b> <p>The input files are always in YAML mode.</p> </li> <li><b>force</b> <p>The input files are always set to JSON mode.</p> </li> <li><b>auto</b> <p>The input files are set to JSON mode automatically when the file's extension is <i>.json</i>. This is the default.</p> </li>
</ul><p>JSON support is complete so all valid JSON files are parsed according to JSON rules, even where those differ with YAML rules. <br/> <br/>
</p> <dl> 
<dt><b>--yaml-1.1</b></dt> 
<dd>Force YAML 1.1 rules, when input does not specify a version via a directive.</dd>
</dl><dl> 
<dt><b>--yaml-1.2</b></dt> 
<dd>Force YAML 1.2 rules, when input does not specify a version via a directive.</dd>
</dl><dl> 
<dt><b>--yaml-1.3</b></dt> 
<dd>Force YAML 1.3 rules, when input does not specify a version via a directive. This option is experimental since the 1.3 spec is not yet released.</dd>
</dl><dl> 
<dt><b>--disable-accel</b></dt> 
<dd>Disable use of acceleration features; use less memory but potentially more CPU.</dd>
</dl><dl> 
<dt><b>--disable-buffering</b></dt> 
<dd>Disable use stdio bufferring, reads will be performed via unix fd reads. This may reduce latency when reading from a network file descriptor, or similar.</dd>
</dl><dl> 
<dt><b>--disable-depth-limit</b></dt> 
<dd>Disable the object depth limit, which is usually set to a value near 60. Using this option is is possible to process even pathological inputs when using the default non-recursive build mode.</dd>
</dl><dl> 
<dt><b>--prefer-recursive</b></dt> 
<dd>Prefer recursive build methods, instead of iterative. This field is merely here for evaluation purposes and will be removed in a future version.</dd>
</dl><dl> 
<dt><b>--sloppy-flow-indentation</b></dt> 
<dd>Use sloppy flow indentation, where indentation is not taken into account in flow mode, even when the input is invalid YAML according to the spec.</dd>
</dl><dl> 
<dt><b>--ypath-aliases</b></dt> 
<dd>Process aliases using ypaths. Experimental option.</dd>
</dl><dl> 
<dt><b>--streaming</b></dt> 
<dd>Only valid when in <b>dump</b> mode, enables streaming mode. This means that no in-memory graph tree is constructed, so indefinite and arbitrary large YAML input streams can be processed. <p>Note that in streaming mode:</p> </dd>
</dl> <ul> <li>Key duplication checks are disabled.</li> <li>No reording of key order is possible when emitting (i.e. <i>--sort</i> is not available).</li> <li>Alias resolution is not available (i.e. <i>--resolve</i>).</li>
</ul>
<p><br/>
Resolver Options.INDENT 0.0</p><dl> 
<dt><b>-r, --resolve</b></dt> 
<dd>Perform anchor and merge key resolution. By default this option is disabled.</dd>
</dl><dl> 
<dt><b>-l, --follow</b></dt> 
<dd>Follow aliases when performing path traversal. By default this option is disabled.</dd>
</dl><p><br/>
Testsuite Options.INDENT 0.0</p><dl> 
<dt><b>--disable-flow-markers</b></dt> 
<dd>Do not output flow-markers for the testsuite output.</dd>
</dl><p><br/>
<br/>
Emitter Options.INDENT 0.0</p><dl> 
<dt><b>-i INDENT, --indent=INDENT</b></dt> 
<dd>Sets the emitter indent (in spaces). Default is <b>2</b>.</dd>
</dl><dl> 
<dt><b>-w WIDTH, --width=WIDTH</b></dt> 
<dd>Sets the preferred output width of the emitter. It is generally impossible to strictly adhere to this limit so this is treated as a hint at best. It not valid in any oneline output modes (i.e. <i>flow-oneline</i> or <i>json-oneline</i>). Default value is 80.</dd>
</dl><dl> 
<dt><b>-m MODE, --mode=MODE</b></dt> 
<dd>Sets the output mode of the YAML emitted. Possible values are:</dd>
</dl> <ul> <li><b>original</b> <p>The original formatting used in the input. This is default mode.</p> </li> <li><b>block</b> <p>The output is forced to be in block mode. All flow constructs will be converted to block mode.</p> </li> <li><b>flow</b> <p>The output is forced to be in flow mode. All block constructs will be converted to flow mode.</p> </li> <li><b>flow-oneline</b> <p>The output is forced to be in flow mode, but no newlines will be emitted; the output is going to be a (potentially very) long line.</p> </li> <li><b>json</b> <p>The output is forced to be in JSON mode. Note that it is impossible to output an arbitrary YAML file as JSON, so this may fail.</p> </li> <li><b>json-oneline</b> <p>The output is forced to be in JSON mode and in a single line.</p> </li> <li><b>dejson</b> <p>Output is in block YAML mode but with special care to convert JSON quoted strings in as non-idiomatic YAML as possible. For example <i>{ foo: &quot;this is a test&quot; }</i> will be emitted as <i>foo: this is a test</i>. YAML can handle scalars without using excessive quoting.</p> </li>
</ul>
<dl> 
<dt><b>-C MODE, --color=MODE</b></dt> 
<dd>It is possible to colorize output using ANSI color escape sequences, and the mode can be one of:</dd>
</dl> <ul> <li><b>off</b> <p>Never colorize output.</p> </li> <li><b>on</b> <p>Always colorize output.</p> </li> <li><b>auto</b> <p>Automatically colorize output when the output is a terminal. This is the default.</p> </li>
</ul>
<dl> 
<dt><b>-V, --visible</b></dt> 
<dd>Make all whitespace (spaces, unicode spaces and linebreaks) visible. Note that this is performed using UTF8 characters so it will not work on non-UTF8 terminals, or a non-UTF8 complete font.</dd>
</dl><dl> 
<dt><b>-s, --sort</b></dt> 
<dd>Sort keys on output. This option is disabled by default.</dd>
</dl><dl> 
<dt><b>-c, --comment</b></dt> 
<dd>Experimental output comments option. Enabled output while preserving comments. Disabled by default.</dd>
</dl><dl> 
<dt><b>--strip-labels</b></dt> 
<dd>Strip labels on output. Disabled by default.</dd>
</dl><dl> 
<dt><b>--strip-tags</b></dt> 
<dd>Strip tags on output. Disabled by default.</dd>
</dl><dl> 
<dt><b>--strip-doc</b></dt> 
<dd>Strip document indicators on output. Disabled by default.</dd>
</dl><dl> 
<dt><b>--null-output</b></dt> 
<dd>Do not generate any output, useful for profiling the parser.</dd>
</dl><p><br/>
YPATH options.INDENT 0.0</p><dl> 
<dt><b>--dump-pathexpr</b></dt> 
<dd>Dump the produced path expression for debugging.</dd>
</dl><dl> 
<dt><b>--no-exec</b></dt> 
<dd>Do not execute the expression. Useful when used with <i>--dump-pathexpr</i></dd>
</dl><p><br/>
Compose options.INDENT 0.0</p><dl> 
<dt><b>--dump-path</b></dt> 
<dd>Dump the path while composing.</dd>
</dl><p><br/>
<br/>
Tool mode select options.INDENT 0.0</p><dl> 
<dt><b>--dump</b></dt> 
<dd>Select <i>dump</i> mode of operation. This is the default. This mode is also enabled when the called binary is aliased to <i>fy-dump</i>. <p>In this mode, all files provided in the command line will be dumped in one continuous stream, to the standard output, using document start indicators to mark the start of end new file.</p> <p>If the file provided is <i>-</i> then the input is the standard input.</p> </dd>
</dl><dl> 
<dt><b>--testsuite</b></dt> 
<dd>Select <i>testsuite</i> mode of operation. This mode is also enabled when the called binary is aliased to <i>fy-testsuite</i>. <p>In this mode, a single YAML file is read and an event stream is generated which is the format used for <i>yaml-testsuite</i> compliance.</p> <p>If the file provided is <i>-</i> then the input is the standard input.</p> </dd>
</dl><dl> 
<dt><b>--filter</b></dt> 
<dd>Select <i>filter</i> mode of operation. This mode is also enabled when the called binary is aliased to <i>fy-filter</i>. <p>In this mode, a single YAML file is read from the standard input for each path that is provided in the command line a document will be produced to the standard output. To use file instead of standard input use the <i>-f/--file</i> option.</p> <p>If the file provided is <i>-</i> then the input is the standard input.</p> </dd>
</dl> <dl> 
<dt><b>-f FILE, --file=FILE</b></dt> 
<dd>Use the given file as input instead of standard input. <p>If first character of <i>FILE</i> is <b>&gt;</b> the the input is the content of the option that follows. For example --file &quot;&gt;foo: bar&quot; is as --file file.yaml with file.yaml &quot;foo: bar&quot;</p> </dd>
</dl>
<dl> 
<dt><b>--join</b></dt> 
<dd>Select <i>join</i> mode of operation. This mode is also enabled when the called binary is aliased to <i>fy-join</i>. <p>In this mode, multiple YAML files are joined into a single document, emitted to the standard output.</p> <p>If the file provided is <i>-</i> then the input is the standard input.</p> </dd>
</dl> <dl> 
<dt><b>-T PATH, --to=PATH</b></dt> 
<dd>The target path of the join. By default this is the root <b>/</b>. <p>If first character of <i>FILE</i> is <b>&gt;</b> the the input is the content of the option that follows.</p> </dd>
</dl>

<dl> 
<dt><b>-F PATH, --from=PATH</b></dt> 
<dd>The origin path of the join (for each input). By default this is the root <b>/</b>. <p>If first character of <i>FILE</i> is <b>&gt;</b> the the input is the content of the option that follows.</p> </dd>
</dl>

<dl> 
<dt><b>-t PATH, --trim=PATH</b></dt> 
<dd>Trim path of the output of the join. By default this is the root <b>/</b>. <p>If first character of <i>FILE</i> is <b>&gt;</b> the the input is the content of the option that follows.</p> </dd>
</dl>
<dl> 
<dt><b>--ypath</b></dt> 
<dd>Process files and output query results using ypath.</dd>
</dl><dl> 
<dt><b>--compose</b></dt> 
<dd>Use the composer API to build the document instead of direct events.</dd>
</dl><h2>EXAMPLES</h2>
<p>Example input files</p>
<p>We're going to be using a couple of YAML files in our examples.</p>
<p>invoice.yaml</p> 
<pre># invoice.yaml
invoice: 34843
date   : !!str 2001-01-23
bill-to: &amp;id001
given  : Chris
family : Dumars
address:
        lines: |
        458 Walkman Dr.
        Suite #292
</pre>
<p>simple-anchors.yaml</p> 
<pre># simple-anchors.yaml
foo: &amp;label { bar: frooz }
baz: *label
</pre>
<p>mergekeyspec.yaml</p> 
<pre>---
- &amp;CENTER { x: 1, y: 2 }
- &amp;LEFT { x: 0, y: 2 }
- &amp;BIG { r: 10 }
- &amp;SMALL { r: 1 }
# All the following maps are equal:
- # Explicit keys
  x: 1
  y: 2
  r: 10
  label: center/big
- # Merge one map
  &lt;&lt; : *CENTER
  r: 10
  label: center/big
- # Merge multiple maps
  &lt;&lt; : [ *CENTER, *BIG ]
  label: center/big
- # Override
  &lt;&lt; : [ *BIG, *LEFT, *SMALL ]
  x: 1
  label: center/big
</pre>
<p>bomb.yaml</p> 
<pre>a: &amp;a [&quot;lol&quot;,&quot;lol&quot;,&quot;lol&quot;,&quot;lol&quot;,&quot;lol&quot;,&quot;lol&quot;,&quot;lol&quot;,&quot;lol&quot;,&quot;lol&quot;]
b: &amp;b [*a,*a,*a,*a,*a,*a,*a,*a,*a]
c: &amp;c [*b,*b,*b,*b,*b,*b,*b,*b,*b]
d: &amp;d [*c,*c,*c,*c,*c,*c,*c,*c,*c]
e: &amp;e [*d,*d,*d,*d,*d,*d,*d,*d,*d]
f: &amp;f [*e,*e,*e,*e,*e,*e,*e,*e,*e]
g: &amp;g [*f,*f,*f,*f,*f,*f,*f,*f,*f]
</pre>
<p><br/>
fy-dump examples.</p><p>Parse and dump generated YAML document tree in the original YAML form</p> 
<pre>$ fy-dump invoice.yaml
</pre>

<pre>invoice: 34843
date: !!str 2001-01-23
bill-to: &amp;id001
given: Chris
family: Dumars
  address:
  lines: |
    458 Walkman Dr.
    Suite #292
</pre>
<p>Parse and dump generated YAML document tree in flow YAML form</p> 
<pre>$ fy-dump -mflow invoice.yaml
</pre>

<pre>{
  invoice: 34843,
  date: !!str 2001-01-23,
  bill-to: &amp;id001 {
    given: Chris,
    family: Dumars,
    address: {
      lines: &quot;458 Walkman Dr.\nSuite #292\n&quot;
    }
  }
}
</pre>
<p>Parse and dump generated YAML document from the input string</p> 
<pre>$ fy-dump -mjson &quot;&gt;foo: bar&quot;
</pre>

<pre>{
  &quot;foo&quot;: &quot;bar&quot;
}
</pre>
<p>Using the resolve option on the <i>simple-anchors.yaml</i></p> 
<pre>$ fy-dump -r simple-anchor.yaml
</pre>

<pre>foo: &amp;label {
    bar: frooz
  }
baz: {
    bar: frooz
  }
</pre>
<p>Stripping the labels too:</p> 
<pre>$ fy-dump -r --strip-label simple-anchor.yaml
</pre>

<pre>foo: {
    bar: frooz
  }
baz: {
    bar: frooz
  }
</pre>
<p>Merge key support:</p> 
<pre>$ fy-dump -r --strip-label mergekeyspec.yaml
</pre>

<pre>---
- {
    x: 1,
    y: 2
  }
- {
    x: 0,
    y: 2
  }
- {
    r: 10
  }
- {
    r: 1
  }
- x: 1
  y: 2
  r: 10
  label: center/big
- y: 2
  x: 1
  r: 10
  label: center/big
- r: 10
  y: 2
  x: 1
  label: center/big
- y: 2
  r: 10
  x: 1
  label: center/big
</pre>
<p>Sorting option:</p> 
<pre>$ fy-dump -s invoice.yaml
</pre>

<pre>bill-to: &amp;id001
  address:
    lines: |
      458 Walkman Dr.
      Suite #292
  family: Dumars
  given: Chris
date: !!str 2001-01-23
invoice: 34843
</pre>
<p><br/>
fy-testsuite example.</p><p>An example using the testsuite mode generates the following event stream from <i>invoice.yaml</i></p>
<p>Parse and dump test-suite event format</p> 
<pre>$ fy-testsuite invoice.yaml
</pre>
<p><br/>
fy-filter examples.</p><p>Filter out from the <i>/bill-to</i> path of <i>invoice.yaml</i></p> 
<pre>$ cat invoice.yaml | fy-filter /bill-to
</pre>

<pre>&amp;id001
given: Chris
family: Dumars
address:
  lines: |
    458 Walkman Dr.
    Suite #292
</pre>
<p>Filter example with arrays (and use the --file option)</p> 
<pre>$ fy-filter --file=mergekeyspec.yaml /5
</pre>

<pre>---
&lt;&lt;: *CENTER
r: 10
label: center/big
</pre>
<p>Follow anchors example</p> 
<pre>$ fy-filter --file=simple-anchors.yaml /baz/bar
</pre>

<pre>frooz
</pre>
<p>Handle YAML bombs (if you can spare the memory and cpu time)</p> 
<pre>$ fy-filter --file=bomb.yaml -r / | wc -l
6726047
</pre>
<p>You don't have to, you can just follow links to retrieve data.</p> 
<pre>$ fy-filter --file=stuff/bomb.yaml -l --strip-label /g/0/1/2/3/4/5/6
</pre>

<pre>&quot;lol&quot;
</pre>
<p>Following links works with merge keys too:</p> 
<pre>$ fy-filter --file=mergekeyspec.yaml -l --strip-label /5/x
</pre>

<pre>--- 1
</pre>
<p><br/>
fy-join examples.</p><p>Joining two YAML files that have root mappings.</p> 
<pre>$ fy-join simple-anchors.yaml invoice.yaml
</pre>

<pre>foo: &amp;label {
    bar: frooz
  }
baz: *label
invoice: 34843
date: !!str 2001-01-23
bill-to: &amp;id001
  given: Chris
  family: Dumars
  address:
    lines: |
      458 Walkman Dr.
      Suite #292
</pre>
<p>Join two files with sequences at root:</p> 
<pre>$ fy-join -mblock &quot;&gt;[ foo, bar ]&quot; &quot;&gt;[ baz ]&quot;
</pre>

<pre>- foo
- bar
- baz
</pre>
<h2>AUTHOR</h2>
<p>Pantelis Antoniou &lt;<i>pantelis.antoniou@konsulko.com</i>&gt;</p> <h2>BUGS</h2> <ul> <li>The only supported input and output character encoding is UTF8.</li> <li>Sorting does not respect language settings.</li> <li>There is no way for the user to specific a different coloring scheme.</li>
</ul><h2>SEE ALSO</h2>
<p><b>libfyaml(1)</b></p> <h2>COPYRIGHT</h2>
<p>2019, Pantelis Antoniou</p>

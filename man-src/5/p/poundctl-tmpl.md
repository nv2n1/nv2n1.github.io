---
title: "poundctl.tmpl(5)"
name: "poundctl-tmpl"
section: "5"
letter: "p"
url: "/docs/linux/man/5-poundctl-tmpl/"
description: "poundctl.tmpl – templates for poundctl."
---

<p>poundctl.tmpl – templates for poundctl.</p> <h2>DESCRIPTION</h2>
<p>The syntax of <b>poundctl</b> templates is modelled after and mostly conforming to the specifications of the golang template module (https://pkg.go.dev/text/template).</p>
<p>Templates are executed by applying them to a JSON object. Annotations in a template refer to attributes of the object to control execution and derive values to be displayed. Execution of the template walks the structure and sets the cursor, represented by a period (called <i>dot</i>), to the value at the current location in the object as execution proceeds.</p>
<p>The input text for a template is as ASCII text is arbitrary format. <i>Actions</i> -- data evaluations or control structures -- are delimited by <b>&#123;&#123;</b> and <b>}}</b>; all text outside actions is copied to the output verbatim.</p>
<p>To aid in formatting template source code, if <b>&#123;&#123;</b> is followed immediately by a minus sign and white space, all trailing white space is trimmed from the immediately preceding text. Similarly, if <b>}}</b> is preceded by white space and a minus sign, all leading white space is trimmed from the immediately following text. Notice that the presence of the whitespace in these trim markers is mandatory: &quot;{{- 3}}&quot; trims the immediately preceding text and outputs &quot;3&quot;, while &quot;{{-3}}&quot; parses as an action containing the number -3.</p> <h3>Actions</h3>
<p>Here is the list of actions. <i>Arguments</i> and <i>pipelines</i> are evaluations of data, defined in detail in the corresponding sections that follow.</p>
<dl> 
<dt><b>{{ }}</b></dt> 
<dd>Empty action is discarded. It may be useful to trim the preceding or following whitespace, as in <b>{{- -}} .</b></dd> 
<dt><b>{{/* a comment */}}</b></dt> 
<dd>Comments are discarded. They may span multiple lines of text. Comments do not nest and must start immediately after the opening delimiter (with optional dash and whitespace in between). A comment may be followed by any action described below.</dd>
<dd>Comments may be used to control trailing and leading whitespace as well:</dd> 
 
<dd> <pre><b>{{- a comment trimming the surrounding whitespace -}}</b>
    </pre> </dd></dl>
<dl> 
<dt><b>&#123;&#123;</b><i>pipeline</i><b>}}</b></dt> 
<dd><i>Pipeline</i> is evaluated, and the default textual representation of its value is copied to the output.</dd> 
<dt><b>{{if </b><i>pipeline</i><b>}}</b><i> T1 </i><b>{{end}}</b></dt> 
<dd>If the value of the <i>pipeline</i> is empty, no output is generated; otherwise, <i>T1</i> is executed. The empty values are <b>null</b>, <b>false</b>, numeric <b>0</b>, empty string (<b>&quot;&quot;</b>), array (<b>[]</b>), or object (<b>{}</b>).	 Dot is unaffected.</dd> 
<dt><b>{{if </b><i>pipeline</i><b>}}</b><i> T1 </i><b>{{else}}</b><i> T0 </i><b>{{end}}</b></dt> 
<dd>If the value of the pipeline is empty, <i>T0</i> is executed; otherwise, <i>T1</i> is executed. Dot is unaffected.</dd> 
<dt><b>{{if </b><i>pipeline</i><b>}}</b><i> T1 </i><b>{{else if </b><i>pipeline</i><b>}}</b><i> T2 </i><b>{{else}}</b><i> T0 </i><b>{{end}}</b></dt> 
<dd>A shortcut to simplify writing the if-else chains. Equivalent to (newlines added for readability):</dd>
<dd> <pre>{{if pipeline }}
  T1
{{else -}}
 {{if pipeline }}
   T2
 {{else}}
   T0
 {{end}}
{{end}}
    </pre> </dd></dl>
<dl> 
<dt><b>{{range </b><i>pipeline</i><b>}}</b><i> T1 </i><b>{{end}}</b></dt> 
<dd>The value of <i>pipeline</i> must be an object or array. If it is of length zero, nothing is output. Otherwise, dot is set to the successive elements of the array or object and <i>T1</i> is executed. For objects, the elements will be	visited in sorted key order.</dd> 
<dt><b>{{range </b><i>pipeline</i><b>}}</b><i> T1 </i><b>{{else}}</b><i> T0 </i><b>{{end}}</b></dt> 
<dd>Same as above, except that if the value of the <i>pipeline</i> is of length zero, <i>T0</i> is executed with dot unaffected.</dd>
<dd>Within the <b>{{range}}</b> action, the following two keywords may appear:</dd></dl>
<dl> 
<dt><b>{{break}}</b></dt> 
<dd>The innermost <b>{{range </b><i>pipeline</i><b>}}</b> loop is ended early, stopping the current iteration and bypassing all remaining iterations.</dd> 
<dt><b>{{continue}}</b></dt> 
<dd>The current iteration of the innermost <b>{{range </b><i>pipeline</i><b>}}</b> loop is stopped, and the loop starts the next iteration.</dd> 
<dt><b>{{define &quot;</b><i>name</i><b>&quot;}} </b><i>text</i><b> {{end}}</b></dt> 
<dd>The <i>text</i> is collected and stored for the further use as template with the given <i>name</i>. It can be invoked using the <b>{{template}}</b> action (see below).</dd> 
<dt><b>{{template &quot;</b><i>name</i><b>&quot;}}</b></dt> 
<dd>The template with the specified <i>name</i> (see the <b>{{define}}</b> <b>above) is executed with dot set to </b><b>null</b>.</dd> 
<dt><b>{{template &quot;</b><i>name</i><b>&quot; </b><i>value</i><b>}}</b></dt> 
<dd>The template with the specified <i>name</i> (see the <b>{{define}}</b> <b>above) is executed with dot set to </b><i>value</i>.</dd> 
<dt><b>{{block &quot;</b><i>name</i><b>&quot; </b><i>pipeline</i><b>}}</b><i> T1 </i><b>{{end}}</b></dt> 
<dd>A block is shorthand for defining a template</dd>
<dd> <pre>{{define &quot;name&quot;}} T1 {{end}}
    </pre> </dd> 
 
<dd>and then executing it in place</dd> 
 
<dd> <pre>{{template &quot;name&quot; pipeline}}
    </pre> </dd></dl>
<dl> 
<dt><b>{{with </b><i>pipeline</i><b>}}</b><i> T1 </i><b>{{end}}</b></dt> 
<dd>If the value of the <i>pipeline</i> is empty, no output is generated; otherwise, dot is set to the value of the <i>pipeline</i> and <i>T1</i> is executed.</dd> 
<dt><b>{{with </b><i>pipeline</i><b>}}</b><i> T1 </i><b>{{else}}</b><i> T0 </i><b>{{end}}</b></dt> 
<dd>Same as above, but if the value of the <i>pipeline</i> is empty, <i>T0</i> is executed with dot unchanged.</dd>
</dl> <h3>Arguments</h3>
<p>An <i>argument</i> is a simple value, i.e. any of the following:</p>
<dl> 
<dt>Numeric value (integer or floating point)</dt> 
 
<dt>Boolean value: <b>true</b> or <b>false</b>.</dt> 
 
<dt>Quoted string.</dt> 
 
<dt>A dot (<b>.</b>)</dt> 
<dd>This represents the cursor value.</dd> 
<dt>Attribute: <b>.</b><i>Attr</i></dt> 
<dd>This is the value of the attribute <i>Attr</i> in the current value (dot).</dd>
<dd>Attribute references can be nested, as in <b>.</b><i>Attr</i><b>.</b><i>Xattr</i><b>.</b><i>Yattr</i>.</dd></dl>
<dl> 
<dt>A variable reference: <b>$</b><i>var</i>.</dt> 
<dd>Here, <i>var</i> is the name of the variable defined in the <b>range</b> action. See the subsection <b>Variables</b>, below.</dd> 
<dt>Function call in parentheses, for grouping.</dt> 

</dl> <h3>Pipelines</h3>
<p>A <i>pipeline</i> is a series of one or more <i>commands</i> delimited by pipe sign (<b>|</b>). Each <i>command</i> is either an argument or a <i>function call</i>, in form:</p>

<pre>func arg1 arg2...
</pre>
<p>where <i>func</i> is the name of one of the built-in functions discussed below.</p>
<p>Pipelines are executed from left to right, with the result of the previous command implicitly added to the list of arguments of each subsequent command. For example, the pipeline</p>

<pre>.attr | eq $x
</pre>
<p>is equivalent to</p>

<pre>eq $x .attr
</pre>
<p>i.e. it calls the built-in function <b>eq</b> with two arguments: the value of the variable <b>x</b> and attribute <b>attr</b> of the cursor value.</p>
<p>The following built-in functions are defined:</p>
<dl> 
<dt><b>and</b><i> A1 A2</i></dt> 
<dd>Evaluates to <i>true</i> if pipelines <i>A1</i> and <i>A2</i> both evaluate to <i>true</i>. Notice, that there is no boolean shortcut evaluation: both pipelines are evaluated prior to calling <b>and</b>.</dd> 
<dt><b>or</b><i> A1 A2</i></dt> 
<dd>Evaluates to <i>true</i> if at least one of the pipelines <i>A1</i> and <i>A2</i> evaluates to <i>true</i>. Notice, that there is no boolean shortcut evaluation: both pipelines are evaluated prior to calling <b>or</b>.</dd> 
<dt><b>index </b><i>A1 A2...</i></dt> 
<dd>Returns the result of indexing its first argument by the following arguments. Thus, if <b>.</b> is an array, then:</dd>
<dd> <pre>index . 5
    </pre> </dd> 
 
<dd>evaluates to its fifth element (<b>.[5]</b>).</dd></dl>
<dl> 
<dt><b>len</b><i> A1</i></dt> 
<dd>Returns the integer length of its argument.</dd> 
<dt><b>not</b><i> A1</i></dt> 
<dd>Returns <i>true</i> if its argument evaluates to <i>false</i>.</dd> 
<dt><b>eq</b><i> A1 A2</i></dt> 
<dd>Returns <i>true</i> if both its arguments are equal. This applies only if both <i>A1</i> and <i>A2</i> are numeric or if they both are strings.</dd> 
<dt><b>ne</b><i> A1 A2</i></dt> 
<dd>Returns <i>true</i> if its arguments (both must be numeric or strings) are not equal.</dd> 
<dt><b>lt</b><i> A1 A2</i></dt> 
<dd>Returns <i>true</i> if <i>A1</i> is numerically less than <i>A2</i>.</dd> 
<dt><b>le</b><i> A1 A2</i></dt> 
<dd>Returns <i>true</i> if <i>A1</i> is numerically less than or equal to <i>A2</i>.</dd> 
<dt><b>gt</b><i> A1 A2</i></dt> 
<dd>Returns <i>true</i> if <i>A1</i> is numerically greater than <i>A2</i>.</dd> 
<dt><b>ge</b><i> A1 A2</i></dt> 
<dd>Returns <i>true</i> if <i>A1</i> is numerically greater than or equal to <i>A2</i>.</dd> 
<dt><b>even</b><i> A1</i></dt> 
<dd>Returns <i>true</i> if <b>A1</b>, which must evaluate to an integer value, is divisible by 2.</dd> 
<dt><b>printf </b><i>FMT</i> <i>A1</i>...</dt> 
<dd>Implements the <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) function. <i>FMT</i> must evaluate to a string. Rest of arguments is interpreted according to the conversion specifications in <i>FMT</i>. The result is a formatted string.</dd>
<dd>In addition to the standard conversion specifications described in <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3), the &quot;%v&quot; specifier is implemented: it formats its argument in the best way, depending on its actual type.</dd></dl>
<dl> 
<dt><b>typeof</b><i> A1</i></dt> 
<dd>Evaluates to the type of its argument, one of: <b>null</b>, <b>bool</b>, <b>number</b>, <b>integer</b>, <b>string</b>, <b>array</b>, <b>object</b>.</dd> 
<dt><b>exists</b><i> A1 A2</i></dt> 
<dd><b>A1</b> must evaluate to an object and <b>A2</b> to string. The function evaluates to <b>true</b> if the attribute <i>A2</i> is present in <i>A1</i>.</dd> 
<dt><b>add </b><i>A1 A2</i>...</dt> 
<dd>Returns the sum of its arguments.</dd> 
<dt><b>sub </b><i>A1 A2</i></dt> 
<dd>Returns the difference <i>A1</i> - <i>A2</i>.</dd> 
<dt><b>mul </b><i>A1 A2</i></dt> 
<dd>Multiplies <i>A1</i> by <i>A2</i>.</dd> 
<dt><b>div </b><i>A1 A2</i></dt> 
<dd>Divides <i>A1</i> by <i>A2</i>.</dd>
</dl> <h3>Variables</h3>
<p>Variables (referred to as <b>$</b><i>name</i>) can be defined in <b>range</b> and <b>with</b> actions. For <b>range</b>, the syntax is:</p>

<pre><b>{{range </b><i>$index</i><b>, </b><i>$element</i><b> = </b><i>pipeline</i><b>}}</b><i> T1 </i><b>{{end}}</b>
</pre>
<p>where <i>index</i> and <i>element</i> are arbitrary variable names. When executing this action, during each iteration <i>$index</i> and <i>$element</i> are set to the index (attribute name) and value of each successive element. Dot remains unaffected.</p>
<p>For <b>with</b>, the syntax is:</p>

<pre><b>{{with </b><i>$var</i><b> = </b><i>pipeline</i><b>}}</b><i> T1 </i><b>{{end}}</b>
</pre>
<p><i>Pipeline</i> is evaluated, its result is assigned to <i>$var</i> and the <i>T1</i> block is executed with dot unchanged.</p>
<p>A variable's scope extends to the <b>end</b> action of the control structure (<b>with</b> or <b>range</b>) in which it is declared. This includes any nested statements that may appear in between.</p> <h2>INPUT OBJECT</h2>
<p>Depending on the request issued by <b>poundctl</b>, the invoked template can receive as its argument (<i>dot</i>) an object of the following types: full listing, listener, service, or backend.</p>
<p>Since there is no explicit indication of the object type being passed, templates normally use heuristics based on the presence or absence of certain attribute to deduce the object type in question. The recommended approach is described in the following pseudo-code fragment:</p>

<pre>{{if exists . &quot;listeners&quot; }}
  {{/* This is a full listing, as requested by <b>poundctl list</b>. */}}
  ...
{{else if exists . &quot;services&quot;}}
  {{/* Single listener, as requested by <b>poundctl list /</b><i>L</i>.
       Notice that this attribute is present in the full listing as
       well, so presence of &quot;listeners&quot; should be checked first. */}}
  ...
{{else if exists . &quot;backends&quot;}}
  {{/* Single service, as requested by <b>poundctl list /</b><i>L</i><b>/</b><i>S</i>. */}}
  ...
{{else}}
  {{/* Backend listing (<b>poundctl list /</b><i>L</i><b>/</b><i>S</i><b>/</b><i>B</i>) */}}
  ...
{{end}}
</pre>
<p>Structures of each object are discussed in subsections that follow.</p> <h3>Full listing</h3>
<p>A full listing contains the following attributes:</p>
<dl> 
<dt><b>listeners</b></dt> 
<dd>An array of <i>listener</i> objects. See below for a description.</dd> 
<dt><b>services</b></dt> 
<dd>An array of <i>service</i> objects, representing services defined in the global scope of the <b>pound</b> configuration file.</dd> 
<dt><b>pid</b></dt> 
<dd>PID of the running <b>pound</b> daemon.</dd> 
<dt><b>version</b></dt> 
<dd><b>Pound</b> version number (string).</dd> 
<dt><b>workers</b></dt> 
<dd>Workers statistics. This is a JSON object with the following attributes:</dd>
</dl> <dl> 
<dt><b>active</b></dt> 
<dd>Number of active threads.</dd> 
<dt><b>count</b></dt> 
<dd>Number of threads currently running.</dd> 
<dt><b>max</b></dt> 
<dd>Maximum number of threads.</dd> 
<dt><b>min</b></dt> 
<dd>Minimum number of threads.</dd> 
<dt><b>timeout</b></dt> 
<dd>Thread idle timeout.</dd>
</dl> <dl> 
<dt><b>queue_len</b></dt> 
<dd>Number of incoming HTTP requests in the queue (integer).</dd> 
<dt><b>timestamp</b></dt> 
<dd>Current time on the server, formatted as ISO 8601 date-time with microsecond precision, e.g.: &quot;2023-01-05T22:43:18.071559&quot;.</dd> 
<dt><b>uptime</b></dt> 
<dd>Uptime of the <b>pound</b> daemon: number of microseconds elapsed since its startup.</dd>
</dl> <h3>Listener</h3>
<p>A <i>listener</i> object represents a single HTTP or HTTPS listener in <b>pound</b> configuration. It has the following attributes:</p>
<dl> 
<dt><b>address</b></dt> 
<dd><b>String</b>. Address of this listener. A string formatted as &quot;<i>IP</i><b>:</b><i>PORT</i>&quot; for IPv4 and IPv6 addresses or containing socket file name, for UNIX sockets.</dd> 
<dt><b>protocol</b></dt> 
<dd><b>String</b>. Protocol used: either <b>http</b> or <b>https</b>.</dd> 
<dt><b>services</b></dt> 
<dd>Array of <i>service</i> objects representing services defined in this listener. See below for the definition of a <i>service</i> object.</dd> 
<dt><b>enabled</b></dt> 
<dd><b>Boolean</b>. Whether this listener is enabled or not.</dd> 
<dt><b>nohttps11</b></dt> 
<dd><b>Integer</b>. Value of the <b>NoHTTPS11</b> configuration statement for this listener. One of: 0, 1, 2.</dd>
</dl> <h3>Service</h3>
<p>A <i>service</i> object describes a single service.</p>
<dl> 
<dt><b>name</b></dt> 
<dd><b>String</b>. Symbolic name of this service.</dd> 
<dt><b>enabled</b></dt> 
<dd><b>Boolean</b>. Whether this service is enabled or not.</dd> 
<dt><b>session_type</b></dt> 
<dd><b>String</b>. Name of the session handling algorithm for this service. One of: <b>IP</b>, <b>BASIC</b>, <b>URL</b>, <b>PARM</b>, <b>COOKIE</b>, <b>HEADER</b>.</dd> 
<dt><b>sessions</b></dt> 
<dd>List of active sessions in this service. Each session is represented as object with the following attributes:</dd>
</dl> <dl> 
<dt><b>key</b></dt> 
<dd><b>String</b>. Session key.</dd> 
<dt><b>backend</b></dt> 
<dd><b>Integer</b>. Number of the backend assigned to handle requests with this session.</dd> 
<dt><b>expire</b></dt> 
<dd><b>Timestamp</b>. Expiration time of this session, with microsecond precision.</dd>
</dl> <dl> 
<dt><b>backends</b></dt> 
<dd>List of <i>backend</i>s defined for this service.</dd> 
<dt><b>emergency</b></dt> 
<dd>Emergency <i>backend</i> object, or <b>null</b> if no such backend is defined.</dd>
</dl> <h3>Backend</h3>
<p>The following attributes are always present in each <i>backend</i> object:</p>
<dl> 
<dt><b>alive</b></dt> 
<dd><b>Boolean</b>. Whether or not this backend is alive.</dd> 
<dt><b>conn_to</b></dt> 
<dd><b>Integer</b>. Connection timeout for this backend (seconds).</dd> 
<dt><b>enabled</b></dt> 
<dd><b>Boolean</b>. Whether or not this backend is enabled.</dd> 
<dt><b>io_to</b></dt> 
<dd><b>Integer</b>. I/O timeout for this backend (seconds).</dd> 
<dt><b>priority</b></dt> 
<dd><b>Integer</b> in range 0-9. Priority value assigned to this backend.</dd> 
<dt><b>protocol</b></dt> 
<dd><b>String</b>. Protocol used by this backend: either <b>http</b> or <b>https</b>.</dd> 
<dt><b>type</b></dt> 
<dd><b>String</b>. Backend type. One of: <b>acme</b>, <b>backend</b>, <b>control</b>, <b>redirect</b>.</dd> 
<dt><b>ws_to</b></dt> 
<dd><b>Integer</b> Websocket timeout (seconds).</dd>
</dl>
<p>Depending on the backend type, the following attributes may be present:</p>
<dl> 
<dt><b>acme</b></dt> 

</dl> <dl> 
<dt><b>path</b></dt> 
<dd><b>String</b>. Directory where ACME challenges are stored.</dd>
</dl> <dl> 
<dt><b>backend</b></dt> 

</dl> <dl> 
<dt><b>address</b></dt> 
<dd><b>String</b>. Backend address.</dd>
</dl> <dl> 
<dt><b>redirect</b></dt> 

</dl> <dl> 
<dt><b>url</b></dt> 
<dd><b>String</b>. URL to redirect to.</dd> 
<dt><b>code</b></dt> 
<dd><b>Integer</b>. HTTP code for redirection responses. One of: 301, 302, 307.</dd> 
<dt><b>redir_req</b></dt> 
<dd><b>Boolean</b>. Whether to append the original request path to the resulting location.</dd>
</dl> <p>If backend statistics is enabled (see <b>BackendStats</b> in <b><a href="/docs/linux/man/8-pound/">pound</a></b>(8)), the <b>stats</b> object will be present, with the following attributes:</p>
<dl> 
<dt><b>request_count</b></dt> 
<dd>Total number of requests processed by this backend.</dd> 
<dt><b>request_time_avg</b></dt> 
<dd>Average time per request, in nanoseconds.</dd> 
<dt><b>request_time_stddev</b></dt> 
<dd>Standard deviation of the above.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-pound/">pound</a></b>(8), <b><a href="/docs/linux/man/8-poundctl/">poundctl</a></b>(8).</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gray@gnu.org&gt;. You may also use github issue tracker at https://github.com/graygnuorg/pound/issues.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2023–2026 Sergey Poznyakoff</p>
<p>License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt;</p>
<p>This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>

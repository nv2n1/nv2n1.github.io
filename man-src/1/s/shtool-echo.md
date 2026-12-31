---

title: "shtool-echo(1)"
name: "shtool-echo"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shtool-echo/"
description: "shtool-echo – GNU shtool echo(1) extensional command"
---

<p>shtool-echo – GNU shtool <a href="/docs/linux/man/1-echo/">echo</a>(1) extensional command</p> <h2>SYNOPSIS</h2>
<pre><code>shtool echo [-n|--newline] [-e|--expand] string</code></pre><h2>DESCRIPTION</h2>
<p><b>shtool echo</b> is an <b><a href="/docs/linux/man/1-echo/">echo</a></b>(1) style command which prints <i>string</i> to <i>stdout</i> and optionally provides special expansion constructs (terminal bold mode, environment details, date, etc) and newline control. The trick of this command is that it provides a portable <b>-n</b> option and hides the gory details needed to find out the environment details under option <b>-e</b>.</p> <h2>OPTIONS</h2>
<p>The following command line options are available.</p>
<dl> 
<dt><b>-n</b>, <b>--newline</b></dt> 
<dd>By default, output is written to <i>stdout</i> followed by a &quot;newline&quot; (ASCII character 0x0a). If option <b>-n</b> is used, this newline character is omitted.</dd> 
<dt><b>-e</b>, <b>--expand</b></dt> 
<dd>If option <b>-e</b> is used, <i>string</i> can contain special &quot;<b>%</b><i>x</i>&quot; constructs which are expanded before the output is written. Currently the following constructs are recognized:</dd>
</dl> <dl> 
<dt><b>%B</b><b></b></dt> 
<dd>switch terminal mode to bold display mode.</dd> 
<dt><b>%b</b><b></b></dt> 
<dd>switch terminal mode back to normal display mode.</dd> 
<dt><b>%u</b><b></b></dt> 
<dd>the current user name.</dd> 
<dt><b>%U</b><b></b></dt> 
<dd>the current user id (numerical).</dd> 
<dt><b>%g</b><b></b></dt> 
<dd>the current group name.</dd> 
<dt><b>%G</b><b></b></dt> 
<dd>the current group id (numerical).</dd> 
<dt><b>%h</b><b></b></dt> 
<dd>the current hostname (without any domain extension).</dd> 
<dt><b>%d</b><b></b></dt> 
<dd>the current domain name.</dd> 
<dt><b>%D</b><b></b></dt> 
<dd>the current day of the month.</dd> 
<dt><b>%M</b><b></b></dt> 
<dd>the current month (numerical).</dd> 
<dt><b>%m</b><b></b></dt> 
<dd>the current month name.</dd> 
<dt><b>%Y</b><b></b></dt> 
<dd>the current year.</dd>
</dl>  <h2>EXAMPLE</h2>
<pre> #   shell script
 shtool echo -n -e &quot;Enter your name [%B%u%b]: &quot;; read name
 shtool echo -e &quot;Your Email address might be %u@%h%d&quot;
 shtool echo -e &quot;The current date is %D-%m-%Y&quot;
</pre> <h2>HISTORY</h2>
<p>The <b>GNU shtool</b> <b>echo</b> command was originally written by Ralf S. Engelschall &lt;rse@engelschall.com&gt; in 1998 for <i>Website META</i> <i>Language</i> (WML) under the name <b>buildinfo</b>. It was later taken over into <b>GNU shtool</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-shtool/">shtool</a></b>(1), <b><a href="/docs/linux/man/1-echo/">echo</a></b>(1).</p>

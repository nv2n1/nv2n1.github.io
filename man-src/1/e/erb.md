---

title: "erb(1)"
name: "erb"
section: "1"
letter: "e"
url: "/docs/linux/man/1-erb/"
description: "erb – Ruby Templating"
---

<p><code>erb</code> – Ruby Templating</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>erb</code></td> <td>[<code>--version</code>] [<code>-UPdnvx</code>] [<code>-E</code> <var>ext</var>[:int]] [<code>-S</code> <var>level</var>] [<code>-T</code> <var>mode</var>] [<code>-r</code> <var>library</var>] [<code>--</code>] [file ...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>erb</code> is a command line front-end for <code>ERB</code> library, which is an implementation of eRuby.</p>
<p>ERB provides an easy to use but powerful templating system for Ruby. Using ERB, actual Ruby code can be added to any plain text document for the purposes of generating document information details and/or flow control.</p>
<p><code>erb</code> is a part of <code>Ruby</code>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>--version</code></dt> 
<dd>Prints the version of <code>erb</code>.  </dd> 
<dt><code>-E</code> <var>external</var>[:<var>internal</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>--encoding</code> <var>external</var>[:<var>internal</var>]</dt> 
<dd>Specifies the default value(s) for external encodings and internal encoding. Values should be separated with colon (:). <p>You can omit the one for internal encodings, then the value (<code>Encoding.default_internal</code>) <code>will be nil.</code></p>  </dd> 
<dt><code>-P</code></dt> 
<dd>Disables ruby code evaluation for lines beginning with <code>%</code>.  </dd> 
<dt><code>-S</code> <var>level</var></dt> 
<dd>Specifies the safe level in which eRuby script will run.  </dd> 
<dt><code>-T</code> <var>mode</var></dt> 
<dd>Specifies trim mode (default 0). <var>mode</var> can be one of <dl> 
<dt><b>0</b></dt> 
<dd>EOL remains after the embedded ruby script is evaluated.</dd> 
<dt><b>1</b></dt> 
<dd>EOL is removed if the line ends with <code>%&gt;</code>.</dd> 
<dt><b>2</b></dt> 
<dd>EOL is removed if the line starts with <code>&lt;%</code> and ends with <code>%&gt;</code>.</dd> 
<dt><b>-</b></dt> 
<dd>EOL is removed if the line ends with <code>-%&gt;</code>. And leading whitespaces are removed if the erb directive starts with <code>&lt;%-</code>.</dd> </dl>  </dd> 
<dt><code>-r</code></dt> 
<dd>Load a library  </dd> 
<dt><code>-U</code></dt> 
<dd>can be one of Sets the default value for internal encodings (<code>Encoding.default_internal</code>) <code>to UTF-8.</code>  </dd> 
<dt><code>-d</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>--debug</code></dt> 
<dd>Turns on debug mode. <code>$DEBUG</code> will be set to true.  </dd> 
<dt><code>-h</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>--help</code></dt> 
<dd>Prints a summary of the options.  </dd> 
<dt><code>-n</code></dt> 
<dd>Used with <code>-x</code>. Prepends the line number to each line in the output.  </dd> 
<dt><code>-v</code></dt> 
<dd>Enables verbose mode. <code>$VERBOSE</code> will be set to true.  </dd> 
<dt><code>-x</code></dt> 
<dd>Converts the eRuby script into Ruby script and prints it without line numbers.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Here is an eRuby script</p> <pre>&lt;?xml version=&quot;1.0&quot; ?&gt;
&lt;% require 'prime' -%&gt;
&lt;erb-example&gt;
  &lt;calc&gt;&lt;%= 1+1 %&gt;&lt;/calc&gt;
  &lt;var&gt;&lt;%= __FILE__ %&gt;&lt;/var&gt;
  &lt;library&gt;&lt;%= Prime.each(10).to_a.join(&quot;, &quot;) %&gt;&lt;/library&gt;
&lt;/erb-example&gt;</pre> <p>Command</p>
<p><code>% erb -T - example.erb</code></p><p>prints</p><pre>&lt;?xml version=&quot;1.0&quot; ?&gt;
&lt;erb-example&gt;
  &lt;calc&gt;2&lt;/calc&gt;
  &lt;var&gt;example.erb&lt;/var&gt;
  &lt;library&gt;2, 3, 5, 7&lt;/library&gt;
&lt;/erb-example&gt;</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ruby/">ruby</a>(1).</p>
<p>And see <a href="/docs/linux/man/1-ri/">ri</a>(1) documentation for <code>ERB</code> class.</p> <h2>REPORTING BUGS</h2>
<ul> <li>Security vulnerabilities should be reported via an email to <a href="mailto:security@ruby-lang.org">security@ruby-lang.org</a>. Reported problems will be published after being fixed.</li> <li>Other bugs and feature requests can be reported via the Ruby Issue Tracking System (<a href="https://bugs.ruby-lang.org/">https://bugs.ruby-lang.org/</a>). Do not report security vulnerabilities via this system because it publishes the vulnerabilities immediately.</li>
</ul> <h2>AUTHORS</h2>
<p>Written by Masatoshi SEKI.</p>

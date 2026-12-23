---

title: "irb(1)"
name: "irb"
section: "1"
letter: "i"
url: "/docs/linux/man/1-irb/"
description: "irb – Interactive Ruby Shell"
---

<p><code>irb</code> – Interactive Ruby Shell</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>irb</code></td> <td>[<code>--version</code>] [<code>-dfUw</code>] [<code>-I</code> <var>directory</var>] [<code>-r</code> <var>library</var>] [<code>-E</code> <var>external</var>[:<var>internal</var>]] [<code>-W</code>[<var>level</var>]] [<code>--</code>[no]inspect] [<code>--</code>[no]multiline] [<code>--</code>[no]singleline] [<code>--</code>[no]echo] [<code>--</code>[no]colorize] [<code>--</code>[no]autocomplete] [<code>--</code>[no]verbose] [<code>--prompt</code> <var>mode</var>] [<code>--prompt-mode</code> <var>mode</var>] [<code>--inf-ruby-mode</code>] [<code>--simple-prompt</code>] [<code>--noprompt</code>] [<code>--tracer</code>] [<code>--back-trace-limit</code> <var>n</var>] [<code>--</code>] [program_file] [argument ...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>irb</code> is the REPL(read-eval-print loop) environment for Ruby programs.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>--version</code></dt> 
<dd>Prints the version of <code>irb</code>.  </dd> 
<dt><code>-E</code> <var>external</var>[:<var>internal</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>--encoding</code> <var>external</var>[:<var>internal</var>]</dt> 
<dd>Same as `ruby -E' . Specifies the default value(s) for external encodings and internal encoding. Values should be separated with colon (:). <p>You can omit the one for internal encodings, then the value (<code>Encoding.default_internal</code>) <code>will be nil.</code></p>  </dd> 
<dt><code>-I</code> <var>path</var></dt> 
<dd>Same as `ruby -I' . Specifies <code>$LOAD_PATH</code> directory  </dd> 
<dt><code>-U</code></dt> 
<dd>Same as `ruby -U' . Sets the default value for internal encodings (<code>Encoding.default_internal</code>) <code>to UTF-8.</code>  </dd> 
<dt><code>-d</code></dt> 
<dd>Same as `ruby -d' . Sets <code>$DEBUG</code> to true.  </dd> 
<dt><code>-f</code></dt> 
<dd>Suppresses read of ~/.irbrc.  </dd> 
<dt><code>-w</code></dt> 
<dd>Same as `ruby -w' .  </dd> 
<dt><code>-W</code></dt> 
<dd>Same as `ruby -W' .  </dd> 
<dt><code>-h</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>--help</code></dt> 
<dd>Prints a summary of the options.  </dd> 
<dt><code>-r</code> <var>library</var></dt> 
<dd>Same as `ruby -r'. Causes irb to load the library using require.  </dd> 
<dt><code>--inspect</code></dt> 
<dd>Uses `inspect' for output (default except for bc mode)  </dd> 
<dt><code>--noinspect</code></dt> 
<dd>Doesn't use inspect for output  </dd> 
<dt><code>--multiline</code></dt> 
<dd>Uses multiline editor module.  </dd> 
<dt><code>--nomultiline</code></dt> 
<dd>Doesn't use multiline editor module.  </dd> 
<dt><code>--singleline</code></dt> 
<dd>Uses singleline editor module.  </dd> 
<dt><code>--nosingleline</code></dt> 
<dd>Doesn't use singleline editor module.  </dd> 
<dt><code>--extra-doc-dir</code></dt> 
<dd>Add an extra doc dir for the doc dialog.  </dd> 
<dt><code>--echo</code></dt> 
<dd>Show result (default).  </dd> 
<dt><code>--noecho</code></dt> 
<dd>Don't show result.  </dd> 
<dt><code>--echo-on-assignment</code></dt> 
<dd>Show result on assignment.  </dd> 
<dt><code>--noecho-on-assignment</code></dt> 
<dd>Don't show result on assignment.  </dd> 
<dt><code>--truncate-echo-on-assignment</code></dt> 
<dd>Show truncated result on assignment (default).  </dd> 
<dt><code>--colorize</code></dt> 
<dd>Use colorization.  </dd> 
<dt><code>--nocolorize</code></dt> 
<dd>Don't use colorization.  </dd> 
<dt><code>--autocomplete</code></dt> 
<dd>Use autocompletion.  </dd> 
<dt><code>--noautocomplete</code></dt> 
<dd>Don't use autocompletion.  </dd> 
<dt><code>--regexp-completor</code></dt> 
<dd>Use regexp based completion.  </dd> 
<dt><code>--type-completor</code></dt> 
<dd>Use type based completion.  </dd> 
<dt><code>--verbose</code></dt> 
<dd>Show details.  </dd> 
<dt><code>--noverbose</code></dt> 
<dd>Don't show details.  </dd> 
<dt><code>--prompt</code> <var>mode</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--prompt-mode</code> <var>mode</var></dt> 
<dd>Switch prompt mode. Pre-defined prompt modes are `default', `simple', `xmp' and `inf-ruby'.  </dd> 
<dt><code>--inf-ruby-mode</code></dt> 
<dd>Uses prompt appropriate for inf-ruby-mode on emacs. Suppresses --multiline and --singleline.  </dd> 
<dt><code>--simple-prompt</code></dt> 
<dd>Makes prompts simple.  </dd> 
<dt><code>--noprompt</code></dt> 
<dd>No prompt mode.  </dd> 
<dt><code>--tracer</code></dt> 
<dd>Displays trace for each execution of commands.  </dd> 
<dt><code>--back-trace-limit</code> <var>n</var></dt> 
<dd>Displays backtrace top <var>n</var> and tail <var>n</var>. The default value is 16.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>IRB_LANG</code></dt> 
<dd>The locale used for <code>irb</code>.  </dd> 
<dt><code>IRBRC</code></dt> 
<dd>The path to the personal initialization file.  </dd> 
<dt><code>XDG_CONFIG_HOME</code></dt> 
<dd><code>irb</code> respects XDG_CONFIG_HOME. If this is set, load $XDG_CONFIG_HOME/irb/irbrc as a personal initialization file.</dd>
</dl>
<p>Also <code>irb</code> depends on same variables as <a href="/docs/linux/man/1-ruby/">ruby</a>(1).</p> <h2>FILES</h2>
<dl> 
<dt>~/.irbrc</dt> 
<dd>Personal irb initialization. If <code>IRBRC</code> is set, read $IRBRC instead. If <code>IRBRC</code> is not set and <code>XDG_CONFIG_HOME</code> is set, $XDG_CONFIG_HOME/irb/irbrc is loaded.</dd>
</dl> <h2>EXAMPLES</h2>
<p><code>% irb</code></p>
<p><code>irb(main):001:0&gt; <code>1 + 1</code></code></p>
<p><code>2</code></p>
<p><code>irb(main):002:0&gt; <code>def t(x)</code></code></p>
<p><code>irb(main):003:1&gt; <code>x + 1</code></code></p>
<p><code>irb(main):004:1&gt; <code>end</code></code></p>
<p><code>=&gt; :t</code></p>
<p><code>irb(main):005:0&gt; <code>t(3)</code></code></p>
<p><code>=&gt; 4</code></p>
<p><code>irb(main):006:0&gt; <code>if t(3) == 4</code></code></p>
<p><code>irb(main):007:1&gt; <code>p :ok</code></code></p>
<p><code>irb(main):008:1&gt; <code>end</code></code></p>
<p><code>:ok</code></p>
<p><code>=&gt; :ok</code></p>
<p><code>irb(main):009:0&gt; <code>quit</code></code></p>
<p><code>%</code></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ruby/">ruby</a>(1).</p> <h2>REPORTING BUGS</h2>
<ul> <li>Security vulnerabilities should be reported via an email to <a href="mailto:security@ruby-lang.org">security@ruby-lang.org</a>. Reported problems will be published after being fixed.</li> <li>Other bugs and feature requests can be reported via the Ruby Issue Tracking System (<a href="https://bugs.ruby-lang.org/">https://bugs.ruby-lang.org/</a>). Do not report security vulnerabilities via this system because it publishes the vulnerabilities immediately.</li>
</ul> <h2>AUTHORS</h2>
<p>Written by Keiju ISHITSUKA.</p>

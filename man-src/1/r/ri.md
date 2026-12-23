---

title: "ri(1)"
name: "ri"
section: "1"
letter: "r"
url: "/docs/linux/man/1-ri/"
description: "ri – Ruby API reference front end"
---

<p><code>ri</code> – Ruby API reference front end</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ri</code></td> <td>[<code>-ahilTv</code>] [<code>-d</code> <var>DIRNAME</var>] [<code>-f</code> <var>FORMAT</var>] [<code>-w</code> <var>WIDTH</var>] [<code>--</code>[<code>no-</code>]<code>pager</code>] [<code>--server</code>[=<var>PORT</var>]] [<code>--</code>[<code>no-</code>]<code>list-doc-dirs</code>] [<code>--no-standard-docs</code>] [<code>--</code>[<code>no-</code>]{<code>system</code>|<code>site</code>|<code>gems</code>|<code>home</code>}] [<code>--</code>[<code>no-</code>]<code>profile</code>] [<code>--dump</code>=<var>CACHE</var>] [<var>name ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ri</code> is a command-line front end for the Ruby API reference. You can search and read the API reference for classes and methods with <code>ri</code>.</p>
<p><code>ri</code> is a part of Ruby.</p>
<p><var>name</var> can be:</p>
<dl> 
<dt>Class | Module | Module::Class</dt> 
 
<dt>Class::method | Class#method | Class.method | method</dt> 
 
<dt>gem_name: | gem_name:README | gem_name:History</dt> 

</dl>
<p>All class names may be abbreviated to their minimum unambiguous form. If a name is ambiguous, all valid options will be listed.</p>
<p>A ‘<code>.</code>’ matches either class or instance methods, while #method matches only instance and ::method matches only class methods.</p>
<p>README and other files may be displayed by prefixing them with the gem name they're contained in. If the gem name is followed by a ‘<code>:</code>’ all files in the gem will be shown. The file name extension may be omitted where it is unambiguous.</p>
<p>For example:</p> <pre>ri Fil
ri File
ri File.new
ri zip
ri rdoc:README</pre> <p>Note that shell quoting or escaping may be required for method names containing punctuation:</p> <pre>ri 'Array.[]'
ri compact\!</pre> <p>To see the default directories <code>ri</code> will search, run:</p> <pre>ri --list-doc-dirs</pre> <p>Specifying the <code>--system</code>, <code>--site</code>, <code>--home</code>, <code>--gems</code>, or <code>--doc-dir</code> options will limit <code>ri</code> to searching only the specified directories.</p>
<p><code>ri</code> options may be set in the <code>RI</code> environment variable.</p>
<p>The <code>ri</code> pager can be set with the <code>RI_PAGER</code> environment variable or the <code>PAGER</code> environment variable.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-i</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>--</code>[<code>no-</code>]<code>interactive</code></dt> 
<dd>In interactive mode you can repeatedly look up methods with autocomplete.  </dd> 
<dt><code>-a</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>--</code>[<code>no-</code>]<code>all</code></dt> 
<dd>Show all documentation for a class or module.  </dd> 
<dt><code>-l</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>--</code>[<code>no-</code>]<code>list</code></dt> 
<dd>List classes <code>ri</code> knows about.  </dd> 
<dt><code>--</code>[<code>no-</code>]<code>pager</code></dt> 
<dd>Send output to a pager, rather than directly to stdout.  </dd> 
<dt><code>-T</code></dt> 
<dd>Synonym for <code>--no-pager</code>.  </dd> 
<dt><code>-w</code> <var>WIDTH</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--width</code>=<var>WIDTH</var></dt> 
<dd>Set the width of the output.  </dd> 
<dt><code>--server</code>[=<var>PORT</var>]</dt> 
<dd>Run RDoc server on the given port. The default port is 8214.  </dd> 
<dt><code>-f</code> <var>FORMAT</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--format</code>=<var>FORMAT</var></dt> 
<dd>Use the selected formatter. The default formatter is <code>bs</code> for paged output and <code>ansi</code> otherwise. Valid formatters are: <code>ansi</code>, <code>bs</code>, <code>markdown</code>, <code>rdoc</code>.  </dd> 
<dt><code>-h</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>--help</code></dt> 
<dd>Show help and exit.  </dd> 
<dt><code>-v</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>--version</code></dt> 
<dd>Output version information and exit.</dd>
</dl>
<p>Data source options:</p>

<dl> 
<dt><code>--</code>[<code>no-</code>]<code>list-doc-dirs</code></dt> 
<dd>List the directories from which <code>ri</code> will source documentation on stdout and exit.  </dd> 
<dt><code>-d</code> <var>DIRNAME</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--doc-dir</code>=<var>DIRNAME</var></dt> 
<dd>List of directories from which to source documentation in addition to the standard directories. May be repeated.  </dd> 
<dt><code>--no-standard-docs</code></dt> 
<dd>Do not include documentation from the Ruby standard library, site_lib, installed gems, or ~/.rdoc. Use with <code>--doc-dir</code>.  </dd> 
<dt><code>--</code>[<code>no-</code>]<code>system</code></dt> 
<dd>Include documentation from Ruby's standard library. Defaults to true.  </dd> 
<dt><code>--</code>[<code>no-</code>]<code>site</code></dt> 
<dd>Include documentation from libraries installed in site_lib. Defaults to true.  </dd> 
<dt><code>--</code>[<code>no-</code>]<code>gems</code></dt> 
<dd>Include documentation from RubyGems. Defaults to true.  </dd> 
<dt><code>--</code>[<code>no-</code>]<code>home</code></dt> 
<dd>Include documentation stored in ~/.rdoc. Defaults to true.</dd>
</dl>
<p>Debug options:</p>

<dl> 
<dt><code>--</code>[<code>no-</code>]<code>profile</code></dt> 
<dd>Run with the Ruby profiler.  </dd> 
<dt><code>--dump</code>=<var>CACHE</var></dt> 
<dd>Dump data from an ri cache or data file.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>RI</code></dt> 
<dd>Options to prepend to those specified on the command-line.  </dd> 
<dt><code>RI_PAGER</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>PAGER</code></dt> 
<dd>Pager program to use for displaying.  </dd> 
<dt><code>HOME</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>USERPROFILE</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>HOMEPATH</code></dt> 
<dd>Path to the user's home directory.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/.rdoc</dt> 
<dd>Path for ri data in the user's home directory.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ruby/">ruby</a>(1), <a href="/docs/linux/man/1-rdoc/">rdoc</a>(1), <a href="/docs/linux/man/1-gem/">gem</a>(1)</p> <h2>REPORTING BUGS</h2>
<ul> <li>Security vulnerabilities should be reported via an email to <a href="mailto:security@ruby-lang.org">security@ruby-lang.org</a>. Reported problems will be published after being fixed.</li> <li>Other bugs and feature requests can be reported via the Ruby Issue Tracking System (<a href="https://bugs.ruby-lang.org/">https://bugs.ruby-lang.org/</a>). Do not report security vulnerabilities via this system because it publishes the vulnerabilities immediately.</li>
</ul> <h2>AUTHORS</h2>
<p>Written by Dave Thomas ⟨dave@pragmaticprogrammer.com⟩.</p>

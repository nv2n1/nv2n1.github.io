---

title: "sa-compile(1)"
name: "sa-compile"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sa-compile/"
description: "sa-compile – compile SpamAssassin ruleset into native code"
---

<p>sa-compile – compile SpamAssassin ruleset into native code</p> <h2>SYNOPSIS</h2>
<p>sa-compile [options]</p><p>Options:</p><pre><code>  --list                        Output base string list to STDOUT
  --sudo                        Use 'sudo' for privilege escalation
  --keep-tmps                   Keep temporary files instead of deleting
  -C path, --configpath=path, --config-file=path
                                Path to standard configuration dir
  -p prefs, --prefspath=file, --prefs-file=file
                                Set user preferences file
  --siteconfigpath=path         Path for site configs
                                (default: /usr/etc/spamassassin)
  --updatedir=path              Directory to place updates
          (default: /var/lib/spamassassin/compiled/&lt;perlversion&gt;/4.000003)
  --cf='config line'            Additional line of configuration
  -D, --debug [area=n,...]      Print debugging messages
  -V, --version                 Print version
  -h, --help                    Print usage message</code></pre><h2>DESCRIPTION</h2>
<p>sa-compile uses &quot;re2c&quot; to compile the site-wide parts of the SpamAssassin ruleset. No part of user_prefs or any files included from user_prefs can be built into the compiled set.</p>
<p>This compiled set is then used by the &quot;Mail::SpamAssassin::Plugin::Rule2XSBody&quot; plugin to speed up SpamAssassin's operation, where possible, and when that plugin is loaded.</p>
<p>&quot;re2c&quot; can match strings much faster than perl code, by constructing a DFA to match many simple strings in parallel, and compiling that to native object code. Not all SpamAssassin rules are amenable to this conversion, however.</p>
<p>This requires &quot;re2c&quot; (see &quot;https://re2c.org/&quot;), and the C compiler used to build Perl XS modules, be installed.</p>
<p>Note that running this, and creating a compiled ruleset, will have no effect on SpamAssassin scanning speeds unless you also edit your &quot;v320.pre&quot; file and ensure this line is uncommented:</p>

<pre>  loadplugin Mail::SpamAssassin::Plugin::Rule2XSBody
</pre>
<p>Additionally, &quot;sa-compile&quot; will not restart &quot;spamd&quot; or otherwise cause a scanner to reload the now-compiled ruleset automatically.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--list</b></dt> 
<dd>Output the extracted base strings to STDOUT, instead of generating the C extension code.</dd> 
<dt><b>--sudo</b></dt> 
<dd>Use <a href="/docs/linux/man/8-sudo/">sudo</a>(8) to run code as 'root' when writing files to the compiled-rules storage area (which is &quot;/var/lib/spamassassin/compiled/5.040/4.000003&quot; by default).</dd> 
<dt><b>--quiet</b></dt> 
<dd>Produce less diagnostic output. Errors will still be displayed.</dd> 
<dt><b>--keep-tmps</b></dt> 
<dd>Keep temporary files after the script completes, instead of deleting them.</dd> 
<dt><b>-C</b> <i>path</i>, <b>--configpath</b>=<i>path</i>, <b>--config-file</b>=<i>path</i></dt> 
<dd>Use the specified path for locating the distributed configuration files. Ignore the default directories (usually &quot;/usr/share/spamassassin&quot; or similar).</dd> 
<dt><b>--siteconfigpath</b>=<i>path</i></dt> 
<dd>Use the specified path for locating site-specific configuration files. Ignore the default directories (usually &quot;/etc/spamassassin&quot; or similar).</dd> 
<dt><b>--updatedir</b></dt> 
<dd>By default, &quot;sa-compile&quot; will use the system-wide rules update directory:  <pre>        /var/lib/spamassassin/compiled/5.040/4.000003
    </pre> <p>If the updates should be stored in another location, specify it here.</p> <p>Note that use of this option is not recommended; if sa-compile is placing the compiled rules the wrong directory, you probably need to rebuild SpamAssassin with different &quot;Makefile.PL&quot; arguments, instead of overriding sa-compile's runtime behaviour.</p> </dd> 
<dt><b>--cf='config line'</b></dt> 
<dd>Add additional lines of configuration directly from the command-line, parsed after the configuration files are read. Multiple <b>--cf</b> arguments can be used, and each will be considered a separate line of configuration.</dd> 
<dt><b>-p</b> <i>prefs</i>, <b>--prefspath</b>=<i>prefs</i>, <b>--prefs-file</b>=<i>prefs</i></dt> 
<dd>Read user score preferences from <i>prefs</i> (usually &quot;$HOME/.spamassassin/user_prefs&quot;) .</dd> 
<dt><b>-D</b> [<i>area,...</i>], <b>--debug</b> [<i>area,...</i>]</dt> 
<dd>Produce debugging output. If no areas are listed, all debugging information is printed. Diagnostic output can also be enabled for each area individually; <i>area</i> is the area of the code to instrument. <p>For more information about which areas (also known as channels) are available, please see the documentation at &lt;https://wiki.apache.org/spamassassin/DebugChannels&gt;.</p> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help message and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print sa-compile version and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>Mail::SpamAssassin</b>(3) <b><a href="/docs/linux/man/1-spamassassin/">spamassassin</a></b>(1) <b><a href="/docs/linux/man/1-spamd/">spamd</a></b>(1)</p> <h2>PREREQUISITES</h2>
<p>&quot;Mail::SpamAssassin&quot; &quot;re2c&quot; &quot;Mail::SpamAssassin::Plugin::Rule2XSBody&quot;</p> <h2>BUGS</h2>
<p>See &lt;https://bz.apache.org/SpamAssassin/&gt;</p> <h2>AUTHORS</h2>
<p>The Apache SpamAssassin(tm) Project &lt;https://spamassassin.apache.org/&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>SpamAssassin is distributed under the Apache License, Version 2.0, as described in the file &quot;LICENSE&quot; included with the distribution.</p>
<p>Copyright (C) 2015 The Apache Software Foundation</p>

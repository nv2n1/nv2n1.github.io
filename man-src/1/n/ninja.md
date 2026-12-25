---

title: "ninja(1)"
name: "ninja"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ninja/"
description: "ninja – small build system closest in spirit to Make"
---

<p>ninja – small build system closest in spirit to Make</p> <h2>DESCRIPTION</h2>
<p>usage: ninja [options] [targets...]</p>
<p>if targets are unspecified, builds the 'default' target (see manual).</p> <h3>options:</h3>
<dl> 
<dt><b>--version</b></dt> 
<dd>print ninja version (&quot;1.13.2&quot;)</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>show all command lines while building</dd> 
<dt><b>--quiet</b></dt> 
<dd>don't show progress status, just command output</dd> 
<dt><b>-C</b> DIR</dt> 
<dd>change to DIR before doing anything else</dd> 
<dt><b>-f</b> FILE</dt> 
<dd>specify input build file [default=build.ninja]</dd> 
<dt><b>-j</b> N</dt> 
<dd>run N jobs in parallel (0 means infinity) [default=#CPUs]</dd> 
<dt><b>-k</b> N</dt> 
<dd>keep going until N jobs fail (0 means infinity) [default=1]</dd> 
<dt><b>-l</b> N</dt> 
<dd>do not start new jobs if the load average is greater than N</dd> 
<dt><b>-n</b></dt> 
<dd>dry run (don't run commands but act like they succeeded)</dd> 
<dt><b>-d</b> MODE</dt> 
<dd>enable debugging (use '-d list' to list modes)</dd> 
<dt><b>-t</b> TOOL</dt> 
<dd>run a subtool (use '-t list' to list subtools)</dd>
<dd>terminates toplevel options; further flags are passed to the tool</dd></dl>
<dl> 
<dt><b>-w</b> FLAG</dt> 
<dd>adjust warnings (use '-w list' to list warnings)</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Gary Kramlich &lt;grim@reaperworld.com&gt; for the Debian GNU/Linux system (but may be used by others).</p>

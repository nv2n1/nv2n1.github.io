---

title: "bakefilize(1)"
name: "bakefilize"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bakefilize/"
description: "bakefilize – prepare Bakefile project for use with Autoconf"
---

<p> bakefilize &#8211; prepare Bakefile project for use with Autoconf </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>bakefilize</code> [<code>--copy</code>] [<code>--dry-run</code>] [<code>--force</code>] [<code>--verbose</code>] [<code>--help</code>]</dt></dl>
<h2>DESCRIPTION</h2>
<dd>For the &quot;autoconf&quot; format, Bakefile creates Makefile.in files that depend on the availability of common pieces of a GNU build system. (config.guess, install-sh, etc.) These tools are part of Automake, which can copy these files into a project&#8217;s directory during processing. <code>bakefilize</code> effectively replaces the <code>automake --add-missing</code> feature. </dd>
<p> It is standard practice in Autoconf-based projects to provide a &quot;bootstrap&quot; script (commonly called either <code>bootstrap</code> or <code>autogen.sh</code>) to run commands like <code>autoconf</code> with the proper flags and in the proper order. You should run <code>bakefilize</code> in that script, at some point before the <code>configure</code> script runs.</p>
<h2>COMMAND LINE OPTIONS</h2>
<p> <code>-c</code>, <code>--copy</code></p>
<dl>
<dd> Copy the files from the Automake directory, rather than the default behavior of making symbolic links.</dd></dl>
<p> <code>-n</code>, <code>--dry-run</code></p>
<dl>
<dd> Only show the commands that would be executed.</dd></dl>
<p> <code>-f</code>, <code>--force</code></p>
<dl>
<dd> Replace all existing files, instead of only adding missing files.</dd></dl>
<p> <code>-v</code>, <code>--verbose</code></p>
<dl>
<dd> Show debugging messages.</dd></dl>
<p> <code>--help</code></p>
<dl>
<dd> Display usage information for <code>bakefilize</code></dd></dl>

---

title: "shtool-version(1)"
name: "shtool-version"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shtool-version/"
description: "shtool-version – GNU shtool maintain version information file"
---

<p>shtool-version – GNU shtool maintain version information file</p> <h2>SYNOPSIS</h2>
<pre><code>shtool version [-l|--language lang] [-n|--name name] [-p|--prefix prefix] [-s|--set version] [-e|--edit] [-i|--increase knob] [-d|--display type] file</code></pre><h2>DESCRIPTION</h2>
<p>This command displays and maintains version information in <i>file</i>.</p>
<p>The version is always described with a triple &lt;<i>version</i>,<i>revision</i>,<i>level</i>&gt; and is represented by a string which always matches the regular expression &quot;&quot;[0-9]+\.[0-9]+[sabp.][0-9]+&quot;&quot;.</p>
<p>The hexadecimal format for a version &quot;v.rtl&quot; is &quot;VVRRTLL&quot; where &quot;VV&quot; and &quot;RR&quot; directly correspond to &quot;v&quot; and &quot;r&quot;, &quot;T&quot; encodes the level type as 9, 2, 1, 0 (representing &quot;s&quot;, &quot;p&quot;/&quot;.&quot;, &quot;b&quot;, &quot;a&quot; in this order) and &quot;LL&quot; is either directly corresponding to &quot;l&quot; or set to 99 if level type is &quot;s&quot;.</p> <h2>OPTIONS</h2>
<p>The following command line options are available.</p>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print verbose information during processing.</dd> 
<dt><b>-l</b>, <b>--language</b> <i>lang</i></dt> 
<dd>Choose format of version file <i>file</i>. <i>lang</i>=&quot;&quot;txt&quot;&quot;, ANSI C (<i>lang</i>=&quot;c&quot;), M4 (<i>lang</i>=&quot;m4&quot;), Perl (<i>lang</i>=&quot;perl&quot;) or Python (<i>lang</i>=&quot;python&quot;). Default is &quot;txt&quot;.</dd> 
<dt><b>-n</b>, <b>--name</b> <i>name</i></dt> 
<dd>Name the program the version is maintained for. Default is &quot;unknown&quot;.</dd> 
<dt><b>-p</b>, <b>--prefix</b> <i>prefix</i> =item <b>-s</b>, <b>--set</b> <i>version</i></dt> 
<dd>Set the version to <i>version</i>.</dd> 
<dt><b>-e</b>, <b>--edit</b></dt> 
<dd>Interactively enter a new version.</dd> 
<dt><b>-i</b>, <b>--increase</b> <i>knob</i></dt> 
<dd>When option ``<b>-i</b>'' is used, the current version in <i>file</i> is updated by increasing one element of the version where <i>knob</i> can be one of the following: ``&quot;v&quot;'' for increasing the version by 1 (and resetting revision and level to 0), ``&quot;r&quot;'' for increasing the revision by 1 (and resetting level to 0) or ``&quot;l&quot;'' for increasing the level by 1.</dd> 
<dt><b>-d</b>, <b>--display</b> <i>type</i></dt> 
<dd>Control the display type: &quot;&quot;short&quot;&quot; for a short version display, &quot;&quot;long&quot;&quot; for a longer version display, &quot;&quot;hex&quot;&quot; for a hexadecimal display of the version and &quot;&quot;libtool&quot;&quot; for a format suitable for use with GNU libtool.</dd>
</dl> <h2>EXAMPLE</h2>
<pre> #   shell script
 shtool version -l c -n FooBar -p foobar -s 1.2b3 version.c
 #   configure.in
 V=`shtool version -l c -d long version.c`
 echo &quot;Configuring FooBar, Version $V&quot;
</pre> <h2>HISTORY</h2>
<p>The <b>GNU shtool</b> <b>version</b> command was originally written by Ralf S. Engelschall &lt;rse@engelschall.com&gt; in 1994 for <b>OSSP eperl</b>. It was later rewritten from scratch for inclusion into <b>GNU shtool</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-shtool/">shtool</a></b>(1).</p>

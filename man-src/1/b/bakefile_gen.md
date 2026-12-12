---

title: "bakefile_gen(1)"
name: "bakefile_gen"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bakefile_gen/"
description: "bakefile_gen – batch bakefile generation"
---

<p> bakefile_gen &#8211; batch bakefile generation </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>bakefile_gen</code> [<code>-d</code><i>DESCFILE</i>&#8230;] [<code>-F</code><i>FORMATS</i>&#8230;] [<code>-D</code><i>VAR</i>=<i>VALUE</i>&#8230;] [<code>-I</code><i>PATH</i>&#8230;] [<code>-c</code>] [<code>--list-files</code>] [<code>-j</code>] [<code>-p</code>] [<code>--dry-run</code>] [<code>-k</code>] [<code>-n</code>] [<code>-v</code>] [<code>-V</code>]</dt></dl>
<h2>DESCRIPTION</h2>
<dd>Calls <code>bakefile</code> with flags listed in description file (Bakefiles.bkgen or file specified using the &#8211;desc option).</dd>
<h2>COMMAND LINE OPTIONS</h2>
<p> <code>--desc</code>=<i>DESCFILE</i></p>
<dl>
<dd> Uses given description file instead of Bakefiles.bkgen.</dd></dl>
<p> <code>--formats</code>=<i>FORMATS</i></p>
<dl>
<dd> Calls Bakefile to generate only makefiles for specified formats. <i>FORMATS</i> is comma-separed list of format names. Formats not included in the list are ignored even if they are listed in &lt;add-formats&gt; tags in the description file.</dd></dl>
<p> <code>--bakefiles</code>=<i>BAKEFILES</i></p>
<dl>
<dd> Calls Bakefile to generate makefiles only from bakefiles that match any wildcard in comma-separed list of wildcards in <i>BAKEFILES</i>. Input files specified using the &lt;input&gt; tag in the description file that don&#8217;t match any of the wildcards are not processed.</dd></dl>
<p> <code>-D</code><i>VAR</i>=<i>VALUE</i></p>
<dl>
<dd> Pass variable definition to Bakefile, overriding any definition in description file or the input bakefile.</dd></dl>
<p> <code>-I</code><i>PATH</i></p>
<dl>
<dd> Add path to the list of directories where Bakefile looks for rules and output templates.</dd></dl>
<p> <code>-c</code>, <code>--clean</code></p>
<dl>
<dd> Removes all output files instead of generating them.</dd></dl>
<p> <code>--list-files</code></p>
<dl>
<dd> Prints the list of output files that would be generated instead of creating them. This command respects the constraints specified using the <code>--format</code> and <code>--bakefile</code> options. It can be used for example to create the list of all makefiles for given format.</dd></dl>
<p> <code>-j</code>, <code>--jobs</code></p>
<dl>
<dd> Number of jobs to run simultaneously. Default is the number of CPUs.</dd></dl>
<p> <code>-p</code>, <code>--pretend</code></p>
<dl>
<dd> Don&#8217;t do anything, only display actions that would be performed.</dd></dl>
<p> <code>--dry-run</code></p>
<dl>
<dd> Process the bakefile normally, but instead of creating or modifying files, just print which files would be changed without actually modifying them.</dd></dl>
<p> <code>-k</code>, <code>--keep-going</code></p>
<dl>
<dd> Do not stop when a target fails.</dd></dl>
<p> <code>-B</code>, <code>--always-make</code></p>
<dl>
<dd> Pretend that all makefiles are out of date and regenerate all of them. <code>-f</code> and <code>-b</code> options are respected.</dd></dl>
<p> <code>-v</code>, <code>--verbose</code></p>
<dl>
<dd> Display detailed information.</dd></dl>
<p> <code>-V</code>, <code>--very-verbose</code></p>
<dl>
<dd> Display even more detailed information.</dd></dl>
<p> <code>--help</code></p>
<dl>
<dd> Display usage information for <code>bakefile_gen</code></dd></dl>

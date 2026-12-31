---

title: "ezstream-file(1)"
name: "ezstream-file"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ezstream-file/"
description: "ezstream-file – script to stream files from the command line"
---

<p><code>ezstream-file</code> – script to stream files from the command line</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ezstream-file</code></td> <td>[<code>-hqrVv</code>] [<code>-p</code> <var>pidfile</var>] [<code>-T</code> <var>cfg_template</var>] [<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>ezstream-file</code> script uses an <code>ezstream</code> configuration file template to stream a list of files given on the command line, or via standard input. In other words, filenames are written to a temporary playlist, and a template-based configuration is generated to stream them.</p>
<p>The path to a configuration template must be provided, either by using the <code>-T</code> command line argument, or the <code>EZSTREAM_TEMPLATE</code> environment variable.</p>
<p>The configuration template must be a valid playlist configuration, and contain the follwing configuration statement inside the &lt;media /&gt; block:</p> <pre>&lt;filename&gt;%FILENAME%&lt;/filename&gt;</pre> <p>If no input files are specified, the list of files to be streamed are read from standard input.</p>
<p>Lastly, the <code>EZSTREAM</code> environment variable allows to specify an alternate <code>ezstream</code> binary.</p> <h3>Command line parameters</h3>
<dl> 
<dt><code>-h</code></dt> 
<dd>Print a summary of available command line parameters with short descriptions and exit.</dd> 
<dt><code>-p</code> <var>pidfile</var></dt> 
<dd>(Passed to <code>ezstream</code>.) Write the <code>ezstream-file</code> process ID (a single number) to <var>pidfile</var>.</dd> 
<dt><code>-q</code></dt> 
<dd>(Passed to <code>ezstream</code>.) Be more quiet. Suppress the output that external programs send to standard error.</dd> 
<dt><code>-r</code></dt> 
<dd>(Passed to <code>ezstream</code>.) Show a real-time stream status information line on standard output. Implies <code>-q</code>.</dd> 
<dt><code>-T</code> <var>cfg_template</var></dt> 
<dd>Use the configuration in <var>cfg_template</var>, overriding the default set in the <code>EZSTREAM_TEMPLATE</code> environment variable.</dd> 
<dt><code>-V</code></dt> 
<dd>Print the <code>ezstream-file</code> version number and exit.</dd> 
<dt><code>-v</code></dt> 
<dd>(Passed to <code>ezstream</code>.) Produce more verbose output from <code>ezstream</code>. Use twice for even more verbose output.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/usr/share/doc/ezstream/examples</dt> 
<dd>Directory containing example configuration files for various uses of <code>ezstream</code>, as well as example playlist and metadata scripts.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ezstream/">ezstream</a>(1), ezstream-cfgmigrate(1)</p> <h2>AUTHORS</h2>
<p>The <code>ezstream-file</code> script and this manual were written by Moritz Grimm.</p>

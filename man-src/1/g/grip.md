---

title: "grip(1)"
name: "grip"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grip/"
description: "grip – Preview GitHub Markdown files like Readme locally"
---

<p><b>grip </b>- Preview GitHub Markdown files like Readme locally <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>grip [options] [PATH] [ADDRESS]</code></pre><h2>DESCRIPTION</h2>
<p>Grip is a command-line server application written in Python that uses the GitHub markdown API to render a local readme file. The styles come directly from GitHub, so you'll know exactly how it will appear. Changes you make to the Readme will be instantly reflected in the browser without requiring a page refresh.</p>
<p>Privacy notice: by default all documents will be sent to GitHub (Microsoft).</p> <h2>OPTIONS</h2>
<p><i>PATH</i> is a file to render or a directory containing README.md. Use - for stdin.</p>
<p><i>ADDRESS</i> is what to listen on, of the form HOST[:PORT], or just PORT</p>
<dl> 
<dt><b><b>--user-content</b></b></dt> 
<dd>Render as user-content like comments or issues.</dd> 
<dt><b><b>--context</b>=&lt;repo&gt;</b></dt> 
<dd>The repository context, only taken into account when using <b>--user-content</b>.</dd> 
<dt><b><b>--user</b>=&lt;username&gt;</b></dt> 
<dd>A GitHub username for API authentication. If used without the <b>--pass</b> option, an upcoming password input will be necessary.</dd> 
<dt><b><b>--pass</b>=&lt;password&gt;</b></dt> 
<dd>A GitHub password or auth token for API auth.</dd> 
<dt><b><b>--wide</b></b></dt> 
<dd>Renders wide, i.e. when the side nav is collapsed.</dd> 
<dt><b><b>--clear</b></b></dt> 
<dd>Clears the cached styles and assets and exits.</dd> 
<dt><b><b>--export</b></b></dt> 
<dd>Exports to &lt;path&gt;.html or README.md instead of serving, optionally using [&lt;address&gt;] as the out file (- for stdout).</dd> 
<dt><b><b>--no-inline</b></b></dt> 
<dd>Link to styles instead inlining when using <b>--export</b>.</dd> 
<dt><b><b>-b</b> <b>--browser</b></b></dt> 
<dd>Open a tab in the browser after the server starts.</dd> 
<dt><b><b>--api-url</b>=&lt;url&gt;</b></dt> 
<dd>Specify a different base URL for the github API, for example that of a Github Enterprise instance. Default is the public API: https://api.github.com</dd> 
<dt><b><b>--title</b>=&lt;title&gt;</b></dt> 
<dd>Manually sets the page's title. The default is the filename.</dd> 
<dt><b><b>--norefresh</b></b></dt> 
<dd>Do not automatically refresh the Readme content when the file changes.</dd> 
<dt><b><b>--quiet</b></b></dt> 
<dd>Do not print to the terminal.</dd> 
<dt><b><b>-V</b>, <b>--version</b></b></dt> 
<dd>Version info.</dd> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Show help message and exit.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>GRIPHOME</b></dt> 
<dd>Specify an alternative settings.py location, &quot;~/.<b>grip</b>&quot; by default.</dd> 
<dt><b>GRIPURL</b></dt> 
<dd>The URL of the Grip server, &quot;/__/<b>grip</b>&quot; by default.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To render the readme of a repository:</p>

<pre>    $ grip
</pre><p>Now open a browser and visit http://localhost:6419. Or run with <b>-b</b> and Grip will open a new browser tab for you.</p><p>You can also specify a port:</p>

<pre>    $ grip 80
</pre><p>Or an explicit file:</p>
<pre>    $ grip AUTHORS.md
</pre><p>Alternatively, you could just run <b>grip</b> and visit http://localhost:6419/AUTHORS.md since Grip supports relative URLs.</p><p>You can combine the previous examples:</p>

<pre>    $ grip AUTHORS.md 80
</pre><p>Or specify a hostname instead of a port.:</p>
<pre>    $ grip CHANGES.md 0.0.0.0
</pre><p>Or provide both:</p>
<pre>    $ grip . 0.0.0.0:80
</pre><p>You can even bypass the server and export to a single HTML file, with all the styles and assets inlined:</p>
<pre>    $ grip --export
</pre><p>Control the output name with the second argument:</p>
<pre>    $ grip README.md --export readme.html
</pre><p>If you're exporting a bunch of files, you can prevent styles from being inlined to save space with <b>--no-inline</b>:</p>
<pre>    $ grip README.md --export --no-inline introduction.html
</pre><p>Reading from stdin:</p>
<pre>    $ cat README.md | grip -
</pre><p>Writing to stdout:</p>
<pre>    $ grip AUTHORS.md --export - | bcat
</pre><p>And both is also supported, allowing you to use Grip with other programs:</p>
<pre>    $ cat README.md | grip --export - | less
</pre><p>Rendering as user-content like comments and issues is also supported, with an optional repository context for linking to issues:</p>
<pre>    $ grip --user-content --context=joeyespo/grip
</pre> <h2>BUGS</h2>
<p>Bugs should be reported as issues at the project's GitHub page: &lt;https://github.com/joeyespo/<b>grip</b>/issues&gt;</p> <h2>AUTHOR</h2>
<p>Grip is developed by Joe Esposito &lt;joe@joeyespo.com&gt;.</p>
<p>This man page was written by Tiago Ilieve &lt;tiago.myhro@gmail.com&gt; for the Debian distribution (but it may be used by others).</p>

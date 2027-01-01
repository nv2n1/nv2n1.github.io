---

title: "rdiff(1)"
name: "rdiff"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rdiff/"
description: "rdiff – compute and apply signature-based file differences"
---

<p>rdiff – compute and apply signature-based file differences</p> <h2>SYNOPSYS</h2>
<pre><b>rdiff</b> [<i>options</i>] <b>signature</b> <i>old-file signature-file</i></pre>
<pre><b>rdiff</b> [<i>options</i>] <b>delta</b> <i>signature-file new-file delta-file</i></pre>
<pre><b>rdiff</b> [<i>options</i>] <b>patch</b> <i>old-file delta-file new-file</i></pre> <h2>USAGE</h2>
<p>You can use <b>rdiff</b> to update files, much like <b>rsync</b> does. However, unlike <b>rsync</b>, <b>rdiff</b> puts you in control. There are three steps to updating a file: <b>signature</b>, <b>delta</b>, and <b>patch</b>. Use the <b>signature</b> subcommand to generate a small <i>signature-file</i> from the <i>old-file</i>. Use the <b>delta</b> subcommand to generate a small <i>delta-file</i> from the <i>signature-file</i> to the <i>new-file</i>. Use the <b>patch</b> subcommand to apply the <i>delta-file</i> to the <i>old-file</i> to regenerate the <i>new-file</i>.</p>
 <h2>DESCRIPTION</h2>
<p>In every case where a filename must be specified, - may be used instead to mean either standard input or standard output as appropriate. Be aware that if you do this, you'll need to terminate your <i>options</i> with -- or <b>rdiff</b> will think you are passing it an empty option.</p> <h2>RETURN VALUE</h2>
<p>0 for successful completion, 1 for environmental problems (file not found, invalid options, IO error, etc), 2 for a corrupt file and 3 for an internal error or unhandled situation in librsync or rdiff.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-librsync/">librsync</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Martin Pool &lt;mbp@sourcefrog.net&gt;</p>
<p>The original rsync algorithm was discovered by Andrew Tridgell.</p>
<p>rdiff development has been supported by Linuxcare, Inc and VA Linux Systems.</p>

---

title: "gvimdiff(1)"
name: "gvimdiff"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gvimdiff/"
description: "vimdiff – edit between two and eight versions of a file with Vim and show differences"
---

<p>vimdiff – edit between two and eight versions of a file with Vim and show differences</p> <h2>SYNOPSIS</h2>
<p>vimdiff [options] file1 file2 [file3 [file4 [file5 [file6 [file7 [file8]]]]]]</p><p>gvimdiff</p><h2>DESCRIPTION</h2>
<p><b>Vimdiff</b> starts <b>Vim</b> on two up to eight files. Each file gets its own window. The differences between the files are highlighted. This is a nice way to inspect changes and to move changes from one version to another version of the same file.</p>
<p>See <a href="/docs/linux/man/1-vim/">vim</a>(1) for details about Vim itself.</p>
<p>When started as <b>gvimdiff</b> the GUI will be started, if available.</p>
<p>In each window the 'diff' option will be set, which causes the differences to be highlighted. <br/> The 'wrap' and 'scrollbind' options are set to make the text look good. <br/> The 'foldmethod' option is set to &quot;diff&quot;, which puts ranges of lines without changes in a fold. 'foldcolumn' is set to two to make it easy to spot the folds and open or close them.</p> <h2>OPTIONS</h2>
<p>Vertical splits are used to align the lines, as if the &quot;-O&quot; argument was used. To use horizontal splits instead, use the &quot;-o&quot; argument.</p>
<p>For all other arguments see <a href="/docs/linux/man/1-vim/">vim</a>(1).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-vim/">vim</a>(1)</p> <h2>AUTHOR</h2>
<p>Most of <b>Vim</b> was made by Bram Moolenaar, with a lot of help from others. See &quot;:help credits&quot; in <b>Vim.</b></p>

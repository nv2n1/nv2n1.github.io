---

title: "zile(1)"
name: "zile"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zile/"
description: "Zile – Zile Is Lossy Emacs"
---

<p>Zile – Zile Is Lossy Emacs</p> <h2>SYNOPSIS</h2>
<pre><code>zile [OPTION-OR-FILENAME]...</code></pre><h2>DESCRIPTION</h2>
<p>Zile is a lightweight Emacs clone that provides a subset of Emacs's functionality suitable for basic editing.</p>
<p>Run Zile, the lightweight Emacs clone.</p>
<p>Initialization options:</p>
<dl> 
<dt><b>--no-init-file</b>, <b>-q</b></dt> 
<dd>do not load ~/.zile</dd> 
<dt><b>--funcall</b>, <b>-f</b> FUNC</dt> 
<dd>call Zile Lisp function FUNC with no arguments</dd> 
<dt><b>--load</b>, <b>-l</b> FILE</dt> 
<dd>load Zile Lisp FILE using the load function</dd> 
<dt><b>--help</b></dt> 
<dd>display this help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>display version information and exit</dd>
</dl>
<p>Action options:</p>
<dl> 
<dt>FILE</dt> 
<dd>visit FILE using find-file</dd> 
<dt>+LINE FILE</dt> 
<dd>visit FILE using find-file, then go to line LINE</dd>
</dl>
<p>Exit status is 0 if OK, 1 if it cannot start up, for example because of an invalid command-line argument, and 2 if it crashes or runs out of memory.</p> <h2>FILES</h2>
<p>~/.zile — user's Zile init file</p>
<p>/usr/share/doc/zile/dotzile.sample — which contains some useful code for the init file.</p> <h2>AUTHOR</h2>
<p>Zile was written by Sandro Sigala, David A. Capello and Reuben Thomas. The Lisp interpreter is based on code by Scott Lawrence.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to bug-zile@gnu.org.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020 Free Software Foundation, Inc. GNU Zile comes with ABSOLUTELY NO WARRANTY. You may redistribute copies of Zile under the terms of the GNU General Public License. For more information about these matters, see the file named COPYING.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-emacs/">emacs</a></b>(1)</p>

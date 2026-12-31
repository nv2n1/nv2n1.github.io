---

title: "csi(1)"
name: "csi"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csi/"
description: "csi – The CHICKEN Scheme interpreter"
---

<p><code>csi</code> – The CHICKEN Scheme interpreter</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>csi</code></td> <td>[<var>OPTION ...</var>] [<var>FILENAME ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>csi</code> is an interpreter for the programming language Scheme supporting most of the features as described in the Revised^5 Report on the Algorithmic Language Scheme. <code>csi</code> is implemented as a program compiled with the CHICKEN compiler.</p>
<p><var>FILENAME</var> is a Scheme source file name with optional extension. <var>OPTION</var> may be one of the following:</p>
<dl> 
<dt><code>-h</code>, <code>-help</code></dt> 
<dd>Display usage and exit.</dd> 
<dt><code>-version</code></dt> 
<dd>Display version and exit.</dd> 
<dt><code>-release</code></dt> 
<dd>Print release number and exit.</dd> 
<dt><code>-i</code>, <code>-case-insensitive</code></dt> 
<dd>Enable case-insensitive reading.</dd> 
<dt><code>-e</code> <var>EXPRESSION</var>, <code>-eval</code> <var>EXPRESSION</var></dt> 
<dd>Evaluate the given expression.</dd> 
<dt><code>-p</code> <var>EXPRESSION</var>, <code>-print</code> <var>EXPRESSION</var></dt> 
<dd>Evaluate and print the result(s) of the given expression.</dd> 
<dt><code>-P</code> <var>EXPRESSION</var>, <code>-pretty-print</code> <var>EXPRESSION</var></dt> 
<dd>Evaluate and print result(s) prettily.</dd> 
<dt><code>-D</code> <var>SYMBOL</var>, <code>-feature</code> <var>SYMBOL</var></dt> 
<dd>Register feature identifier.</dd> 
<dt><code>-no-feature</code> <var>SYMBOL</var></dt> 
<dd>Disable built-in feature identifier.</dd> 
<dt><code>-q</code>, <code>-quiet</code></dt> 
<dd>Do not print banner.</dd> 
<dt><code>-n</code>, <code>-no-init</code></dt> 
<dd>Do not load initialization file. ‘.csirc’</dd> 
<dt><code>-b</code>, <code>-batch</code></dt> 
<dd>Terminate after command-line processing.</dd> 
<dt><code>-w</code>, <code>-no-warnings</code></dt> 
<dd>Disable all warnings.</dd> 
<dt><code>-K</code> <var>STYLE</var>, <code>-keyword-style</code> <var>STYLE</var></dt> 
<dd>Enable alternative keyword-syntax (prefix, suffix or none)</dd> 
<dt><code>-no-parentheses-synonyms</code></dt> 
<dd>Disable list delimiter synonyms.</dd> 
<dt><code>-no-symbol-escape</code></dt> 
<dd>Disables support for escaped symbols.</dd> 
<dt><code>-r5rs-syntax</code></dt> 
<dd>Disable the CHICKEN extensions to R5RS syntax.</dd> 
<dt><code>-s</code> <var>PATHNAME</var>, <code>-script</code> <var>PATHNAME</var></dt> 
<dd>Use interpreter for shell scripts.</dd> 
<dt><code>-ss</code> <var>PATHNAME</var></dt> 
<dd>Run a script with a ‘main’ procedure</dd> 
<dt><code>-sx</code> <var>PATHNAME</var></dt> 
<dd>Same as <code>-s</code>, but print each expression as it is evaluated.</dd> 
<dt><code>-setup-mode</code></dt> 
<dd>Prefer the current directory when locating extensions.</dd> 
<dt><code>-R</code> <var>NAME</var>, <code>-require-extension</code> <var>NAME</var></dt> 
<dd>Import extension before executing code.</dd> 
<dt><code>-I</code> <var>PATHNAME</var>, <code>-include-path</code> <var>PATHNAME</var></dt> 
<dd>Add <var>PATHNAME</var> to the include path.</dd> 
<dt><code>--</code></dt> 
<dd>Ignore all following options.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The following environment variables change the behaviour of <code>csi</code>:</p>
<dl> 
<dt><code>CSI_OPTIONS</code></dt> 
<dd>When set to a string of command-line options, then the options are passed implicitly to every direct or indirect invocation of <code>csi</code>. Note that runtime options of the form ‘-:⟨OPTIONS⟩’ cannot be passed using this method.</dd> 
<dt><code>CHICKEN_INCLUDE_PATH</code></dt> 
<dd>Contains one or more pathnames where the interpreter should also look for include files, separated by ‘;’ characters.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>$XDG_CONFIG_HOME/chicken/csirc</dt> 
<dd>Scheme file loaded on startup. ( <code>$XDG_CONFIG_HOME</code> defaults to $HOME/.config )</dd> 
<dt>$HOME/.csirc</dt> 
<dd>Scheme file loaded on startup if the previous one doesn’t exists.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>csi</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-chicken/">chicken</a>(1), <a href="/docs/linux/man/1-csc/">csc</a>(1)</p>
<p>More information can be found in the <a href="http://wiki.call-cc.org/manual/index">CHICKEN User's Manual</a>.</p> <h2>AUTHORS</h2>
<p>The CHICKEN Team</p> <h2>BUGS</h2>
<p>Submit bug reports by e-mail to <a href="mailto:chicken-janitors@nongnu.org">chicken-janitors@nongnu.org</a></p>

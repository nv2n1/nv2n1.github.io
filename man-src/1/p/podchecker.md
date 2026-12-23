---

title: "podchecker(1)"
name: "podchecker"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podchecker/"
description: "podchecker – check the syntax of POD format documentation files"
---

<p>podchecker – check the syntax of POD format documentation files</p> <h2>SYNOPSIS</h2>
<pre><code>podchecker [-help] [-man]
    [-(no)warnings] [file ...]</code></pre><h2>OPTIONS AND ARGUMENTS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Print a brief help message and exit.</dd> 
<dt><b>-man</b></dt> 
<dd>Print the manual page and exit.</dd> 
<dt><b>-quiet</b></dt> 
<dd>Do not print a success message.</dd> 
<dt><b>-warnings</b> <b>-nowarnings</b></dt> 
<dd>Turn on/off printing of warnings. Repeating <b>-warnings</b> increases the warning level, i.e. more warnings are printed. Currently increasing to level two causes flagging of unescaped &quot;&lt;,&gt;&quot; characters.</dd> 
<dt><i>file</i></dt> 
<dd>The pathname of a POD file to syntax-check (defaults to standard input).</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>podchecker</b> will read the given input files looking for POD syntax errors in the POD documentation and will print any errors it find to STDERR. At the end, it will print a status message indicating the number of errors found.</p>
<p>Directories are ignored, an appropriate warning message is printed.</p>
<p><b>podchecker</b> invokes the <b>podchecker()</b> function exported by <b>Pod::Checker</b> Please see &quot;<b>podchecker()</b>&quot; in Pod::Checker for more details.</p> <h2>RETURN VALUE</h2>
<p><b>podchecker</b> returns a 0 (zero) exit status if all specified POD files are ok.</p> <h2>ERRORS</h2>
<p><b>podchecker</b> returns the exit status 1 if at least one of the given POD files has syntax errors.</p>
<p>The status 2 indicates that at least one of the specified files does not contain <i>any</i> POD commands.</p>
<p>Status 1 overrides status 2. If you want unambiguous results, call <b>podchecker</b> with one single argument only.</p> <h2>SEE ALSO</h2>
<p>Pod::Simple and Pod::Checker</p> <h2>AUTHORS</h2>
<p>Please report bugs using &lt;http://rt.cpan.org&gt;.</p>
<p>Brad Appleton &lt;bradapp@enteract.com&gt;, Marek Rouchal &lt;marekr@cpan.org&gt;</p>
<p>Based on code for <b>Pod::Text::<a href="/docs/linux/man/1-pod2text/">pod2text</a>(1)</b> written by Tom Christiansen &lt;tchrist@mox.perl.com&gt;</p>

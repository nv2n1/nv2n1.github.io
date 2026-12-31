---

title: "podselect(1)"
name: "podselect"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podselect/"
description: "podselect – print selected sections of pod documentation on standard output"
---

<p>podselect – print selected sections of pod documentation on standard output</p> <h2>SYNOPSIS</h2>
<pre><code>podselect [-help] [-man] [-section section-spec] [file ...]</code></pre><h2>OPTIONS AND ARGUMENTS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Print a brief help message and exit.</dd> 
<dt><b>-man</b></dt> 
<dd>Print the manual page and exit.</dd> 
<dt><b>-section</b> <i>section-spec</i></dt> 
<dd>Specify a section to include in the output. See &quot;SECTION SPECIFICATIONS&quot; in Pod::Parser for the format to use for <i>section-spec</i>. This option may be given multiple times on the command line.</dd> 
<dt><i>file</i></dt> 
<dd>The pathname of a file from which to select sections of pod documentation (defaults to standard input).</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>podselect</b> will read the given input files looking for pod documentation and will print out (in raw pod format) all sections that match one ore more of the given section specifications. If no section specifications are given than all pod sections encountered are output.</p>
<p><b>podselect</b> invokes the <b>podselect()</b> function exported by <b>Pod::Select</b> Please see &quot;<b>podselect()</b>&quot; in Pod::Select for more details.</p> <h2>SEE ALSO</h2>
<p>Pod::Parser and Pod::Select</p> <h2>AUTHOR</h2>
<p>Please report bugs using &lt;http://rt.cpan.org&gt;.</p>
<p>Brad Appleton &lt;bradapp@enteract.com&gt;</p>
<p>Based on code for <b>Pod::Text::<a href="/docs/linux/man/1-pod2text/">pod2text</a>(1)</b> written by Tom Christiansen &lt;tchrist@mox.perl.com&gt;</p>

---

title: "octave-cli(1)"
name: "octave-cli"
section: "1"
letter: "o"
url: "/docs/linux/man/1-octave-cli/"
description: "octave-cli – A high-level interactive programming language for numerical computations"
---

<p>octave-cli – A high-level interactive programming language for numerical computations</p> <h2>SYNOPSIS</h2>
<pre><code>octave-cli [option]... [FILE]</code></pre><h2>DESCRIPTION</h2>
<p>Octave is a high-level interactive scientific programming language. It has a powerful mathematics-oriented syntax for solving problems numerically, as well as built-in 2-D/3-D plotting and visualization tools. Programs may also be run in batch mode to process data without interaction. <b>octave-cli</b> has been compiled without any GUI support (Qt) which makes it smaller than the default <b>octave</b> executable; the integrated development environment is restricted to the command-line interface (CLI).</p> <h2>OPTIONS</h2>
<p>A list of the most useful command-line options for <b>octave-cli</b> is available by running the following command from the shell.</p>
<pre><b>octave-cli --help</b>
</pre> <h2>DOCUMENTATION</h2>
<p>The primary documentation for Octave is written using Texinfo, the GNU documentation system, which allows the same source files to produce both online and printed versions of the manual.</p>
<p>You can read the built-in copy of the Octave documentation by issuing the following command from within <b>octave-cli</b>.</p>
<pre>    octave:1&gt; <b>doc</b>
</pre><p>The Info files may also be read with a stand-alone program such as <b>info</b> or <b>xinfo</b>. HTML, Postscript, or PDF versions of the documentation are installed on many systems as well. The latest version of the documentation is available at <a href="https://docs.octave.org/latest">https://docs.octave.org/latest</a>.</p><h2>BUGS</h2>
<p>The Octave project maintains a bug tracker at <a href="https://bugs.octave.org">https://bugs.octave.org</a>.</p>
<p>Before submitting a new item please read the instructions at <a href="https://www.octave.org/bugs.html">https://www.octave.org/bugs.html</a> on how to submit a useful report.</p> <h2>FILES</h2>
<p>Upon startup Octave looks for four initialization files. Each file may contain any number of valid Octave commands.</p>
<dl> 
<dt><i>octave-home</i>/share/octave/site/m/startup/octaverc</dt> 
<dd>Site-wide initialization file which changes options for all users. <i>octave-home</i> is the directory where Octave was installed such as <i>/usr/local</i>.</dd> 
<dt><i>octave-home</i>/share/octave/<i>version</i>/m/startup/octaverc</dt> 
<dd>Site-wide initialization file for Octave version <i>version</i>.</dd> 
<dt>~/.octaverc</dt> 
<dd>User's personal initialization file.</dd> 
<dt>.octaverc</dt> 
<dd>Project-specific initialization file located in the current directory.</dd>
</dl> <h2>INTERNET RESOURCES</h2>
<p>Home page: <a href="https://octave.org">https://octave.org</a> <br/> Documentation: <a href="https://docs.octave.org/latest">https://docs.octave.org/latest</a> <br/> Support resources: <a href="https://octave.org/support">https://octave.org/support</a> <br/> Packages: <a href="https://packages.octave.org">https://packages.octave.org</a> <br/> Online forum: <a href="https://octave.discourse.group">https://octave.discourse.group</a></p> <h2>AUTHOR</h2>
<p>John W. Eaton and many others. The list of contributors to the Octave project may be shown from within <b>octave-cli</b> by executing &quot;<b>doc Acknowledgements</b>&quot;. The list is also available online at <a href="https://docs.octave.org/latest/Acknowledgements.html">https://docs.octave.org/latest/Acknowledgements.html</a>.</p>

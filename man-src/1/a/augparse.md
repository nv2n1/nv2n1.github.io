---

title: "augparse(1)"
name: "augparse"
section: "1"
letter: "a"
url: "/docs/linux/man/1-augparse/"
description: "augparse – execute an Augeas module"
---

<p>augparse – execute an Augeas module</p> <h2>SYNOPSIS</h2>
<pre><code>augparse [OPTIONS] MODULE</code></pre><h2>DESCRIPTION</h2>
<p>Execute an Augeas module, most commonly to evaluate the tests it contains.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-I</b>, <b>--include</b>=<i>DIR</i></dt> 
<dd>Add DIR to the module loadpath. Can be given multiple times. The directories set here are searched before any directories specified in the AUGEAS_LENS_LIB environment variable, and before the default directory <i>/usr/share/augeas/lenses</i>.</dd> 
<dt><b>-t</b>, <b>--trace</b></dt> 
<dd>Print a trace of the modules that are being loaded.</dd> 
<dt><b>--nostdinc</b></dt> 
<dd>Do not search any of the default directories for modules. When this option is set, only directories specified explicitly with <b>-I</b> or specified in <b>AUGEAS_LENS_LIB</b> will be searched for modules.</dd> 
<dt><b>--notypecheck</b></dt> 
<dd>Do not perform lens type checks. Only use this option during lens development and make sure you typecheck lenses when you are done developing - you should never use a lens that hasn't been typechecked. This option is sometimes useful when you are working on unit tests for a lens to speed up the time it takes to repeatedly run and fix tests.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b>-h</b></dt> 
<dd>Display this help and exit</dd>
</dl> <h2>EXAMPLES</h2>
<p>To run the tests in <i>lenses/tests/test_foo.aug</i> and use modules from the directory <i>lenses</i>, run</p>

<p>augparse -I lenses lenses/tests/test_foo.aug</p> <h2>TESTS</h2>
<p>Tests can appear as top-level forms anywhere in a module. Generally, the tests for a module <i>lenses/foo.aug</i> are kept in a separate file, usually in <i>lenses/tests/test_foo.aug</i>.</p>
<p>There are two different kinds of tests that Augeas can run: <b>get</b> and <b>put</b> tests. The syntax for <b>get</b> tests is</p>

<p>test LENS get STRING = RESULT</p>
<p>which applies the <i>get</i> direction of the lens LENS to STRING and compares it with the given RESULT. RESULT can either be a tree literal, the symbol <b>?</b> to print the result of applying LENS to STRING, or the symbol <b>*</b> to indicate that the test should produce an exception.</p>
<p>The syntax for <b>put</b> tests is</p>

<p>test LENS put STRING after COMMANDS = RESULT</p>
<p>which first applies the <i>get</i> direction of the lens LENS to STRING, then applies the given COMMANDS to the resulting tree, and finally transforms the modified tree back to a string using the <i>put</i> direction of LENS. The resulting string is then compared to RESULT, which can be a string, the symbol <b>?</b> to print the result of applying LENS to STRING, or the symbol <b>*</b> to indicate that the test should produce an exception.</p> <h2>AUTHOR</h2>
<p>David Lutterkort &lt;lutter@watzmann.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007-2016 David Lutterkort</p>
<p>Augeas (and augparse) are distributed under the GNU Lesser General Public License (LGPL)</p> <h2>SEE ALSO</h2>
<p><b>Augeas</b> project homepage &lt;http://www.augeas.net/&gt;</p>
<p>augtool</p>

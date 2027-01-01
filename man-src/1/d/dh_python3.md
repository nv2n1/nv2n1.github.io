---

title: "dh_python3(1)"
name: "dh_python3"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_python3/"
description: "dh_python3 – calculates Python dependencies, adds maintainer scripts to byte compile files, etc."
---

<p>dh_python3 - calculates Python dependencies, adds maintainer scripts to byte compile files, etc.</p> <h2>SYNOPSIS</h2>
<pre><code>dh_python3 -p PACKAGE [-V [X.Y][-][A.B]] DIR [-X REGEXPR]</code></pre><h2>DESCRIPTION</h2> <h3>QUICK GUIDE FOR MAINTAINERS</h3> <ul> <li>build depend on dh-python</li> <li>build-depend on python3 (Python application) or python3-all (Python module) or python3-all-dev (Python extension),</li> <li>if necessary, describe supported Python 3 versions via X-Python3-Version field in debian/control,</li> <li>build module/application using its standard build system (pybuild wrapper recommended, see pybuild.1 for more details), remember to build extensions for all supported Python 3 versions (loop over <b>py3versions -vr</b>),</li> <li>install files to the <i>standard</i> locations, add <i>--install-layout=deb</i> to setup.py's install command if your package is using distutils,</li> <li>add <i>python3</i> to dh's --with option, or:</li> <li>call <b>dh_python3</b> in the <i>binary-*</i> target,</li> <li>add <i>${python3:Depends}</i> to Depends</li>
</ul>
<h3>NOTES</h3> <h3>dependencies</h3>
<p>dh_python3 tries to translate Python dependencies from <i>Requires-Dist</i> entries in <i>dist-info</i> or <i>requires.txt</i> contents in <i>egg-info</i> to Debian dependencies. In many cases, this works without any additional configuration because dh_python3 comes with a build-in mapping of Python module names to Debian packages that is periodically regenerated from the Debian archive. By default, the version information in the Python dependencies is discarded. If you want dh_python3 to generate more strict dependencies (e.g. to avoid ABI problems), or if the automatic mapping does not work correctly for your package, you have to provide dh_python3 with additional rules for the translation of Python module to Debian package dependencies.</p>
<p>For a package <i>python3-foo</i> that depends on a package <i>python3-bar</i>, there are two files that may provide such rules:</p> <dl> 
<dt>1.</dt> 
<dd>If the <i>python3-foo</i> source package ships with a <i>debian/py3dist-overrides</i> file, this file is used by dh_python3 during the build of <i>python3-foo</i>.</dd> 
<dt>2.</dt> 
<dd>If the <i>python3-bar</i> source package ships with a <i>debian/python3-bar.pydist</i> file (and uses dh_python3), this file will be included in the binary package as <i>/usr/share/python3/dist/python3-bar</i>. During the build of <i>python3-foo</i>, dh_python3 will then find and use the file.</dd>
</dl><p>Both files have the same format described in <i>/usr/share/doc/dh-python/README.PyDist</i>. If all you want is to generate versioned dependencies (and assuming that the <i>python3-bar</i> package provides the <i>pybar</i> Python module), in most cases it will be sufficient to put the line <b>pybar python3-bar; PEP440</b> into either of the above files.</p> <h3>private dirs</h3>
<p><i>/usr/share/foo</i>, <i>/usr/share/games/foo</i>, <i>/usr/lib/foo</i> and <i>/usr/lib/games/foo</i> private directories are scanned for Python files by default (where <i>foo</i> is binary package name). If your package ships Python files in some other directory, add another dh_python3 call in debian/rules with directory name as an argument - you can use different set of options in this call. If you need to change options (f.e. a list of supported Python 3 versions) for a private directory that is checked by default, invoke dh_python3 with --skip-private option and add another call with a path to this directory and new options.</p> <h3>debug packages</h3>
<p>In binary packages which name ends with <i>-dbg</i>, all files in <i>/usr/lib/python3/dist-packages/</i> directory that have extensions different than <i>so</i> or <i>h</i> are removed by default. Use --no-dbg-cleaning option to disable this feature.</p> <h3>pyinstall files</h3>
<p>Files listed in debian/pkg.pyinstall file will be installed as public modules (i.e. into .../dist-packages/ directory) for all requested Python versions.</p>
<p>Syntax: <b>path/to/file [NAMESPACE] [VERSION_RANGE]</b></p>
<p>debian directory is automatically removed from the path, so you can place your files in debian/ directory and install them from this location (if you want to install them in &quot;debian&quot; namespace, set NAMESPACE to debian). If NAMESPACE is set, all listed files will be installed in .../dist-packages/NAMESPACE/ directory.</p> <dl> 
<dt><b>Examples:</b></dt> 

</dl> <ul> <li><b>foo.py</b> installs .../dist-packages/foo.py for all supported Python versions</li> <li><b>foo/bar.py 3.3-</b> installs .../dist-packages/foo/bar.py for versions &gt;= 3.3</li> <li><b>foo/bar.py spam</b> installs .../dist-packages/spam/bar.py</li> <li><b>debian/*.py spam.egg 3.2</b> installs .../python3.2/dist-packages/spam/egg/*.py files</li>
</ul>
<h3>pyremove files</h3>
<p>If you want to remove some public modules (i.e. files in .../dist-packages/ directory) installed by build system (from all supported Python versions or only from a subset of these versions), add them to debian/pkg.pyremove file.</p> <dl> 
<dt><b>Examples:</b></dt> 

</dl> <ul> <li><b>*.pth</b> removes .pth files from .../dist-packages/</li> <li><b>bar/baz.py 3.2</b> removes .../python3.2/dist-packages/bar/baz.py</li>
</ul>
<h3>bcep files</h3>
<p>Byte-compilation exception patterns can be described in these files. Use it if you want py3compile to skip specific files. This is the only way to skip .py files in …/dist-packages/ directory (as <i>--exclude</i> passed to py3compile in postinst is not used in rtupdate scripts and thus this option cannot be used for non-private modules).</p>
<p><b>re|-3.6|/usr/lib/python3/dist-packages/jinja2|.*/async(foo|bar).py</b> will skip byte-compilation of <i>asyncfoo.py</i> and <i>asyncbar.py</i> in <i>/usr/lib/python3/dist-packages/jinja2/</i> directory for each interpreter that doesn't support <i>async</i> keyword (introduced in Python 3.6).</p>
<p>If you want to skip byte-compilation in a subdirectory for all interpreters, use: <b>dir|-4.0|/usr/lib/python3/dist-packages/foo/tests/</b>. VERSION_RANGE (<i>-4.0</i> in the example) is described in <i>README.PyDist</i> file.</p>
<p><i>debian/python3-foo.bcep</i> file from source package will be included in the binary package as <i>/usr/share/python3/bcep/python3-foo.bcep</i></p> <h3>overriding supported / default Python versions</h3>
<p>If you want to override system's list of supported Python versions or the default one (f.e. to build a package that includes symlinks for older version of Python or compile .py files only for given interpreter version), you can do that via <i>DEBPYTHON3_SUPPORTED</i> and/or <i>DEBPYTHON3_DEFAULT</i> env. variables.</p>
<p>Example: <b>3.2,3.3</b> limits the list of supported Python versions to Python 3.2 and Python 3.3.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>show help message and exit</dd> 
<dt><b>--no-guessing-deps</b></dt> 
<dd>disable guessing dependencies</dd> 
<dt><b>--no-dbg-cleaning</b></dt> 
<dd>do not remove any files from debug packages</dd> 
<dt><b>--no-ext-rename</b></dt> 
<dd>do not add magic tags nor multiarch tuples to extension file names</dd> 
<dt><b>--no-shebang-rewrite</b></dt> 
<dd>do not rewrite shebangs</dd> 
<dt><b>--skip-private</b></dt> 
<dd>don't check private directories</dd> 
<dt><b>-v<b>,</b><b> --verbose</b></b></dt> 
<dd>turn verbose mode on</dd> 
<dt><b>-i<b>,</b><b> --indep</b></b></dt> 
<dd>act on architecture independent packages</dd> 
<dt><b>-a<b>,</b><b> --arch</b></b></dt> 
<dd>act on architecture dependent packages</dd> 
<dt><b>-q<b>,</b><b> --quiet</b></b></dt> 
<dd>be quiet</dd> 
<dt><b>-p</b><i> PACKAGE,<b></b></i><b><b> --package</b><b>=</b></b><i><b>PACKAGE</b></i></dt> 
<dd>act on the package named PACKAGE</dd> 
<dt><b>-N</b><i> NO_PACKAGE,<b></b></i><b><b> --no-package</b><b>=</b></b><i><b>NO_PACKAGE</b></i></dt> 
<dd>do not act on the specified package</dd> 
<dt><b>--remaining-packages</b></dt> 
<dd>Do not act on the packages which have already been acted on by this command earlier in the same override.</dd> 
<dt><b>-V</b><i> VERSION_RANGE</i></dt> 
<dd>specify list of supported Python 3 versions. See <a href="/docs/linux/man/1-py3compile/">py3compile</a>(1) for examples</dd> 
<dt><b>-X</b><i> REGEXPR,<b></b></i><b><b> --exclude</b><b>=</b></b><i><b>REGEXPR</b></i></dt> 
<dd>exclude <i>.py</i> files that match given REGEXPR from byte-compilation, in a private dir. You may use this option multiple times to build up a list of things to exclude from byte-compilation. See also <i>bcep files</i>.</dd> 
<dt><b>--compile-all</b></dt> 
<dd>compile all files from given private directory in postinst/rtupdate not just the ones provided by the package (i.e. do not pass the --package parameter to py3compile/py3clean)</dd> 
<dt><b>--accept-upstream-versions</b></dt> 
<dd>accept upstream versions while translating Python dependencies into Debian ones</dd> 
<dt><b>--depends<b>=</b></b><i><b>DEPENDS</b></i></dt> 
<dd>translate given requirements into Debian dependencies and add them to ${python3:Depends}. Use it for missing items in <i>requires.txt</i> / <i>Requires-Dist</i>.</dd> 
<dt><b>--depends-section<b>=</b></b><i><b>SECTION</b></i></dt> 
<dd>translate requirements from given extra sections of <i>requres.txt</i> / <i>Requires-Dist</i> into Debian dependencies and add them to ${python3:Depends}. May be repeated for multiple sections.</dd> 
<dt><b>--recommends<b>=</b></b><i><b>RECOMMENDS</b></i></dt> 
<dd>translate given requirements into Debian dependencies and add them to ${python3:Recommends}</dd> 
<dt><b>--recommends-section<b>=</b></b><i><b>SECTION</b></i></dt> 
<dd>translate requirements from given extra sections of <i>requires.txt</i> / <i>Requires-Dist</i> into Debian dependencies and add them to ${python3:Recommends}. May be repeated for multiple sections.</dd> 
<dt><b>--suggests<b>=</b></b><i><b>SUGGESTS</b></i></dt> 
<dd>translate given requirements into Debian dependencies and add them to ${python3:Suggests}</dd> 
<dt><b>--suggests-section<b>=</b></b><i><b>SECTION</b></i></dt> 
<dd>translate requirements from given extra sections of <i>requires.txt</i> / <i>Requires-Dist</i> into Debian dependencies and add them to ${python3:Suggests}. May be repeated for multiple sections.</dd> 
<dt><b>--requires<b>=</b></b><i><b>FILENAME</b></i></dt> 
<dd>translate requirements from given file(s) into Debian dependencies and add them to ${python3:Depends}</dd> 
<dt><b>--shebang<b>=</b></b><i><b>COMMAND</b></i></dt> 
<dd>use given command as shebang in scripts</dd> 
<dt><b>--ignore-shebangs</b></dt> 
<dd>do not translate shebangs into Debian dependencies</dd>
</dl><h2>SEE ALSO</h2> <ul> <li>/usr/share/doc/python3/python-policy.txt.gz</li> <li>/usr/share/doc/dh-python/README.PyDist</li> <li><a href="/docs/linux/man/1-pybuild/">pybuild</a>(1)</li> <li><a href="/docs/linux/man/1-py3compile/">py3compile</a>(1), <a href="/docs/linux/man/1-py3clean/">py3clean</a>(1)</li> <li><a href="/docs/linux/man/1-pycompile/">pycompile</a>(1), <a href="/docs/linux/man/1-pyclean/">pyclean</a>(1)</li> <li>&lt;http://deb.li/dhp3&gt; - most recent version of this document</li>
</ul><h2>Author</h2>
<p>Piotr Ożarowski, 2012-2013</p>

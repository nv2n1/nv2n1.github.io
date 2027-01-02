---
title: "libsass(3)"
name: "libsass"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libsass/"
description: "libsass – libsass Documentation"
---

<p>libsass – libsass Documentation</p>
<p>This package provides a simple Python extension module <b>sass</b> which is binding LibSass &lt;https://github.com/sass/libsass&gt; (written in C/C++ by Hampton Catlin and Aaron Leung). It's very straightforward and there isn't any headache related to Python distribution/deployment. That means you can add just <b>libsass</b> into your <b>setup.py</b>'s <b>install_requires</b> list or <b>requirements.txt</b> file.</p>
<p>It currently supports CPython 3.7+ and PyPy 3!</p> <h2>FEATURES</h2> <ul> <li>You don't need any Ruby/Node.js stack at all, for development or deployment either.</li> <li>Fast. (LibSass &lt;https://github.com/sass/libsass&gt; is written in C++.)</li> <li>Simple API. See example code for details.</li> <li>Custom functions.</li> <li><b>@import</b> callbacks.</li> <li>Support both tabbed (Sass) and braces (SCSS) syntax.</li> <li>WSGI middleware for ease of development. It automatically compiles Sass/SCSS files for each request. See also <b>sassutils.wsgi</b> for details.</li> <li><b>setuptools</b>/<b>distutils</b> &lt;/usr/share/doc/python3-doc/html/library/distutils.html#module-distutils&gt; integration. You can build all Sass/SCSS files using <b>setup.py build_sass</b> command. See also <b>sassutils.distutils</b> for details.</li> <li>Works also on PyPy.</li> <li>Provides prebuilt wheel (<b>PEP 427</b> &lt;https://peps.python.org/pep-0427/&gt;) binaries for Windows and Mac.</li>
</ul><h2>INSTALL</h2>
<p>It's available on PyPI &lt;https://pypi.org/pypi/libsass/&gt;, so you can install it using <b>pip</b>:</p> 
<pre>$ pip install libsass
</pre>
<p><b>Note:</b></p> <p>libsass requires some features introduced by the recent C++ standard. You need a C++ compiler that support those features. See also libsass project's README &lt;https://github.com/sass/libsass#readme&gt; file.</p><h2>EXAMPLES</h2> <h3>Compile a String of Sass to CSS</h3>
<pre>&gt;&gt;&gt; import sass
&gt;&gt;&gt; sass.compile(string='a { b { color: blue; } }')
'a b {\n  color: blue; }\n'
</pre> <h3>Compile a Directory of Sass Files to CSS</h3>
<pre>&gt;&gt;&gt; import sass
&gt;&gt;&gt; import os
&gt;&gt;&gt; os.mkdir('css')
&gt;&gt;&gt; os.mkdir('sass')
&gt;&gt;&gt; scss = &quot;&quot;&quot;\
... $theme_color: #cc0000;
... body {
...     background-color: $theme_color;
... }
... &quot;&quot;&quot;
&gt;&gt;&gt; with open('sass/example.scss', 'w') as example_scss:
...      example_scss.write(scss)
...
&gt;&gt;&gt; sass.compile(dirname=('sass', 'css'), output_style='compressed')
&gt;&gt;&gt; with open('css/example.css') as example_css:
...     print(example_css.read())
...
body{background-color:#c00}
</pre> <h2>USER'S GUIDE</h2> <h3>Using with Flask</h3>
<p>This guide explains how to use libsass with the Flask &lt;http://flask.pocoo.org/&gt; web framework. <b>sassutils</b> package provides several tools that can be integrated into web applications written in Flask.</p> <h3>Contents</h3> <dl> 
<dt>•</dt> 
<dd>Using with Flask</dd>
</dl> <ul> <li>Directory layout</li> <li>Defining manifest</li> <li>Building Sass/SCSS for each request</li> <li>Building Sass/SCSS for each deployment</li>
</ul>
<h3>Directory layout</h3>
<p>Imagine the project contained in such directory layout:</p> <ul> <li><b>setup.py</b></li> <li><b>myapp/</b></li>
</ul> <ul> <li><b>__init__.py</b></li> <li><b>static/</b></li>
</ul> <ul> <li><b>sass/</b></li> <li><b>css/</b></li>
</ul>
<dl> 
<dt>•</dt> 
<dd><b>templates/</b></dd>
</dl>
<p>Sass/SCSS files will go inside <b>myapp/static/sass/</b> directory. Compiled CSS files will go inside <b>myapp/static/css/</b> directory. CSS files can be regenerated, so add <b>myapp/static/css/</b> into your ignore list like <b>.gitignore</b> or <b>.hgignore</b>.</p> <h3>Defining manifest</h3>
<p>The <b>sassutils</b> defines a concept named <i>manifest</i>. Manifest is the build settings of Sass/SCSS. It specifies some paths related to building Sass/SCSS:</p> <ul> <li>The path of the directory which contains Sass/SCSS source files.</li> <li>The path of the directory which the compiled CSS files will go.</li> <li>The path, exposed to HTTP (through WSGI), of the directory that will contain the compiled CSS files.</li>
</ul><p>Every package may have its own manifest. Paths have to be relative to the path of the package.</p>
<p>For example, in the above project, the package name is <b>myapp</b>. The path of the package is <b>myapp/</b>. The path of the Sass/SCSS directory is <b>static/sass/</b> (relative to the package directory). The path of the CSS directory is <b>static/css/</b>. The exposed path is <b>/static/css</b>.</p>
<p>These settings can be represented as the following manifests:</p> 
<pre>{
    'myapp': ('static/sass', 'static/css', '/static/css')
}
</pre>
<p>As you can see the above, the set of manifests are represented in dictionary, in which the keys are packages names and the values are tuples of paths.</p> <h3>Building Sass/SCSS for each request</h3>
<p><b>See also:</b></p> <dl> 
<dt><b>Flask --- Hooking in WSGI Middlewares &lt;http://flask.pocoo.org/docs/quickstart/#hooking-in-wsgi-middlewares&gt;</b></dt> 
<dd>The section which explains how to integrate WSGI middlewares to Flask.</dd> 
<dt><b>Flask --- flask:app-dispatch</b></dt> 
<dd>The documentation which explains how Flask dispatches each request internally.</dd>
</dl>
<p>In development, manually building Sass/SCSS files for each change is a tedious task. <b>SassMiddleware</b> makes the web application build Sass/SCSS files for each request automatically. It's a WSGI middleware, so it can be plugged into the web app written in Flask.</p>
<p><b>SassMiddleware</b> takes two required parameters:</p> <ul> <li>The WSGI-compliant callable object.</li> <li>The set of manifests represented as a dictionary.</li>
</ul><p>So:</p> 
<pre>from flask import Flask
from sassutils.wsgi import SassMiddleware
app = Flask(__name__)
app.wsgi_app = SassMiddleware(app.wsgi_app, {
    'myapp': ('static/sass', 'static/css', '/static/css')
})
</pre>
<p>And then, if you want to link a compiled CSS file, use the <b>url_for()</b> &lt;/usr/share/doc/python-flask-doc/html/api.html#flask.url_for&gt; function:</p> 
<pre>&lt;link href=&quot;{{ url_for('static', filename='css/style.scss.css') }}&quot;
      rel=&quot;stylesheet&quot; type=&quot;text/css&quot;&gt;
</pre>
<p><b>Note:</b></p> <p>The linked filename is <b>style.scss.css</b>, not just <b>style.scss</b>. All compiled filenames have trailing <b>.css</b> suffix.</p><h3>Building Sass/SCSS for each deployment</h3>
<p><b>Note:</b></p> <p>This section assumes that you use setuptools &lt;https://pypi.org/pypi/setuptools/&gt; for deployment.</p><p><b>See also:</b></p> <dl> 
<dt><b>Flask --- flask:distribute-deployment</b></dt> 
<dd>How to deploy Flask application using setuptools &lt;https://pypi.org/pypi/setuptools/&gt;.</dd>
</dl>
<p>If libsass is installed in the <b>site-packages</b> (for example, your virtualenv), the <b>setup.py</b> script also gets a new command provided by libsass: <b>build_sass</b>. The command is aware of the <b>sass_manifests</b> option of <b>setup.py</b> and builds all Sass/SCSS sources according to the manifests.</p>
<p>Add these arguments to <b>setup.py</b> script:</p> 
<pre>setup(
    # ...,
    setup_requires=['libsass &gt;= 0.6.0'],
    sass_manifests={
        'myapp': ('static/sass', 'static/css', '/static/css')
    }
)
</pre>
<p>The <b>setup_requires</b> option makes sure that libsass is installed in <b>site-packages</b> (for example, your virtualenv) before the <b>setup.py</b> script. That means if you run the <b>setup.py</b> script and libsass isn't installed in advance, it will automatically install libsass first.</p>
<p>The <b>sass_manifests</b> specifies the manifests for libsass.</p>
<p>Now <b>setup.py build_sass</b> will compile all Sass/SCSS files in the specified path and generates compiled CSS files inside the specified path (according to the manifests).</p>
<p>If you use it with <b>sdist</b> or <b>bdist</b> commands, the packed archive will also contain the compiled CSS files!</p> 
<pre>$ python setup.py build_sass sdist
</pre>
<p>You can add aliases to make these commands always run the <b>build_sass</b> command first. Make <b>setup.cfg</b> config:</p> 
<pre>[aliases]
sdist = build_sass sdist
bdist = build_sass bdist
</pre>
<p>Now it automatically builds Sass/SCSS sources and include the compiled CSS files to the package archive when you run <b>setup.py sdist</b>.</p> <h3>Changelog</h3> <h3>Version 0.23.0</h3>
<p>Released on January 6, 2024.</p> <dl> 
<dt>•</dt> 
<dd>Follow up the libsass upstream: 3.6.6 --- See the release notes of LibSass 3.6.6 &lt;https://github.com/sass/libsass/releases/tag/3.6.6&gt;. [452 &lt;https://github.com/sass/libsass-python/issues/452&gt; by Anthony Sottile]</dd>
</dl><h3>Version 0.22.0</h3>
<p>Released on November 12, 2022.</p> <ul> <li>Remove python 2.x support [373 &lt;https://github.com/sass/libsass-python/issues/373&gt; by anthony sottile].</li> <li>Remove deprecated <b>sassc</b> cli [379 &lt;https://github.com/sass/libsass-python/issues/379&gt; by anthony sottile].</li>
</ul><h3>Version 0.21.0</h3>
<p>Released on May 20, 2021.</p> <ul> <li>Fix build on OpenBSD. [310 &lt;https://github.com/sass/libsass-python/issues/310&gt; by Denis Fondras].</li> <li>Produce abi3 wheels on windows. [322 &lt;https://github.com/sass/libsass-python/issues/322&gt; by Anthony Sottile]</li> <li>Make the manpage build reproducible. [319 &lt;https://github.com/sass/libsass-python/issues/319&gt; by Chris Lamb]</li> <li>Follow up the libsass upstream: 3.6.5 --- See the release notes of LibSass 3.6.5 &lt;https://github.com/sass/libsass/releases/tag/3.6.5&gt;. [344 &lt;https://github.com/sass/libsass-python/issues/344&gt; by Anthony Sottile]</li>
</ul><h3>Version 0.20.1</h3>
<p>Released on August 27, 2020.</p> <dl> 
<dt>•</dt> 
<dd>(no changes, re-releasing to test build automation)</dd>
</dl><h3>Version 0.20.0</h3>
<p>Released on May 1, 2020.</p> <ul> <li>Produce abi3 wheels on macos / linux [307 &lt;https://github.com/sass/libsass-python/issues/307&gt; by Anthony Sottile]</li> <li>Follow up the libsass upstream: 3.6.4 --- See the release notes of LibSass 3.6.4 &lt;https://github.com/sass/libsass/releases/tag/3.6.4&gt;. [313 &lt;https://github.com/sass/libsass-python/issues/313&gt; by Anthony Sottile]</li>
</ul><h3>Version 0.19.4</h3>
<p>Released on November 3, 2019.</p> <dl> 
<dt>•</dt> 
<dd>Follow up the libsass upstream: 3.6.3 --- See the release notes of LibSass 3.6.3 &lt;https://github.com/sass/libsass/releases/tag/3.6.3&gt;. [304 &lt;https://github.com/sass/libsass-python/issues/304&gt; by Anthony Sottile]</dd>
</dl><h3>Version 0.19.3</h3>
<p>Released on October 5, 2019.</p> <dl> 
<dt>•</dt> 
<dd>Follow up the libsass upstream: 3.6.2 --- See the release notes of LibSass 3.6.2 &lt;https://github.com/sass/libsass/releases/tag/3.6.2&gt;. [302 &lt;https://github.com/sass/libsass-python/issues/302&gt; by Anthony Sottile]</dd>
</dl><h3>Version 0.19.2</h3>
<p>Released on June 16, 2019.</p> <dl> 
<dt>•</dt> 
<dd>Follow up the libsass upstream: 3.6.1 --- See the release notes of LibSass 3.6.1 &lt;https://github.com/sass/libsass/releases/tag/3.6.1&gt;. [298 &lt;https://github.com/sass/libsass-python/issues/298&gt; by Anthony Sottile]</dd>
</dl><h3>Version 0.19.1</h3>
<p>Released on May 18, 2019.</p> <dl> 
<dt>•</dt> 
<dd>Re-release of 0.19.0 with windows python2.7 wheels [297 &lt;https://github.com/sass/libsass-python/issues/297&gt; by Anthony Sottile]</dd>
</dl><h3>Version 0.19.0</h3>
<p>Released on May 18, 2019.</p> <dl> 
<dt>•</dt> 
<dd>Follow up the libsass upstream: 3.6.0 --- See the release notes of LibSass 3.6.0 &lt;https://github.com/sass/libsass/releases/tag/3.6.0&gt;. [295 &lt;https://github.com/sass/libsass-python/issues/295&gt; by Anthony Sottile]</dd>
</dl><h3>Version 0.18.0</h3>
<p>Release on March 13, 2019</p> <dl> 
<dt>•</dt> 
<dd>Add support for previous import path to importer callbacks [287 &lt;https://github.com/sass/libsass-python/issues/287&gt; 291 &lt;https://github.com/sass/libsass-python/issues/291&gt; by Frankie Dintino]</dd>
</dl><h3>Version 0.17.0</h3>
<p>Release on January 03, 2019</p> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>Add several new cli options [279 &lt;https://github.com/sass/libsass-python/issues/279&gt; 268 &lt;https://github.com/sass/libsass-python/issues/268&gt; by Frankie Dintino]</b></dt> 

</dl> <ul> <li><b>--sourcemap-file</b>: output file for source map</li> <li><b>--sourcemap-contents</b>: embed <b>sourcesContent</b> in source map</li> <li><b>--sourcemap-embed</b>: embed <b>sourceMappingURL</b> as data uri</li> <li><b>--omit-sourcemap-url</b>: omit source map url comment from output</li> <li><b>--sourcemap-root</b>: base path, emitted as <b>sourceRoot</b> in source map</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Fix <b>.sass</b> in <b>WsgiMiddleware</b> (again) [280 &lt;https://github.com/sass/libsass-python/issues/280&gt; by Anthony Sottile]</dd>
</dl><h3>Version 0.16.1</h3>
<p>Released on November 25, 2018.</p> <ul> <li>Fix compilation on macos mojave [276 &lt;https://github.com/sass/libsass-python/issues/276&gt; 277 &lt;https://github.com/sass/libsass-python/issues/277&gt; by Anthony Sottile]</li> <li>Fix <b>.sass</b> in <b>WsgiMiddleware</b> for <b>strip_extension=True</b> [278 &lt;https://github.com/sass/libsass-python/issues/278&gt; by Anthony Sottile]</li>
</ul><h3>Version 0.16.0</h3>
<p>Released on November 13, 2018.</p> <ul> <li>Use <b>-lc++</b> link flag when compiling with <b>clang</b> [270 &lt;https://github.com/sass/libsass-python/issues/270&gt; by Christian Thieme 271 &lt;https://github.com/sass/libsass-python/issues/271&gt; by Anthony Sottile]</li> <li>Honor <b>strip_extension</b> in <b>SassMiddleware</b> [274 &lt;https://github.com/sass/libsass-python/issues/274&gt; by Anthony Sottile]</li> <li>Follow up the libsass upstream: 3.5.5 --- See the release notes of LibSass 3.5.5 &lt;https://github.com/sass/libsass/releases/tag/3.5.5&gt;. [275 &lt;https://github.com/sass/libsass-python/issues/275&gt; by Anthony Sottile]</li>
</ul><h3>Version 0.15.1</h3>
<p>Released on September 24, 2018.</p> <dl> 
<dt>•</dt> 
<dd>Fix <b>setup.py sdist</b> (regressed in 0.15.0) [267 &lt;https://github.com/sass/libsass-python/issues/267&gt; by Anthony Sottile]</dd>
</dl><h3>Version 0.15.0</h3>
<p>Released on September 16, 2018.</p> <ul> <li>Fix invalid escape sequences [249 &lt;https://github.com/sass/libsass-python/issues/249&gt; by Anthony Sottile]</li> <li>Add code of conduct [251 &lt;https://github.com/sass/libsass-python/issues/251&gt; by Nick Schonning]</li> <li>Add support for python3.7 and remove testing for python3.4 [254 &lt;https://github.com/sass/libsass-python/issues/254&gt; by Anthony Sottile]</li> <li>Add <b>strip_extension</b> option for wsgi / distutils builder [55 &lt;https://github.com/sass/libsass-python/issues/55&gt; 258 &lt;https://github.com/sass/libsass-python/issues/258&gt; by Anthony Sottile 260 &lt;https://github.com/sass/libsass-python/issues/260&gt; by Morten Brekkevold]</li> <li>Deprecate <b>sassc</b> (replaced by <b>pysassc</b>). [262 &lt;https://github.com/sass/libsass-python/issues/262&gt; by Anthony Sottile]</li> <li>Import abc classes from <b>collections.abc</b> to remove <b>DeprecationWarning</b> [264 &lt;https://github.com/sass/libsass-python/issues/264&gt; by Gary van der Merwe 265 &lt;https://github.com/sass/libsass-python/issues/265&gt; by Anthony Sottile]</li>
</ul><h3>Version 0.14.5</h3>
<p>Released on April 25, 2018.</p> <dl> 
<dt>•</dt> 
<dd>Follow up the libsass upstream: 3.5.4 --- See the release notes of LibSass 3.5.4 &lt;https://github.com/sass/libsass/releases/tag/3.5.4&gt;. [247 &lt;https://github.com/sass/libsass-python/issues/247&gt; by Anthony Sottile]</dd>
</dl><h3>Version 0.14.4</h3>
<p>Released on April 24, 2018.</p> <dl> 
<dt>•</dt> 
<dd>Add ability to specify imports for custom extensions. This provides a way to enable imports of <b>.css</b> files (which was removed in 3.5.3). Specify <b>--import-extensions .css</b> to restore the previous behavior. [246 &lt;https://github.com/sass/libsass-python/issues/246&gt; by Samuel Colvin]</dd>
</dl><h3>Version 0.14.3</h3>
<p>Released on April 23, 2018.</p> <dl> 
<dt>•</dt> 
<dd>Follow up the libsass upstream: 3.5.3 --- See the release notes of LibSass 3.5.3 &lt;https://github.com/sass/libsass/releases/tag/3.5.3&gt;. [244 &lt;https://github.com/sass/libsass-python/issues/244&gt; by Anthony Sottile]</dd>
</dl><h3>Version 0.14.2</h3>
<p>Released on March 16, 2018.</p> <dl> 
<dt>•</dt> 
<dd>Follow up the libsass upstream: 3.5.2 --- See the release notes of LibSass 3.5.2 &lt;https://github.com/sass/libsass/releases/tag/3.5.2&gt;. [243 &lt;https://github.com/sass/libsass-python/issues/243&gt; by Anthony Sottile]</dd>
</dl><h3>Version 0.14.1</h3>
<p>Released on March 12, 2018.</p> <dl> 
<dt>•</dt> 
<dd>Follow up the libsass upstream: 3.5.1 --- See the release notes of LibSass 3.5.1 &lt;https://github.com/sass/libsass/releases/tag/3.5.1&gt;. [242 &lt;https://github.com/sass/libsass-python/issues/242&gt; by Anthony Sottile]</dd>
</dl><h3>Version 0.14.0</h3>
<p>Released on March 6, 2018.</p> <ul> <li>Follow up the libsass upstream: 3.5.0 --- See the release notes of LibSass 3.5.0 &lt;https://github.com/sass/libsass/releases/tag/3.5.0&gt;. [241 &lt;https://github.com/sass/libsass-python/issues/241&gt; by Anthony Sottile]</li> <li><b>SassList</b> type gained an additional option <b>bracketed=False</b> to match the upstream changes to the <b>sass_list</b> type. [184 &lt;https://github.com/sass/libsass-python/issues/184&gt; by Anthony Sottile]</li>
</ul><h3>Version 0.13.7</h3>
<p>Released on February 5, 2018.</p> <dl> 
<dt>•</dt> 
<dd>Follow up the libsass upstream: 3.4.9 --- See the release notes of LibSass 3.4.9 &lt;https://github.com/sass/libsass/releases/tag/3.4.9&gt;. [232 &lt;https://github.com/sass/libsass-python/issues/232&gt; by Anthony Sottile]</dd>
</dl><h3>Version 0.13.6</h3>
<p>Released on January 19, 2018.</p> <dl> 
<dt>•</dt> 
<dd>libsass-python has moved to the sass organization!</dd>
</dl><h3>Version 0.13.5</h3>
<p>Released on January 11, 2018.</p> <dl> 
<dt>•</dt> 
<dd>Follow up the libsass upstream: 3.4.8 --- See the release notes of LibSass 3.4.8 &lt;https://github.com/sass/libsass/releases/tag/3.4.8&gt;. [228 &lt;https://github.com/sass/libsass-python/issues/228&gt; by Anthony Sottile]</dd>
</dl><h3>Version 0.13.4</h3>
<p>Released on November 14, 2017.</p> <dl> 
<dt>•</dt> 
<dd>Follow up the libsass upstream: 3.4.7 --- See the release notes of LibSass 3.4.7 &lt;https://github.com/sass/libsass/releases/tag/3.4.7&gt;. [226 &lt;https://github.com/sass/libsass-python/issues/226&gt; by Anthony Sottile]</dd>
</dl><h3>Version 0.13.3</h3>
<p>Released on October 11, 2017.</p> <ul> <li>Sort input files for determinism [212 &lt;https://github.com/sass/libsass-python/issues/212&gt; by Bernhard M. Wiedemann]</li> <li>Include LICENSE file in distributions [216 &lt;https://github.com/sass/libsass-python/issues/216&gt; by Dougal J. Sutherland]</li> <li>Add a <b>pysassc</b> entry to replace <b>sassc</b> [218 &lt;https://github.com/sass/libsass-python/issues/218&gt; by Anthony Sottile]</li> <li>Enable building with dynamic linking [219 &lt;https://github.com/sass/libsass-python/issues/219&gt; by Marcel Plch]</li> <li>Follow up the libsass upstream: 3.4.6 --- See the release notes of LibSass 3.4.6 &lt;https://github.com/sass/libsass/releases/tag/3.4.6&gt;. [221 &lt;https://github.com/sass/libsass-python/issues/221&gt; by Anthony Sottile]</li>
</ul><h3>Version 0.13.2</h3>
<p>Released on June 14, 2017.</p> <dl> 
<dt>•</dt> 
<dd>Always add cwd to import paths [208 &lt;https://github.com/sass/libsass-python/issues/208&gt; by Anthony Sottile]</dd>
</dl><h3>Version 0.13.1</h3>
<p>Released on June 8, 2017.</p> <dl> 
<dt>•</dt> 
<dd>Follow up the libsass upstream: 3.4.5 --- See the release notes of LibSass 3.4.5 &lt;https://github.com/sass/libsass/releases/tag/3.4.5&gt;. [207 &lt;https://github.com/sass/libsass-python/issues/207&gt; by Anthony Sottile]</dd>
</dl><h3>Version 0.13.0</h3>
<p>Released on June 7, 2017.</p> <ul> <li>Use <b>getfullargspec</b> when available in python 3. [188 &lt;https://github.com/sass/libsass-python/issues/188&gt; by Thom Wiggers]</li> <li>Use <b>sass_copy_c_string</b> instead of <b>strdup</b> for portability [196 &lt;https://github.com/sass/libsass-python/issues/196&gt; by Anthony Sottile]</li> <li>Use <b>-std=gnu++0x</b> to fix installation under cygwin [195 &lt;https://github.com/sass/libsass-python/issues/195&gt; 197 &lt;https://github.com/sass/libsass-python/issues/197&gt; by Anthony Sottile]</li> <li>Correct source map url [201 &lt;https://github.com/sass/libsass-python/issues/201&gt; 202 &lt;https://github.com/sass/libsass-python/issues/202&gt; by Anthony Sottile]</li> <li>Remove <b>--watch</b> [203 &lt;https://github.com/sass/libsass-python/issues/203&gt; by Anthony Sottile]</li> <li>Follow up the libsass upstream: 3.4.4 --- See the release notes of LibSass 3.4.4 &lt;https://github.com/sass/libsass/releases/tag/3.4.4&gt;. [205 &lt;https://github.com/sass/libsass-python/issues/205&gt; by Anthony Sottile]</li>
</ul><h3>Version 0.12.3</h3>
<p>Released on January 7, 2017.</p> <dl> 
<dt>•</dt> 
<dd>Follow up the libsass upstream: 3.4.3 --- See the release notes of LibSass 3.4.3 &lt;https://github.com/sass/libsass/releases/tag/3.4.3&gt;. [178 &lt;https://github.com/sass/libsass-python/issues/178&gt; by Anthony Sottile]</dd>
</dl><h3>Version 0.12.2</h3>
<p>Released on January 5, 2017.</p> <dl> 
<dt>•</dt> 
<dd>Follow up the libsass upstream: 3.4.2 --- See the release notes of LibSass 3.4.2 &lt;https://github.com/sass/libsass/releases/tag/3.4.2&gt;. [176 &lt;https://github.com/sass/libsass-python/issues/176&gt; by Anthony Sottile]</dd>
</dl><h3>Version 0.12.1</h3>
<p>Released on December 20, 2016.</p> <dl> 
<dt>•</dt> 
<dd>Follow up the libsass upstream: 3.4.1 --- See the release notes of LibSass 3.4.1 &lt;https://github.com/sass/libsass/releases/tag/3.4.1&gt;. [175 &lt;https://github.com/sass/libsass-python/issues/175&gt; by Anthony Sottile]</dd>
</dl><h3>Version 0.12.0</h3>
<p>Released on December 10, 2016.</p> <dl> 
<dt>•</dt> 
<dd>Follow up the libsass upstream: 3.4.0 --- See the release notes of LibSass 3.4.0 &lt;https://github.com/sass/libsass/releases/tag/3.4.0&gt;. [173 &lt;https://github.com/sass/libsass-python/issues/173&gt; by Anthony Sottile]</dd>
</dl><h3>Version 0.11.2</h3>
<p>Released on October 24, 2016.</p> <ul> <li>Drop support for python2.6 [158 &lt;https://github.com/sass/libsass-python/issues/158&gt; by Anthony Sottile]</li> <li>Deprecate <b>--watch</b> [156 &lt;https://github.com/sass/libsass-python/issues/156&gt; by Anthony Sottile]</li> <li>Preserve line endings [160 &lt;https://github.com/sass/libsass-python/issues/160&gt; by Anthony Sottile]</li> <li>Follow up the libsass upstream: 3.3.6 --- See the release notes of LibSass 3.3.6 &lt;https://github.com/sass/libsass/releases/tag/3.3.6&gt;. [167 &lt;https://github.com/sass/libsass-python/issues/167&gt; by Anthony Sottile]</li>
</ul><h3>Version 0.11.1</h3>
<p>Released on April 22, 2016.</p> <dl> 
<dt>•</dt> 
<dd>Follow up the libsass upstream: 3.3.5 --- See the release notes of LibSass 3.3.5 &lt;https://github.com/sass/libsass/releases/tag/3.3.5&gt;. [148 &lt;https://github.com/sass/libsass-python/issues/148&gt; by Anthony Sottile]</dd>
</dl><h3>Version 0.11.0</h3>
<p>Released on March 23, 2016.</p> <ul> <li>Follow up the libsass upstream: 3.3.4 --- See the release notes of LibSass 3.3.4 &lt;https://github.com/sass/libsass/releases/tag/3.3.4&gt;. [144 &lt;https://github.com/sass/libsass-python/issues/144&gt; by Anthony Sottile]</li> <li>Expose libsass version in <b>sassc --version</b> and <b>sass.libsass_version</b> [142 &lt;https://github.com/sass/libsass-python/issues/142&gt; 141 &lt;https://github.com/sass/libsass-python/issues/141&gt; 140 &lt;https://github.com/sass/libsass-python/issues/140&gt; by Anthony Sottile]</li> <li>Fix warning about unused enum on switch [127 &lt;https://github.com/sass/libsass-python/issues/127&gt; 131 &lt;https://github.com/sass/libsass-python/issues/131&gt; by Anthony Sottile]</li> <li>Sourcemaps no longer imply source comments [124 &lt;https://github.com/sass/libsass-python/issues/124&gt; 130 &lt;https://github.com/sass/libsass-python/issues/130&gt; by Tim Tisdall]</li> <li>Add <b>--source-comments</b> option to <b>sassc</b> [124 &lt;https://github.com/sass/libsass-python/issues/124&gt; 130 &lt;https://github.com/sass/libsass-python/issues/130&gt; by Anthony Sottile]</li> <li>Improve formatting of <b>CompileError</b> under python3 [123 &lt;https://github.com/sass/libsass-python/issues/123&gt; by Anthony Sottile]</li> <li>Raise when compiling a directory which does not exist [116 &lt;https://github.com/sass/libsass-python/issues/116&gt; 119 &lt;https://github.com/sass/libsass-python/issues/119&gt; by Anthony Sottile]</li>
</ul><h3>Version 0.10.1</h3>
<p>Released on January 29, 2016.</p> <ul> <li>Follow up the libsass upstream: 3.3.3 --- See the release notes of LibSass 3.3.3 &lt;https://github.com/sass/libsass/releases/tag/3.3.3&gt;. [by Anthony Sottile]</li> <li>Allow -t for style like sassc [98 &lt;https://github.com/sass/libsass-python/issues/98&gt; by Anthony Sottile]</li>
</ul><h3>Version 0.10.0</h3>
<p>Released on December 15, 2015.</p> <ul> <li>Support custom import callbacks [81 &lt;https://github.com/sass/libsass-python/issues/81&gt; by Alice Zoë Bevan–McGregor, Anthony Sottile]</li> <li>Disallow arbitrary kwargs in compile() [109 &lt;https://github.com/sass/libsass-python/issues/109&gt; by Anthony Sottile]</li>
</ul><h3>Version 0.9.3</h3>
<p>Released on December 03, 2015.</p> <ul> <li>Support &quot;indented&quot; Sass compilation [41 &lt;https://github.com/sass/libsass-python/issues/41&gt; by Alice Zoë Bevan–McGregor]</li> <li>Fix wheels on windows [28 &lt;https://github.com/sass/libsass-python/issues/28&gt; 49 &lt;https://github.com/sass/libsass-python/issues/49&gt; by Anthony Sottile]</li>
</ul><h3>Version 0.9.2</h3>
<p>Released on November 12, 2015.</p> <ul> <li>Follow up the libsass upstream: 3.3.2 --- See the release notes of LibSass 3.3.2 &lt;https://github.com/sass/libsass/releases/tag/3.3.2&gt;. [by Anthony Sottile]</li> <li>Require VS 2015 to build on windows [99 &lt;https://github.com/sass/libsass-python/issues/99&gt; by Anthony Sottile]</li>
</ul><h3>Version 0.9.1</h3>
<p>Released on October 29, 2015.</p> <dl> 
<dt>•</dt> 
<dd>Follow up the libsass upstream: 3.3.1 --- See the release notes of LibSass 3.3.1 &lt;https://github.com/sass/libsass/releases/tag/3.3.1&gt;. [by Anthony Sottile]</dd>
</dl><h3>Version 0.9.0</h3>
<p>Released on October 28, 2015.</p> <ul> <li>Fix a bug with writing UTF-8 to a file [72 &lt;https://github.com/sass/libsass-python/issues/72&gt; by Caleb Ely]</li> <li>Fix a segmentation fault on ^C [87 &lt;https://github.com/sass/libsass-python/issues/87&gt; by Anthony Sottile]</li> <li>Follow up the libsass upstream: 3.3.0 --- See the release notes of LibSass 3.3.0 &lt;https://github.com/sass/libsass/releases/tag/3.3.0&gt;. [96 &lt;https://github.com/sass/libsass-python/issues/96&gt; by Anthony Sottile]</li>
</ul><h3>Version 0.8.3</h3>
<p>Released on August 2, 2015.</p> <ul> <li>Follow up the libsass upstream: 3.2.5 --- See the release notes of LibSass 3.2.5 &lt;https://github.com/sass/libsass/releases/tag/3.2.5&gt;. [79 &lt;https://github.com/sass/libsass-python/issues/79&gt;, 80 &lt;https://github.com/sass/libsass-python/issues/80&gt; by Anthony Sottile]</li> <li>Fixed a bug that <b>*.sass</b> files were ignored. [78 &lt;https://github.com/sass/libsass-python/issues/78&gt; by Guilhem MAS-PAITRAULT]</li>
</ul><h3>Version 0.8.2</h3>
<p>Released on May 19, 2015.</p> <ul> <li>Follow up the libsass upstream: 3.2.4 --- See the release notes of LibSass 3.2.3 &lt;https://github.com/sass/libsass/releases/tag/3.2.3&gt;, and 3.2.4 &lt;https://github.com/sass/libsass/releases/tag/3.2.4&gt;. [69 &lt;https://github.com/sass/libsass-python/issues/69&gt; by Anthony Sottile]</li> <li>The default value of <b>SassMiddleware</b>'s <b>error_status</b> parameter was changed from <b>'500 Internal Server Error'</b> to <b>'200 OK'</b> so that Mozilla Firefox can render the error message well. [67 &lt;https://github.com/sass/libsass-python/issues/67&gt;, 68 &lt;https://github.com/sass/libsass-python/issues/68&gt;, 70 &lt;https://github.com/sass/libsass-python/issues/70&gt; by zxv]</li>
</ul><h3>Version 0.8.1</h3>
<p>Released on May 14, 2015.</p> <ul> <li>Fixed a bug that there was no <b>'expanded'</b> in <b>sass.OUTPUT_STYLES</b> but <b>'expected'</b> instead which is a typo. [66 &lt;https://github.com/sass/libsass-python/issues/66&gt; by Triangle717]</li> <li>Fixed broken FreeBSD build. [65 &lt;https://github.com/sass/libsass-python/issues/65&gt; by Toshiharu Moriyama]</li>
</ul><h3>Version 0.8.0</h3>
<p>Released on May 3, 2015.</p> <dl> 
<dt>•</dt> 
<dd>Follow up the libsass upstream: 3.2.2 --- See the release notes of LibSass 3.2.0 &lt;https://github.com/sass/libsass/releases/tag/3.2.0&gt;, 3.2.1 &lt;https://github.com/sass/libsass/releases/tag/3.2.1&gt;, and 3.2.2 &lt;https://github.com/sass/libsass/releases/tag/3.2.2&gt;. [61 &lt;https://github.com/sass/libsass-python/issues/61&gt;, 52 &lt;https://github.com/sass/libsass-python/issues/52&gt;, 56 &lt;https://github.com/sass/libsass-python/issues/56&gt;, 58 &lt;https://github.com/sass/libsass-python/issues/58&gt;, 62 &lt;https://github.com/sass/libsass-python/issues/62&gt;, 64 &lt;https://github.com/sass/libsass-python/issues/64&gt; by Anthony Sottile]</dd>
</dl> <ul> <li>Compact and expanded output styles [37 &lt;https://github.com/sass/libsass-python/issues/37&gt;]</li> <li>Strings and interpolation closer to Ruby Sass</li> <li>The correctness of the generated sourcemap files</li> <li>Directive buddling</li> <li>Full support for the <b>@at-root</b> directive</li> <li>Full support for <b>!global</b> variable scoping</li>
</ul>
<ul> <li>Now underscored files are ignored when compiling a directory. [57 &lt;https://github.com/sass/libsass-python/issues/57&gt; by Anthony Sottile]</li> <li>Fixed broken FreeBSD build. [34 &lt;https://github.com/sass/libsass-python/issues/34&gt;, 60 &lt;https://github.com/sass/libsass-python/issues/60&gt; by Ilya Baryshev]</li> <li><b>SassMiddleware</b> became to log syntax errors if exist during compilation to <b>sassutils.wsgi.SassMiddleware</b> logger with level <b>ERROR</b>. [42 &lt;https://github.com/sass/libsass-python/issues/42&gt;]</li>
</ul><h3>Version 0.7.0</h3>
<p>Released on March 6, 2015.</p>
<p>Anthony Sottile contributed to the most of this release. Huge thanks to him!</p> <dl> 
<dt>•</dt> 
<dd>Follow up the libsass upstream: 3.1.0 --- See the release note &lt;https://github.com/sass/libsass/releases/tag/3.1.0&gt; of LibSass. [38 &lt;https://github.com/sass/libsass-python/issues/38&gt;, 43 &lt;https://github.com/sass/libsass-python/issues/43&gt; by Anthony Sottile]</dd>
</dl> <ul> <li>Custom functions and imports</li> <li>Decrementing in <b>@for</b> loops</li> <li><b>@debug</b> and <b>@error</b></li> <li><b>not</b> operator</li> <li><b>nth()</b> for maps</li> <li><b>inspect()</b></li> <li><b>feature-exists()</b></li> <li><b>unique-id()</b></li> <li><b>random()</b></li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Added custom functions support. [13 &lt;https://github.com/sass/libsass-python/issues/13&gt;, 44 &lt;https://github.com/sass/libsass-python/issues/44&gt; by Anthony Sottile]</dd>
</dl> <ul> <li>Added <b>sass.SassFunction</b> class.</li> <li>Added <b>custom_functions</b> parameter to <b>sass.compile()</b> function.</li> <li>Added data types for custom functions:</li>
</ul> <ul> <li><b>sass.SassNumber</b></li> <li><b>sass.SassColor</b></li> <li><b>sass.SassList</b></li> <li><b>sass.SassMap</b></li> <li><b>sass.SassError</b></li> <li><b>sass.SassWarning</b></li>
</ul>
<ul> <li>Added <b>precision</b> parameter to <b>sass.compile()</b> function. [39 &lt;https://github.com/sass/libsass-python/issues/39&gt; by Andrea Stagi]</li> <li><b>sassc</b> has a new <b>-p</b>/<b>--precision</b> option. [39 &lt;https://github.com/sass/libsass-python/issues/39&gt; by Andrea Stagi]</li>
</ul><h3>Version 0.6.2</h3>
<p>Released on November 25, 2014.</p>
<p>Although 0.6.0--0.6.1 have needed GCC (G++) 4.8+, LLVM Clang 3.3+, now it became back to only need GCC (G++) 4.6+, LLVM Clang 2.9+, or Visual Studio 2013 Update 4+.</p> <ul> <li>Follow up the libsass upstream: 3.0.2 --- See the release note &lt;https://github.com/sass/libsass/releases/tag/3.0.2&gt; of libsass. [33 &lt;https://github.com/sass/libsass-python/issues/33&gt; by Rodolphe Pelloux-Prayer]</li> <li>Fixed a bug that <b>sassc --watch</b> crashed when a file is not compilable on the first try. [32 &lt;https://github.com/sass/libsass-python/issues/32&gt; by Alan Justino da Silva]</li> <li>Fixed broken build on Windows.</li>
</ul><h3>Version 0.6.1</h3>
<p>Released on November 6, 2014.</p> <ul> <li>Follow up the libsass upstream: 3.0.1 --- See the release note &lt;https://github.com/sass/libsass/releases/tag/3.0.1&gt; of LibSass.</li> <li>Fixed a bug that <b>SassMiddleware</b> never closes the socket on some WSGI servers e.g. <b>eventlet.wsgi</b>.</li>
</ul><h3>Version 0.6.0</h3>
<p>Released on October 27, 2014.</p>
<p>Note that since libsass-python 0.6.0 (and libsass 3.0) it requires C++11 to compile. Although 0.6.2 became back to only need GCC (G++) 4.6+, LLVM Clang 2.9+, from 0.6.0 to 0.6.1 you need GCC (G++) 4.8+, LLVM Clang 3.3+, or Visual Studio 2013 Update 4+.</p> <dl> 
<dt>•</dt> 
<dd>Follow up the libsass upstream: 3.0 --- See the release note &lt;https://github.com/sass/libsass/releases/tag/3.0&gt; of LibSass.</dd>
</dl> <ul> <li>Decent extends support</li> <li>Basic Sass Maps Support</li> <li>Better UTF-8 Support</li> <li><b>call()</b> function</li> <li>Better Windows Support</li> <li>Spec Enhancements</li>
</ul>
<ul> <li>Added missing partial import &lt;https://sass-lang.com/documentation/file.SASS_REFERENCE.html#partials&gt; support. [27 &lt;https://github.com/sass/libsass-python/issues/27&gt; by item4]</li> <li><b>SOURCE_COMMENTS</b> became deprecated.</li> <li><b>sass.compile()</b>'s parameter <b>source_comments</b> now can take only <b>bool</b> instead of <b>str</b>. String values like <b>'none'</b>, <b>'line_numbers'</b>, and <b>'map'</b> become deprecated, and will be obsolete soon.</li> <li><b>build_directory()</b> function has a new optional parameter <b>output_style</b>.</li> <li><b>build()</b> method has a new optional parameter <b>output_style</b>.</li> <li>Added <b>--output-style</b>/<b>-s</b> option to <b>build_sass</b> command. [25 &lt;https://github.com/sass/libsass-python/issues/25&gt;]</li>
</ul><h3>Version 0.5.1</h3>
<p>Released on September 23, 2014.</p> <ul> <li>Fixed a bug that <b>SassMiddleware</b> yielded <b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt; instead of <b>bytes</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#bytes&gt; on Python 3.</li> <li>Fixed several Unicode-related bugs on Windows.</li> <li>Fixed a bug that <b>build_directory()</b>, <b>SassMiddleware</b>, and <b>build_sass</b> don't recursively build subdirectories.</li>
</ul><h3>Version 0.5.0</h3>
<p>Released on June 6, 2014.</p> <dl> 
<dt>•</dt> 
<dd>Follow up the libsass upstream: 2.0 --- See the release note &lt;https://github.com/sass/libsass/releases/tag/v2.0&gt; of LibSass.</dd>
</dl> <ul> <li>Added indented syntax support (<b>*.sass</b> files).</li> <li>Added expanded selector support (BEM).</li> <li>Added string functions.</li> <li>Fixed UTF-8 support.</li> <li>Backward incompatibility: broken extends.</li>
</ul>
<h3>Unstable version 0.4.2.20140529.cd3ee1cbe3</h3>
<p>Released on May 29, 2014.</p> <ul> <li>Version scheme changed to use periods (<b>.</b>) instead of hyphens (<b>-</b>) due to setuptools seems to treat hyphens special.</li> <li>Fixed malformed packaging that doesn't correctly preserve the package name and version.</li>
</ul><h3>Unstable Version 0.4.2-20140528-cd3ee1cbe3</h3>
<p>Released on May 28, 2014.</p> <dl> 
<dt>•</dt> 
<dd>Follow up the libsass upstream: cd3ee1cbe34d5316eb762a43127a3de9575454ee &lt;https://github.com/sass/libsass/commit/cd3ee1cbe34d5316eb762a43127a3de9575454ee&gt;.</dd>
</dl><h3>Version 0.4.2</h3>
<p>Released on May 22, 2014.</p> <ul> <li>Fixed build failing on Mac OS X 10.8 or earlier. [19 &lt;https://github.com/sass/libsass-python/issues/19&gt;]</li> <li>Fixed <b>UnicodeEncodeError</b> &lt;/usr/share/doc/python3-doc/html/library/exceptions.html#UnicodeEncodeError&gt; that <b>Manifest.build_one()</b> method rises when the input source contains any non-ASCII Unicode characters.</li>
</ul><h3>Version 0.4.1</h3>
<p>Released on May 20, 2014.</p> <dl> 
<dt>•</dt> 
<dd>Fixed <b>UnicodeEncodeError</b> &lt;/usr/share/doc/python3-doc/html/library/exceptions.html#UnicodeEncodeError&gt; that rise when the input source contains any non-ASCII Unicode characters.</dd>
</dl><h3>Version 0.4.0</h3>
<p>Released on May 6, 2014.</p> <ul> <li><b>sassc</b> has a new <b>-w</b>/<b>--watch</b> option.</li> <li>Expose source maps support:</li>
</ul> <ul> <li><b>sassc</b> has a new <b>-m</b>/<b>-g</b>/<b>--sourcemap</b> option.</li> <li><b>SassMiddleware</b> now also creates source map files with filenames followed by <b>.map</b> suffix.</li> <li><b>Manifest.build_one()</b> method has a new <b>source_map</b> option. This option builds also a source map file with the filename followed by <b>.map</b> suffix.</li> <li><b>sass.compile()</b> has a new optional parameter <b>source_comments</b>. It can be one of <b>sass.SOURCE_COMMENTS</b> keys. It also has a new parameter <b>source_map_filename</b> which is required only when <b>source_comments='map'</b>.</li>
</ul>
<ul> <li>Fixed Python 3 incompatibility of <b>sassc</b> program.</li> <li>Fixed a bug that multiple <b>include_paths</b> doesn't work on Windows.</li>
</ul><h3>Version 0.3.0</h3>
<p>Released on February 21, 2014.</p> <ul> <li>Added support for Python 3.3. [7 &lt;https://github.com/sass/libsass-python/issues/7&gt;]</li> <li>Dropped support for Python 2.5.</li> <li>Fixed build failing on Mac OS X. [4 &lt;https://github.com/sass/libsass-python/issues/4&gt;, 5 &lt;https://github.com/sass/libsass-python/issues/5&gt;, 6 &lt;https://github.com/sass/libsass-python/issues/6&gt; by Hyungoo Kang]</li> <li>Now the builder creates target subdirectories recursively even if they don't exist yet, rather than silently failing. [8 &lt;https://github.com/sass/libsass-python/issues/8&gt;, 9 &lt;https://github.com/sass/libsass-python/issues/9&gt; by Philipp Volguine]</li> <li>Merged recent changes from libsass 1.0.1: 57a2f62--v1.0.1 &lt;https://github.com/sass/libsass/compare/57a2f627b4d2fbd3cf1913b241f1d5aa31e35580...v1.0.1&gt;.</li>
</ul> <ul> <li>Supports variable arguments &lt;https://sass-lang.com/docs/yardoc/file.SASS_CHANGELOG.html#variable_arguments&gt;.</li> <li>Supports sourcemaps.</li>
</ul>
<h3>Version 0.2.4</h3>
<p>Released on December 4, 2012.</p> <ul> <li>Added <b>sassc</b> CLI executable script.</li> <li>Added <b>sass.OUTPUT_STYLES</b> constant map.</li> <li>Merged recent changes from libsass upstream: e997102--a84b181 &lt;https://github.com/sass/libsass/compare/e9971023785dabd41aa44f431f603f62b15e6017...a84b181a6e59463c0ac9796ca7fdaf4864f0ad84&gt;.</li>
</ul><h3>Version 0.2.3</h3>
<p>Released on October 24, 2012.</p> <ul> <li><b>sassutils.distutils</b>: Prevent double monkey patch of <b>sdist</b>.</li> <li>Merged upstream changes of libsass.</li>
</ul><h3>Version 0.2.2</h3>
<p>Released on September 28, 2012.</p> <ul> <li>Fixed a link error on PyPy and Linux.</li> <li>Fixed build errors on Windows.</li>
</ul><h3>Version 0.2.1</h3>
<p>Released on September 12, 2012.</p> <dl> 
<dt>•</dt> 
<dd>Support Windows.</dd>
</dl><h3>Version 0.2.0</h3>
<p>Released on August 24, 2012.</p> <dl> 
<dt>•</dt> 
<dd>Added new <b>sassutils</b> package.</dd>
</dl> <ul> <li>Added <b>sassutils.builder</b> module to build the whole directory at a time.</li> <li>Added <b>sassutils.distutils</b> module for <b>distutils</b> &lt;/usr/share/doc/python3-doc/html/library/distutils.html#module-distutils&gt; and <b>setuptools</b> integration.</li> <li>Added <b>sassutils.wsgi</b> module which provides a development-purpose WSGI middleware.</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Added <b>build_sass</b> command for <b>distutils</b> &lt;/usr/share/doc/python3-doc/html/library/distutils.html#module-distutils&gt;/<b>setuptools</b>.</dd>
</dl><h3>Version 0.1.1</h3>
<p>Released on August 18, 2012.</p> <dl> 
<dt>•</dt> 
<dd>Fixed segmentation fault for reading <b>filename</b> which does not exist. Now it raises a proper <b>exceptions.IOError</b> exception.</dd>
</dl><h3>Version 0.1.0</h3>
<p>Released on August 17, 2012. Initial version.</p> <h2>REFERENCES</h2> <h3><b>pysassc</b> --- SassC compliant command line interface</h3>
<p>This provides SassC &lt;https://github.com/sass/sassc&gt; compliant CLI executable named <b>pysassc</b>:</p> 
<pre>$ pysassc
Usage: pysassc [options] SCSS_FILE [CSS_FILE]
</pre>
<p>There are options as well:</p> <dl> 
<dt><b>-t &lt;style&gt;, --style &lt;style&gt;</b></dt> 
<dd>Coding style of the compiled result. The same as <b>sass.compile()</b> function's <b>output_style</b> keyword argument. Default is <b>nested</b>.</dd>
</dl><dl> 
<dt><b>-s &lt;style&gt;, --output-style &lt;style&gt;</b></dt> 
<dd>Alias for -t / --style. <p>Deprecated since version 0.11.0.</p>  </dd>
</dl><dl> 
<dt><b>-I &lt;dir&gt;, --include-path &lt;dir&gt;</b></dt> 
<dd>Optional directory path to find <b>@import</b>ed (S)CSS files. Can be multiply used.</dd>
</dl><dl> 
<dt><b>-m, -g, --sourcemap</b></dt> 
<dd>Emit source map. Requires the second argument (output CSS filename). The filename of source map will be the output CSS filename followed by <b>.map</b>. <p>Added in version 0.4.0.</p>  </dd>
</dl><dl> 
<dt><b>-p, --precision</b></dt> 
<dd>Set the precision for numbers. Default is 5. <p>Added in version 0.7.0.</p>  </dd>
</dl><dl> 
<dt><b>--source-comments</b></dt> 
<dd>Include debug info in output. <p>Added in version 0.11.0.</p>  </dd>
</dl><dl> 
<dt><b>--sourcemap-file</b></dt> 
<dd>Output file for source map <p>Added in version 0.17.0.</p>  </dd>
</dl><dl> 
<dt><b>--sourcemap-contents</b></dt> 
<dd>Embed sourcesContent in source map. <p>Added in version 0.17.0.</p>  </dd>
</dl><dl> 
<dt><b>--sourcemap-embed</b></dt> 
<dd>Embed sourceMappingUrl as data URI <p>Added in version 0.17.0.</p>  </dd>
</dl><dl> 
<dt><b>--omit-sourcemap-url</b></dt> 
<dd>Omit source map URL comment from output <p>Added in version 0.17.0.</p>  </dd>
</dl><dl> 
<dt><b>--sourcemap-root</b></dt> 
<dd>Base path, will be emitted to sourceRoot in source-map as is <p>Added in version 0.17.0.</p>  </dd>
</dl><dl> 
<dt><b>-v, --version</b></dt> 
<dd>Prints the program version.</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Prints the help message.</dd>
</dl><h3><b>sass</b> --- Binding of <b>libsass</b></h3>
<p>This simple C extension module provides a very simple binding of <b>libsass</b>, which is written in C/C++. It contains only one function and one exception type.</p>

<pre>&gt;&gt;&gt; import sass
&gt;&gt;&gt; sass.compile(string='a { b { color: blue; } }')
'a b {
  color: blue; }
'
</pre> <dl> 
<dt><b>exception sass.CompileError(msg)</b></dt> 
<dd>The exception type that is raised by <b>compile()</b>. It is a subtype of <b>exceptions.ValueError</b>.</dd>
</dl><dl> 
<dt><b>sass.MODES = frozenset({'dirname', 'filename', 'string'})</b></dt> 
<dd>(<b>frozenset</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#frozenset&gt;) The set of keywords <b>compile()</b> can take.</dd>
</dl><dl> 
<dt><b>sass.OUTPUT_STYLES = {'compact': 2, 'compressed': 3, 'expanded': 1, 'nested': 0}</b></dt> 
<dd>(<b>collections.abc.Mapping</b> &lt;/usr/share/doc/python3-doc/html/library/collections.abc.html#collections.abc.Mapping&gt;) The dictionary of output styles. Keys are output name strings, and values are flag integers.</dd>
</dl><dl> 
<dt><b>sass.SOURCE_COMMENTS = {'default': 1, 'line_numbers': 1, 'map': 2, 'none': 0}</b></dt> 
<dd>(<b>collections.abc.Mapping</b> &lt;/usr/share/doc/python3-doc/html/library/collections.abc.html#collections.abc.Mapping&gt;) The dictionary of source comments styles. Keys are mode names, and values are corresponding flag integers. <p>Added in version 0.4.0.</p>  <p>Deprecated since version 0.6.0.</p>  </dd>
</dl><dl> 
<dt><b>class sass.SassColor(r, g, b, a)</b></dt> 

</dl><dl> 
<dt><b>class sass.SassError(msg)</b></dt> 

</dl><dl> 
<dt><b>class sass.SassFunction(name, arguments, callable_)</b></dt> 
<dd>Custom function for Sass. It can be instantiated using <b>from_lambda()</b> and <b>from_named_function()</b> as well.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>name</b> (<b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;) -- the function name</li> <li><b>arguments</b> (<b>collections.abc.Sequence</b> &lt;/usr/share/doc/python3-doc/html/library/collections.abc.html#collections.abc.Sequence&gt;) -- the argument names</li> <li><b>callable</b> (<b>collections.abc.Callable</b> &lt;/usr/share/doc/python3-doc/html/library/collections.abc.html#collections.abc.Callable&gt;) -- the actual function to be called</li>
</ul>
<p>Added in version 0.7.0.</p>
 <dl> 
<dt><b>classmethod from_lambda(name, lambda_)</b></dt> 
<dd>Make a <b>SassFunction</b> object from the given <b>lambda_</b> function. Since lambda functions don't have their name, it need its <b>name</b> as well. Arguments are automatically inspected.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>name</b> (<b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;) -- the function name</li> <li><b>lambda</b> (<b>types.LambdaType</b> &lt;/usr/share/doc/python3-doc/html/library/types.html#types.LambdaType&gt;) -- the actual lambda function to be called</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a custom function wrapper of the <b>lambda_</b> function</dd> 
<dt><b>Return type</b></dt> 
<dd><b>SassFunction</b></dd>
</dl>

<dl> 
<dt><b>classmethod from_named_function(function)</b></dt> 
<dd>Make a <b>SassFunction</b> object from the named <b>function</b>. Function name and arguments are automatically inspected.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>function</b> (<b>types.FunctionType</b> &lt;/usr/share/doc/python3-doc/html/library/types.html#types.FunctionType&gt;) -- the named function to be called</dd> 
<dt><b>Returns</b></dt> 
<dd>a custom function wrapper of the <b>function</b></dd> 
<dt><b>Return type</b></dt> 
<dd><b>SassFunction</b></dd>
</dl>

<dl> 
<dt><b>property signature</b></dt> 
<dd>Signature string of the function.</dd>
</dl>
<dl> 
<dt><b>class sass.SassList(items, separator, bracketed=False)</b></dt> 

</dl><dl> 
<dt><b>class sass.SassMap(*args, **kwargs)</b></dt> 
<dd>Because sass maps can have mapping types as keys, we need an immutable hashable mapping type. <p>Added in version 0.7.0.</p>  </dd>
</dl><dl> 
<dt><b>class sass.SassNumber(value, unit)</b></dt> 

</dl><dl> 
<dt><b>class sass.SassWarning(msg)</b></dt> 

</dl><dl> 
<dt><b>sass.and_join(strings)</b></dt> 
<dd>Join the given <b>strings</b> by commas with last <i>' and '</i> conjunction.  <pre>&gt;&gt;&gt; and_join(['Korea', 'Japan', 'China', 'Taiwan'])
'Korea, Japan, China, and Taiwan'
    </pre> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>strings</b> -- a list of words to join</dd> 
<dt><b>Returns</b></dt> 
<dd>a joined string</dd> 
<dt><b>Return type</b></dt> 
<dd><b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;, <b>basestring</b></dd>
</dl>
<dl> 
<dt><b>sass.compile(**kwargs)</b></dt> 
<dd>There are three modes of parameters <b>compile()</b> can take: <b>string</b>, <b>filename</b>, and <b>dirname</b>. <p>The <b>string</b> parameter is the most basic way to compile Sass. It simply takes a string of Sass code, and then returns a compiled CSS string.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>string</b> (<b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;) -- Sass source code to compile. it's exclusive to <b>filename</b> and <b>dirname</b> parameters</li> <li><b>output_style</b> (<b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;) -- an optional coding style of the compiled result. choose one of: <b>'nested'</b> (default), <b>'expanded'</b>, <b>'compact'</b>, <b>'compressed'</b></li> <li><b>source_comments</b> (<b>bool</b> &lt;/usr/share/doc/python3-doc/html/library/functions.html#bool&gt;) -- whether to add comments about source lines. <b>False</b> by default</li> <li><b>source_map_contents</b> (<b>bool</b> &lt;/usr/share/doc/python3-doc/html/library/functions.html#bool&gt;) -- embed include contents in map</li> <li><b>source_map_embed</b> (<b>bool</b> &lt;/usr/share/doc/python3-doc/html/library/functions.html#bool&gt;) -- embed sourceMappingUrl as data URI</li> <li><b>omit_source_map_url</b> (<b>bool</b> &lt;/usr/share/doc/python3-doc/html/library/functions.html#bool&gt;) -- omit source map URL comment from output</li> <li><b>source_map_root</b> (<b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;) -- base path, will be emitted in source map as is</li> <li><b>include_paths</b> (<b>collections.abc.Sequence</b> &lt;/usr/share/doc/python3-doc/html/library/collections.abc.html#collections.abc.Sequence&gt;) -- an optional list of paths to find <b>@import</b>ed Sass/CSS source files</li> <li><b>precision</b> (<b>int</b> &lt;/usr/share/doc/python3-doc/html/library/functions.html#int&gt;) -- optional precision for numbers. <b>5</b> by default.</li> <li><b>custom_functions</b> (<b>set</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#set&gt;, <b>collections.abc.Sequence</b> &lt;/usr/share/doc/python3-doc/html/library/collections.abc.html#collections.abc.Sequence&gt;, <b>collections.abc.Mapping</b> &lt;/usr/share/doc/python3-doc/html/library/collections.abc.html#collections.abc.Mapping&gt;) -- optional mapping of custom functions. see also below custom functions description</li> <li><b>custom_import_extensions</b> -- (ignored, for backward compatibility)</li> <li><b>indented</b> (<b>bool</b> &lt;/usr/share/doc/python3-doc/html/library/functions.html#bool&gt;) -- optional declaration that the string is Sass, not SCSS formatted. <b>False</b> by default</li> <li><b>importers</b> (<b>collections.abc.Callable</b> &lt;/usr/share/doc/python3-doc/html/library/collections.abc.html#collections.abc.Callable&gt;) -- optional callback functions. see also below importer callbacks description</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>the compiled CSS string</dd> 
<dt><b>Return type</b></dt> 
<dd><b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;</dd> 
<dt><b>Raises</b></dt> 
<dd><b>sass.CompileError</b> -- when it fails for any reason (for example the given Sass has broken syntax)</dd>
</dl>
<p>The <b>filename</b> is the most commonly used way. It takes a string of Sass filename, and then returns a compiled CSS string.</p> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>filename</b> (<b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;) -- the filename of Sass source code to compile. it's exclusive to <b>string</b> and <b>dirname</b> parameters</li> <li><b>output_style</b> (<b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;) -- an optional coding style of the compiled result. choose one of: <b>'nested'</b> (default), <b>'expanded'</b>, <b>'compact'</b>, <b>'compressed'</b></li> <li><b>source_comments</b> (<b>bool</b> &lt;/usr/share/doc/python3-doc/html/library/functions.html#bool&gt;) -- whether to add comments about source lines. <b>False</b> by default</li> <li><b>source_map_filename</b> (<b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;) -- use source maps and indicate the source map output filename. <b>None</b> means not using source maps. <b>None</b> by default.</li> <li><b>source_map_contents</b> (<b>bool</b> &lt;/usr/share/doc/python3-doc/html/library/functions.html#bool&gt;) -- embed include contents in map</li> <li><b>source_map_embed</b> (<b>bool</b> &lt;/usr/share/doc/python3-doc/html/library/functions.html#bool&gt;) -- embed sourceMappingUrl as data URI</li> <li><b>omit_source_map_url</b> (<b>bool</b> &lt;/usr/share/doc/python3-doc/html/library/functions.html#bool&gt;) -- omit source map URL comment from output</li> <li><b>source_map_root</b> (<b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;) -- base path, will be emitted in source map as is</li> <li><b>include_paths</b> (<b>collections.abc.Sequence</b> &lt;/usr/share/doc/python3-doc/html/library/collections.abc.html#collections.abc.Sequence&gt;) -- an optional list of paths to find <b>@import</b>ed Sass/CSS source files</li> <li><b>precision</b> (<b>int</b> &lt;/usr/share/doc/python3-doc/html/library/functions.html#int&gt;) -- optional precision for numbers. <b>5</b> by default.</li> <li><b>custom_functions</b> (<b>set</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#set&gt;, <b>collections.abc.Sequence</b> &lt;/usr/share/doc/python3-doc/html/library/collections.abc.html#collections.abc.Sequence&gt;, <b>collections.abc.Mapping</b> &lt;/usr/share/doc/python3-doc/html/library/collections.abc.html#collections.abc.Mapping&gt;) -- <p>optional mapping of custom functions. see also below custom functions description</p>  </li> <li><b>custom_import_extensions</b> -- (ignored, for backward compatibility)</li> <li><b>importers</b> (<b>collections.abc.Callable</b> &lt;/usr/share/doc/python3-doc/html/library/collections.abc.html#collections.abc.Callable&gt;) -- <p>optional callback functions. see also below importer callbacks description</p>  </li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>the compiled CSS string, or a pair of the compiled CSS string and the source map string if <b>source_map_filename</b> is set</dd> 
<dt><b>Return type</b></dt> 
<dd><b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;, <b>tuple</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#tuple&gt;</dd> 
<dt><b>Raises</b></dt> 

</dl> <ul> <li><b>sass.CompileError</b> -- when it fails for any reason (for example the given Sass has broken syntax)</li> <li><b>exceptions.IOError</b> -- when the <b>filename</b> doesn't exist or cannot be read</li>
</ul>
<p>The <b>dirname</b> is useful for automation. It takes a pair of paths. The first of the <b>dirname</b> pair refers the source directory, contains several Sass source files to compiled. Sass source files can be nested in directories. The second of the pair refers the output directory that compiled CSS files would be saved. Directory tree structure of the source directory will be maintained in the output directory as well. If <b>dirname</b> parameter is used the function returns <b>None</b>.</p> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>dirname</b> (<b>tuple</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#tuple&gt;) -- a pair of <b>(source_dir, output_dir)</b>. it's exclusive to <b>string</b> and <b>filename</b> parameters</li> <li><b>output_style</b> (<b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;) -- an optional coding style of the compiled result. choose one of: <b>'nested'</b> (default), <b>'expanded'</b>, <b>'compact'</b>, <b>'compressed'</b></li> <li><b>source_comments</b> (<b>bool</b> &lt;/usr/share/doc/python3-doc/html/library/functions.html#bool&gt;) -- whether to add comments about source lines. <b>False</b> by default</li> <li><b>source_map_contents</b> (<b>bool</b> &lt;/usr/share/doc/python3-doc/html/library/functions.html#bool&gt;) -- embed include contents in map</li> <li><b>source_map_embed</b> (<b>bool</b> &lt;/usr/share/doc/python3-doc/html/library/functions.html#bool&gt;) -- embed sourceMappingUrl as data URI</li> <li><b>omit_source_map_url</b> (<b>bool</b> &lt;/usr/share/doc/python3-doc/html/library/functions.html#bool&gt;) -- omit source map URL comment from output</li> <li><b>source_map_root</b> (<b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;) -- base path, will be emitted in source map as is</li> <li><b>include_paths</b> (<b>collections.abc.Sequence</b> &lt;/usr/share/doc/python3-doc/html/library/collections.abc.html#collections.abc.Sequence&gt;) -- an optional list of paths to find <b>@import</b>ed Sass/CSS source files</li> <li><b>precision</b> (<b>int</b> &lt;/usr/share/doc/python3-doc/html/library/functions.html#int&gt;) -- optional precision for numbers. <b>5</b> by default.</li> <li><b>custom_functions</b> (<b>set</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#set&gt;, <b>collections.abc.Sequence</b> &lt;/usr/share/doc/python3-doc/html/library/collections.abc.html#collections.abc.Sequence&gt;, <b>collections.abc.Mapping</b> &lt;/usr/share/doc/python3-doc/html/library/collections.abc.html#collections.abc.Mapping&gt;) -- <p>optional mapping of custom functions. see also below custom functions description</p>  </li> <li><b>custom_import_extensions</b> -- (ignored, for backward compatibility)</li>
</ul>
<dl> 
<dt><b>Raises</b></dt> 
<dd><b>sass.CompileError</b> -- when it fails for any reason (for example the given Sass has broken syntax)</dd>
</dl>
<p>The <b>custom_functions</b> parameter can take three types of forms:</p>
<p><b>set</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#set&gt;/<b>Sequence</b> &lt;/usr/share/doc/python3-doc/html/library/collections.abc.html#collections.abc.Sequence&gt; of <b>SassFunction</b>s</p> <p>It is the most general form. Although pretty verbose, it can take any kind of callables like type objects, unnamed functions, and user-defined callables.</p> 
<pre>sass.compile(
    ...,
    custom_functions={
        sass.SassFunction('func-name', ('$a', '$b'), some_callable),
        ...
    }
)
</pre>

<dl> 
<dt><b><b>Mapping</b> &lt;/usr/share/doc/python3-doc/html/library/collections.abc.html#collections.abc.Mapping&gt; of names to functions</b></dt> 
<dd>Less general, but easier-to-use form. Although it's not it can take any kind of callables, it can take any kind of <i>functions</i> defined using <b>def</b> &lt;/usr/share/doc/python3-doc/html/reference/compound_stmts.html#def&gt;/<b>lambda</b> &lt;/usr/share/doc/python3-doc/html/reference/expressions.html#lambda&gt; syntax. It cannot take callables other than them since inspecting arguments is not always available for every kind of callables.</dd>
</dl> 
<pre>sass.compile(
    ...,
    custom_functions={
        'func-name': lambda a, b: ...,
        ...
    }
)
</pre>
<p><b>set</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#set&gt;/<b>Sequence</b> &lt;/usr/share/doc/python3-doc/html/library/collections.abc.html#collections.abc.Sequence&gt; of named functions</p> <p>Not general, but the easiest-to-use form for <i>named</i> functions. It can take only named functions, defined using <b>def</b> &lt;/usr/share/doc/python3-doc/html/reference/compound_stmts.html#def&gt;. It cannot take lambdas sinc names are unavailable for them.</p> 
<pre>def func_name(a, b):
    return ...
sass.compile(
    ...,
    custom_functions={func_name}
)
</pre>
<p>Newer versions of <b>libsass</b> allow developers to define callbacks to be called and given a chance to process <b>@import</b> directives. You can define yours by passing in a list of callables via the <b>importers</b> parameter. The callables must be passed as 2-tuples in the form:</p> 
<pre>(priority_int, callback_fn)
</pre>
<p>A priority of zero is acceptable; priority determines the order callbacks are attempted.</p>
<p>These callbacks can accept one or two string arguments. The first argument is the path that was passed to the <b>@import</b> directive; the second (optional) argument is the previous resolved path, where the <b>@import</b> directive was found. The callbacks must either return <b>None</b> to indicate the path wasn't handled by that callback (to continue with others or fall back on internal <b>libsass</b> filesystem behaviour) or a list of one or more tuples, each in one of three forms:</p> <ul> <li>A 1-tuple representing an alternate path to handle internally; or,</li> <li>A 2-tuple representing an alternate path and the content that path represents; or,</li> <li>A 3-tuple representing the same as the 2-tuple with the addition of a &quot;sourcemap&quot;.</li>
</ul>
<p>All tuple return values must be strings. As a not overly realistic example:</p> 
<pre>def my_importer(path, prev):
    return [(path, '#' + path + ' { color: red; }')]
sass.compile(
        ...,
        importers=[(0, my_importer)]
    )
</pre>
<p>Now, within the style source, attempting to <b>@import 'button';</b> will instead attach <b>color: red</b> as a property of an element with the imported name.</p>
<p>Added in version 0.4.0: Added <b>source_comments</b> and <b>source_map_filename</b> parameters.</p>

<p>Changed in version 0.6.0: The <b>source_comments</b> parameter becomes to take only <b>bool</b> &lt;/usr/share/doc/python3-doc/html/library/functions.html#bool&gt; instead of <b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;.</p>

<p>Deprecated since version 0.6.0: Values like <b>'none'</b>, <b>'line_numbers'</b>, and <b>'map'</b> for the <b>source_comments</b> parameter are deprecated.</p>

<p>Added in version 0.7.0: Added <b>precision</b> parameter.</p>

<p>Added in version 0.7.0: Added <b>custom_functions</b> parameter.</p>

<p>Added in version 0.11.0: <b>source_map_filename</b> no longer implies <b>source_comments</b>.</p>

<p>Added in version 0.17.0: Added <b>source_map_contents</b>, <b>source_map_embed</b>, <b>omit_source_map_url</b>, and <b>source_map_root</b> parameters.</p>

<p>Added in version 0.18.0: The importer callbacks can now take a second argument, the previously- resolved path, so that importers can do relative path resolution.</p>
<h3><b>sassutils</b> --- Additional utilities related to Sass</h3>
<p>This package provides several additional utilities related to Sass which depends on libsass core (<b>sass</b> module).</p> <h3><b>sassutils.builder</b> --- Build the whole directory</h3> <dl> 
<dt><b>class sassutils.builder.Manifest(sass_path, css_path=None, wsgi_path=None, strip_extension=None)</b></dt> 
<dd>Building manifest of Sass/SCSS.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>sass_path</b> (<b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;, <b>basestring</b>) -- the path of the directory that contains Sass/SCSS source files</li> <li><b>css_path</b> (<b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;, <b>basestring</b>) -- the path of the directory to store compiled CSS files</li> <li><b>strip_extension</b> (<b>bool</b> &lt;/usr/share/doc/python3-doc/html/library/functions.html#bool&gt;) -- whether to remove the original file extension</li>
</ul>

<dl> 
<dt><b>build(package_dir, output_style='nested')</b></dt> 
<dd>Builds the Sass/SCSS files in the specified <b>sass_path</b>. It finds <b>sass_path</b> and locates <b>css_path</b> as relative to the given <b>package_dir</b>.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>package_dir</b> (<b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;, <b>basestring</b>) -- the path of package directory</li> <li><b>output_style</b> (<b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;) -- an optional coding style of the compiled result. choose one of: <b>'nested'</b> (default), <b>'expanded'</b>, <b>'compact'</b>, <b>'compressed'</b></li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>the set of compiled CSS filenames</dd> 
<dt><b>Return type</b></dt> 
<dd><b>frozenset</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#frozenset&gt;</dd>
</dl>
<p>Added in version 0.6.0: The <b>output_style</b> parameter.</p>

<dl> 
<dt><b>build_one(package_dir, filename, source_map=False)</b></dt> 
<dd>Builds one Sass/SCSS file.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>package_dir</b> (<b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;, <b>basestring</b>) -- the path of package directory</li> <li><b>filename</b> (<b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;, <b>basestring</b>) -- the filename of Sass/SCSS source to compile</li> <li><b>source_map</b> (<b>bool</b> &lt;/usr/share/doc/python3-doc/html/library/functions.html#bool&gt;) -- whether to use source maps. if <b>True</b> it also write a source map to a <b>filename</b> followed by <b>.map</b> suffix. default is <b>False</b></li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>the filename of compiled CSS</dd> 
<dt><b>Return type</b></dt> 
<dd><b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;, <b>basestring</b></dd>
</dl>
<p>Added in version 0.4.0: Added optional <b>source_map</b> parameter.</p>

<dl> 
<dt><b>resolve_filename(package_dir, filename)</b></dt> 
<dd>Gets a proper full relative path of Sass source and CSS source that will be generated, according to <b>package_dir</b> and <b>filename</b>.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>package_dir</b> (<b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;, <b>basestring</b>) -- the path of package directory</li> <li><b>filename</b> (<b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;, <b>basestring</b>) -- the filename of Sass/SCSS source to compile</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a pair of (sass, css) path</dd> 
<dt><b>Return type</b></dt> 
<dd><b>tuple</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#tuple&gt;</dd>
</dl>

<dl> 
<dt><b>unresolve_filename(package_dir, filename)</b></dt> 
<dd>Retrieves the probable source path from the output filename. Pass in a .css path to get out a .scss path.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>package_dir</b> (<b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;) -- the path of the package directory</li> <li><b>filename</b> (<b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;) -- the css filename</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>the scss filename</dd> 
<dt><b>Return type</b></dt> 
<dd><b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;</dd>
</dl>
<dl> 
<dt><b>sassutils.builder.SUFFIXES = frozenset({'sass', 'scss'})</b></dt> 
<dd>(<b>frozenset</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#frozenset&gt;) The set of supported filename suffixes.</dd>
</dl><dl> 
<dt><b>sassutils.builder.SUFFIX_PATTERN = re.compile('[.](sass|scss)$')</b></dt> 
<dd>(<b>re.RegexObject</b>) The regular expression pattern which matches to filenames of supported <b>SUFFIXES</b>.</dd>
</dl><dl> 
<dt><b>sassutils.builder.build_directory(sass_path, css_path, output_style='nested', _root_sass=None, _root_css=None, strip_extension=False)</b></dt> 
<dd>Compiles all Sass/SCSS files in <b>path</b> to CSS.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>sass_path</b> (<b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;, <b>basestring</b>) -- the path of the directory which contains source files to compile</li> <li><b>css_path</b> (<b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;, <b>basestring</b>) -- the path of the directory compiled CSS files will go</li> <li><b>output_style</b> (<b>str</b> &lt;/usr/share/doc/python3-doc/html/library/stdtypes.html#str&gt;) -- an optional coding style of the compiled result. choose one of: <b>'nested'</b> (default), <b>'expanded'</b>, <b>'compact'</b>, <b>'compressed'</b></li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a dictionary of source filenames to compiled CSS filenames</dd> 
<dt><b>Return type</b></dt> 
<dd><b>collections.abc.Mapping</b> &lt;/usr/share/doc/python3-doc/html/library/collections.abc.html#collections.abc.Mapping&gt;</dd>
</dl>
<p>Added in version 0.6.0: The <b>output_style</b> parameter.</p>
<h3><b>sassutils.distutils</b> --- <b>setuptools</b>/<b>distutils</b> &lt;/usr/share/doc/python3-doc/html/library/distutils.html#module-distutils&gt; integration</h3>
<p>This module provides extensions (and some magical monkey-patches, sorry) of the standard <b>distutils</b> &lt;/usr/share/doc/python3-doc/html/library/distutils.html#module-distutils&gt; and <b>setuptools</b> (now it's named Distribute) for libsass.</p>
<p>To use this, add <b>libsass</b> into <b>setup_requires</b> (not <b>install_requires</b>) option of the <b>setup.py</b> script:</p> 
<pre>from setuptools import setup
setup(
    # ...,
    setup_requires=['libsass &gt;= 0.6.0']
)
</pre>
<p>It will adds <b>build_sass</b> command to the <b>setup.py</b> script:</p> 
<pre>$ python setup.py build_sass
</pre>
<p>This commands builds Sass/SCSS files to compiled CSS files of the project and makes the package archive (made by <b>sdist</b>, <b>bdist</b>, and so on) to include these compiled CSS files.</p>
<p>To set the directory of Sass/SCSS source files and the directory to store compiled CSS files, specify <b>sass_manifests</b> option:</p> 
<pre>from setuptools import find_packages, setup
setup(
    name='YourPackage',
    packages=find_packages(),
    sass_manifests={
        'your.webapp': ('static/sass', 'static/css')
    },
    setup_requires=['libsass &gt;= 0.6.0']
)
</pre>
<p>The option should be a mapping of package names to pairs of paths, e.g.:</p> 
<pre>{
    'package': ('static/sass', 'static/css'),
    'package.name': ('static/scss', 'static')
}
</pre>
<p>The option can also be a mapping of package names to manifest dictionaries:</p> 
<pre>{
    'package': {
        'sass_path': 'static/sass',
        'css_path': 'static/css',
        'strip_extension': True,
    },
}
</pre>
<p>Added in version 0.15.0: Added <b>strip_extension</b> so <b>a.scss</b> is compiled to <b>a.css</b> instead of <b>a.scss.css</b>. This option will default to <b>True</b> in the future.</p>

<p>Added in version 0.6.0: Added <b>--output-style</b>/<b>-s</b> option to <b>build_sass</b> command.</p>
 <dl> 
<dt><b>class sassutils.distutils.build_sass(dist: Distribution, **kw)</b></dt> 
<dd>Builds Sass/SCSS files to CSS files.</dd>
</dl> <dl> 
<dt><b>finalize_options()</b></dt> 
<dd>Set final values for all options/attributes used by the command. Most of the time, each option/attribute/cache should only be set if it does not have any value yet (e.g. <b>if self.attr is None: self.attr = val</b>).</dd>
</dl>

<dl> 
<dt><b>get_package_dir(package)</b></dt> 
<dd>Returns the directory, relative to the top of the source distribution, where package <b>package</b> should be found (at least according to the <b>package_dir</b> option, if any). <p>Copied from <b>distutils.command.build_py.get_package_dir()</b> method.</p> </dd>
</dl>

<dl> 
<dt><b>initialize_options()</b></dt> 
<dd>Set or (reset) all options/attributes/caches used by the command to their default values. Note that these values may be overwritten during the build.</dd>
</dl>

<dl> 
<dt><b>run()</b></dt> 
<dd>Execute the actions intended by the command. (Side effects <b>SHOULD</b> only take place when <b>run()</b> is executed, for example, creating new files or writing to the terminal output).</dd>
</dl>
<dl> 
<dt><b>sassutils.distutils.validate_manifests(dist, attr, value)</b></dt> 
<dd>Verifies that <b>value</b> is an expected mapping of package to <b>sassutils.builder.Manifest</b>.</dd>
</dl><h3><b>sassutils.wsgi</b> --- WSGI middleware for development purpose</h3> <dl> 
<dt><b>class sassutils.wsgi.SassMiddleware(app, manifests, package_dir={}, error_status='200 OK')</b></dt> 
<dd>WSGI middleware for development purpose. Every time a CSS file has requested it finds a matched Sass/SCSS source file and then compiled it into CSS. <p>It shows syntax errors in three ways:</p> </dd>
</dl> <dl> 
<dt><b>Heading comment</b></dt> 
<dd>The result CSS includes detailed error message in the heading CSS comment e.g.:</dd>
</dl> 
<pre>/*
Error: invalid property name
*/
</pre>
<dl> 
<dt><b>Red text in <b>body:before</b></b></dt> 
<dd>The result CSS draws detailed error message in <b>:before</b> pseudo-class of <b>body</b> element e.g.:</dd>
</dl> 
<pre>body:before {
    content: 'Error: invalid property name';
    color: maroon;
    background-color: white;
}
</pre>
<p>In most cases you could be aware of syntax error by refreshing your working document because it will removes all other styles and leaves only a red text.</p>
<dl> 
<dt><b><b>logging</b> &lt;/usr/share/doc/python3-doc/html/library/logging.html#module-logging&gt;</b></dt> 
<dd>It logs syntax errors if exist during compilation to <b>sassutils.wsgi.SassMiddleware</b> logger with level <b>ERROR</b>. <p>To enable this:</p> </dd>
</dl> 
<pre>from logging import Formatter, StreamHandler, getLogger
logger = getLogger('sassutils.wsgi.SassMiddleware')
handler = StreamHandler(level=logging.ERROR)
formatter = Formatter(fmt='*' * 80 + '\n%(message)s\n' + '*' * 80)
handler.setFormatter(formatter)
logger.addHandler(handler)
</pre>
<p>Or simply:</p> 
<pre>import logging
logging.basicConfig()
</pre>

<dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>app</b> (<b>collections.abc.Callable</b> &lt;/usr/share/doc/python3-doc/html/library/collections.abc.html#collections.abc.Callable&gt;) -- the WSGI application to wrap</li> <li><b>manifests</b> (<b>collections.abc.Mapping</b> &lt;/usr/share/doc/python3-doc/html/library/collections.abc.html#collections.abc.Mapping&gt;) -- build settings. the same format to <b>setup.py</b> script's <b>sass_manifests</b> option</li> <li><b>package_dir</b> (<b>collections.abc.Mapping</b> &lt;/usr/share/doc/python3-doc/html/library/collections.abc.html#collections.abc.Mapping&gt;) -- optional mapping of package names to directories. the same format to <b>setup.py</b> script's <b>package_dir</b> option</li>
</ul>
<p>Changed in version 0.4.0: It creates also source map files with filenames followed by <b>.map</b> suffix.</p>

<p>Added in version 0.8.0: It logs syntax errors if exist during compilation to <b>sassutils.wsgi.SassMiddleware</b> logger with level <b>ERROR</b>.</p>
 <dl> 
<dt><b>static quote_css_string(s)</b></dt> 
<dd>Quotes a string as CSS string literal.</dd>
</dl>
<h2>CREDIT</h2>
<p>Hong Minhee wrote this Python binding of LibSass &lt;https://github.com/sass/libsass&gt;.</p>
<p>Hampton Catlin and Aaron Leung wrote LibSass &lt;https://github.com/sass/libsass&gt;, which is portable C/C++ implementation of Sass &lt;https://sass-lang.com/&gt;.</p>
<p>Hampton Catlin originally designed Sass &lt;https://sass-lang.com/&gt; language and wrote the first reference implementation of it in Ruby.</p>
<p>The above three are all distributed under MIT license &lt;https://mit-license.org/&gt;.</p> <h2>OPEN SOURCE</h2> <dl> 
<dt><b>GitHub (Git repository + issues)</b></dt> 
<dd>&lt;https://github.com/sass/libsass-python&gt;</dd>
</dl><p>GitHub Actions (linux + macos + windows)</p> <p>[image: Build Status] [image]
<br/> &lt;https://github.com/sass/libsass-python/actions/workflows/main.yml&gt;.UNINDENT</p>
<dl> 
<dt><b>PyPI</b></dt> 
<dd>&lt;https://pypi.org/pypi/libsass/&gt; [image: PyPI] [image] <br/> &lt;https://pypi.org/pypi/libsass/&gt;.TP <b>Changelog</b> Changelog</dd>
</dl>
 <h2>INDICES AND TABLES</h2> <ul> <li>Index</li> <li>Module Index</li> <li>Search Page</li>
</ul><h2>Author</h2>
<p>Hong Minhee</p> <h2>Copyright</h2>
<p>2012, Hong Minhee</p>

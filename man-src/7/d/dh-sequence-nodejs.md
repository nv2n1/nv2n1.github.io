---
title: "dh-sequence-nodejs(7)"
name: "dh-sequence-nodejs"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dh-sequence-nodejs/"
description: "pkg-js-tools – collection of tools to aid packaging Node modules in Debian."
---

<p><b>pkg-js-tools</b> - collection of tools to aid packaging Node modules in Debian.</p> <h2>WORKING WITH SALSA.DEBIAN.ORG REPOSITORY</h2>
<p>To use <a href="/docs/linux/man/1-salsa/">salsa</a>(1) with pkg-javascript configuration, add something like that in <br/> your .bashrc:</p> <pre>alias js-salsa='salsa --conf-file +/usr/share/pkg-js-tools/pkg-js-salsa.conf'</pre> <p>Then you can use salsa simply. Some examples:</p>
 <dl> 
<dt>•</dt> 
<dd>if you created a local repo and want to create and push it on <br/> <a href="https://salsa.debian.org/js-team"><i>salsa</i></a>, launch simply:</dd>
</dl>
<p>js-salsa push_repo .</p>
<dl> 
<dt>•</dt> 
<dd>to configure a repo already pushed:</dd>
</dl>
<p>js-salsa update_safe node-foobar</p>
<dl> 
<dt>•</dt> 
<dd>to clone locally a js-team package:</dd>
</dl>
<p>js-salsa co node-foobar</p>
 <p>See <a href="/docs/linux/man/1-salsa/">salsa</a>(1) for more.</p> <h2>DEBHELPER ADDON</h2>
<p><b>pkg-js-tools</b> debhelper addon is automatically loaded if a package <br/> build-depends on <b>dh-sequence-nodejs</b> or <i>(old fashion)</i> if <b>dh</b> is called <br/> with <b>--with nodejs</b> in <b>debian/rules</b>.</p> <h3>Quick use</h3>
<p>Examples of basic migration to pkg-js-tools: <br/> <a href="https://salsa.debian.org/js-team/node-static-module/-/commit/2c6d9fb1"><i>Switch test and install to pkg-js-tools</i></a></p> <h3>How it works</h3>
<p>pkg-js-tools provides hooks for these steps:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td>Step</td> <td>Comment</td> </tr> <tr style="border-bottom-style: solid;"> <td><b>configure</b></td> <td>populate <b>node_modules/</b></td> </tr> <tr style="border-bottom-style: solid;"> <td><b>build</b></td> <td>build components and main module</td> </tr> <tr style="border-bottom-style: solid;"> <td><b>test</b></td> <td>test components and main module</td> </tr> <tr style="border-bottom-style: solid;"> <td><b>install</b></td> <td>install components and main module</td> </tr> <tr style="border-bottom-style: solid;"> <td><b>installdocs</b></td> <td>can auto-generate docs for each component</td> </tr> <tr> <td><b>clean</b></td> <td>clean pkg-js-tools stuff</td> </tr>
</table>
<p>Technically, it adds <b>--buildsystem=nodejs</b> to the corresponding <b>dh_auto_&lt;step&gt;</b> <br/> command.</p>
<p><b>Important note</b>. Here:</p>
 <ul> <li><b>component</b> is the directory name of a submodule <i>(<a href="/docs/linux/man/1-uscan/">uscan</a>(1) component or</i> <br/> additional components listed in <b>debian/nodejs/additional_components</b>). <br/> Example: <b>types-glob</b></li> <li><b>module</b> is the npmjs name. Example: <b>@types/glob</b>  </li>
</ul> <p>See <a href="https://wiki.debian.org/Javascript/GroupSourcesTutorial"><i>Group Sources Tutorial</i></a></p>
<p>for more about embedding components.</p>
<p>Details:</p>
 <ul> <li><b>dh_auto_clean</b>, cleans files automatically installed by <b>pkg-js-tools</b> <br/> itself</li> <li><b>dh_auto_configure</b>, automatically populates <b>node_modules</b> directory:</li>
</ul> <ul> <li>links embedded components</li> <li>links global modules listed in <b>debian/nodejs/extlinks</b></li> <li>copies global modules listed in <b>debian/nodejs/extcopies</b>  </li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>dh_auto_build</b>, Remember to add a <b>dh_auto_build --buildsystem=nodejs</b> <br/> in <b>override_dh_auto_build</b> section if your <b>debian/rules</b> file has such <br/> section, else this step will be ignored. Builds:</dd>
</dl> <ul> <li>components by launching <b>sh -ex debian/nodejs/&lt;component-name&gt;/build</b> in <br/> this file exists</li> <li>main module by launching <b>sh -ex debian/nodejs/build</b> if exists  </li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>dh_auto_test</b>, tests:</dd>
</dl> <ul> <li>components by launching <b>sh -ex debian/nodejs/&lt;component-name&gt;/test</b> if <br/> this file exists</li> <li>main module by launching <b>sh -ex debian/tests/pkg-js/test</b> if this file <br/> exists. This test is also used by pkg-js-autopkgtest(7) during autopkgtest. <br/> If you want to have a different test during build, set this test in <br/> <b>debian/nodejs/test</b>.  </li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>dh_auto_install</b>: installs modules in the good directories and provides <br/> some debhelper variables to be used in <b>debian/control</b>. Note that if your <br/> package provides more that one binary package, you have to use some <br/> <b>debian/&lt;package-name&gt;.install</b> files to distribute the files. <br/> Steps:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>components</b>: determine files to install using the same algorithm than <br/> main module <br/> and install them:</dd>
</dl> <ul> <li>nowhere if component if <b>debian/nodejs/submodules</b> exists and component <br/> isn't listed in it <i>(an empty </i><b>debian/nodejs/submodules</b><i> drops all</i> <br/> components)</li> <li>nowhere if component is listed in <b>debian/nodejs/additional_components</b> <br/> with a &quot;!&quot; prefix</li> <li>in main nodejs directories if component is listed in <br/> <b>debian/nodejs/root_modules</b></li> <li>else: in a <b>node_modules</b> subdirectory of main module  </li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>main module</b>, determine files to install <i>(see below)</i> and install them <br/> in the &quot;good&quot; directory:</dd>
</dl> <ul> <li>if &quot;architecture&quot; is &quot;all&quot;: <b>/usr/share/nodejs</b></li> <li>else: <b>/usr/lib/${DEB_HOST_MULTIARCH}/nodejs</b>  </li>
</ul> <ul> <li><b>links</b>: builds symlinks listed in <b>debian/nodejs/links</b>. Same usage <br/> as <b>debian/links</b> except that source or destination not starting with <b>/</b> <br/> are related to arch path <br/> <i>(</i><b>/usr/share/nodejs</b><i> or </i><b>/usr/lib/&lt;gnu-arch&gt;/nodejs</b><i>)</i></li> <li><b>Build </b><b>pkgjs-lock.json</b><b></b> files: if package &quot;maybe a bundle&quot; <br/> <i>(built with webpack, browserify,...)</i>, pkg-js-tools builds a <br/> <b>pkgjs-lock.json</b> for each module. This files may help in Debian <br/> transitions</li> <li>Variables usable in <b>debian/control</b>:</li>
</ul> <ul> <li><b>${nodejs:Version}</b>: the version of nodejs used during build</li> <li><b>${nodejs:Provides}</b>: virtual names to be added into &quot;Provides:&quot; field. <br/> This lists all modules installed in nodejs root directories</li> <li><b>${nodeFoo:Provides}</b>: for a source package that provides several binary <br/> packages, <b>dh-sequence-nodejs</b> filters <b>${nodejs:Provides}</b> for each <br/> binary package. The package name is converted into its camelcase name: <br/> <b>node-jest-worker</b> becomes nodeJestWorker</li> <li><b>${nodejs:BuiltUsing}</b>: when package &quot;maybe a bundle&quot;, lists packages <br/> and versions used to build package. Use it in <br/> <b>XB-Javascript-Built-Using</b> field  </li>
</ul>  <ul> <li><b>dh_installdocs</b>: <i>dh-sequence-nodejs</i> provides a tool named <br/> <b>dh_nodejs_autodocs</b> which can be used in a <b>override_dh_installdocs</b> <br/> to automatically generate documentation for each component. See related <br/> manpage</li> <li><b>dh_install</b>: <i>dh-sequence-nodejs</i> provides a tool named <br/> <b>dh_nodejs_build_debug_package</b> which can be used to build a separate <br/> debug package with sourcemap files when package size is too big. See related <br/> manpage  </li>
</ul> <h3>Automatically detect some additional components</h3>
<p>Starting from 0.12.0, dh-sequence-nodejs automatically reads lerna.conf and <br/> reads &quot;packages&quot; field to find additional components.</p>
<p>Starting from 0.12.7, it does the same when package.json has a &quot;workspaces&quot; <br/> field.</p>
<p>This auto-detection automatically drops &quot;test&quot; and &quot;tests&quot; directories. You <br/> can override this behavior using <b>debian/additional_components</b>.</p>
<p>If a component should not be considered, insert its name preceded by a &quot;!&quot; in <br/> <b>debian/nodejs/additional_components</b>.</p>
<p>To disable this feature, use <b>dh-sequence-nodejs-no-lerna</b>.</p> <h3>Algorithm to determine files to install</h3>
<p><b>pkg-js-tools</b> tries to reproduce <b><a href="/docs/linux/man/1-npm/">npm</a>(1)</b> behavior: it reads <b>package.json</b> <br/> and/or <b>.npmignore</b> files to determine files to install except that it drops <br/> licenses, *.md, doc*, example*, test*, makefiles,...`.</p>
<p>This behavior is overridden if:</p>
 <ul> <li><b>debian/nodejs/install</b> <i>(or </i><b>debian/nodejs/&lt;component-name&gt;/install</b><i>)</i> <br/> exists. This file uses the same format than <b>debian/install</b>.</li> <li><b>debian/nodejs/files</b> <i>(or </i><b>debian/nodejs/&lt;component-name&gt;/files</b><i>)</i> exists. <br/> the content of this file replaces &quot;files&quot; entry of <b>package.json</b>  </li>
</ul> <h3>pkg-js-tools files</h3> <dl> 
<dt>•</dt> 
<dd>all steps:</dd>
</dl> <ul> <li><b>debian/nodejs/additional_components</b> is used to set some <br/> subdirectories that should be considered as components even if they <br/> are not listed in <b>debian/watch</b>. Content example: <b>packages/*</b>. <br/> <b>Important note</b>: in this example, component name is <b>packages/foo</b> in <br/> every other files, including paths</li> <li><b>debian/nodejs/main</b> is used to indicates where is the main module. <br/> In a package containing only components <i>(bundle package)</i>, you should <br/> choose one of them as main component  </li>
</ul> <dl> 
<dt>•</dt> 
<dd>configure step:</dd>
</dl> <ul> <li><b>debian/build_modules</b> additional modules needed to build, will be <br/> linked in <b>node_modules</b> directory</li> <li><b>debian/nodejs/component_links</b> lists needed links between components: <br/> links <b>../../component-src</b> in <b>component-dst/node_modules/component-src-name</b></li> <li><b>debian/nodejs/&lt;component-name&gt;/nolink</b> avoids <b>node_modules</b> links <br/> creation for this component <i>(configuration step)</i></li> <li><b>debian/nodejs/extlinks</b> lists installed node modules that should be <br/> linked into <b>node_modules</b> directory <i>(modules are searched using nodejs</i> <br/> algorithm). You can mark them with &quot;test&quot; to avoid errors when build <br/> profile contains <b>nocheck</b></li> <li><b>debian/nodejs/extcopies</b> lists installed node modules that should be <br/> copied into <b>node_modules</b> directory. You can also mark them with &quot;test&quot;</li> <li><b>debian/nodejs/&lt;component&gt;/extlinks</b> lists installed node modules that <br/> should be linked in <b>&lt;component&gt;/node_modules</b> directory <i>(</i><b>test</b><i> flag available)</i></li> <li><b>debian/nodejs/&lt;component&gt;/extcopies</b> lists installed node modules that <br/> should be copied in <b>&lt;component&gt;/node_modules</b> directory <i>(</i><b>test</b><i> flag available)</i>  </li>
</ul> <dl> 
<dt>•</dt> 
<dd>build step:</dd>
</dl> <ul> <li><b>debian/nodejs/build</b> custom build. An empty file stops auto build</li> <li><b>debian/nodejs/&lt;component&gt;/build</b>: same for components</li> <li><b>debian/nodejs/build_order</b> orders components build (one component <br/> per line). Else components are built in alphabetic order except components <br/> declared in <b>debian/nodejs/component_links</b>: a component that depends <br/> on another is built after  </li>
</ul> <dl> 
<dt>•</dt> 
<dd>test step:</dd>
</dl> <ul> <li><b>debian/tests/test_modules/</b>: additional modules needed for running tests can be <br/> added to this directory as subdirectories, which will be linked in <b>node_modules</b> <br/> directory during test step only</li> <li><b>debian/tests/pkg-js/test</b>: script to launch during test <br/> <i>(launched with </i><b>set -e</b><i>)</i></li> <li><b>debian/tests/pkg-js/files</b>: lists other files than <br/> <b>debian/tests/test\_modules/\*</b> and installed files needed for autopkgtest <br/> <i>(default: </i><b>test*</b><i>)</i></li> <li><b>debian/nodejs/test</b>: overwrite <b>debian/tests/pkg-js/test</b> during <br/> build if test differs in build and autopkgtest</li> <li><b>debian/nodejs/&lt;component-name&gt;/test</b>: same for components <br/> (launched during build only)</li> <li><b>autopkgtest files</b>:</li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>debian/tests/autopkgtest-pkg-nodejs.conf</b>: autodep8 configuration file <br/> which can be used to add packages or restrictions during autopkgtest only</dd>
</dl> <ul> <li><b>extra_depends=p1, p2, p3</b> permits one to add p1, p2 and p3 packages</li> <li><b>extra-restrictions=needs-internet</b> permits one to add additional restrictions <br/> during autopkgtest  </li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>debian/tests/pkg-js/require-name</b>: contains the name to use in <br/> autopkgtest <b>require</b> test instead of package.json value  </dd>
</dl>  <dl> 
<dt>•</dt> 
<dd>install step:</dd>
</dl> <ul> <li><b>debian/nodejs/submodules</b> lists components to install <i>(all if missing)</i></li> <li><b>debian/nodejs/root_modules</b> lists components to install in nodejs root <br/> directory <i>(instead of </i><b>node_modules</b><i> subdirectory)</i>. If this file <br/> contains <b>*</b>, all components are installed in root directory</li> <li><b>debian/nodejs/files</b> overwrites <b>package.json#files</b> field.</li> <li><b>debian/nodejs/&lt;component-name&gt;/files</b> overwrites <b>package.json#files</b> <br/> field. An empty file avoid any install</li> <li><b>debian/nodejs/name</b> overwrites <b>package.json#name</b> field.</li> <li><b>debian/nodejs/&lt;component-name&gt;/name</b> overwrites <b>package.json#name</b></li> <li><b>debian/nodejs/install</b> overwrites <b>debian/nodejs/files</b>: same usage as <br/> debian/install except that destination not starting with <b>/</b> are related to <br/> arch path <i>(</i><b>/usr/share/nodejs</b><i> or </i><b>/usr/lib/&lt;gnu-arch&gt;/nodejs</b><i>)</i></li> <li><b>debian/nodejs/&lt;component-name&gt;/install</b> same as <b>debian/nodejs/install</b> <br/> for components  </li>
</ul> <dl> 
<dt>•</dt> 
<dd>link step:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>debian/nodejs/links</b>: same usage as debian/links except that source or <br/> destination not starting with <b>/</b> are related to arch path <br/> <i>(</i><b>/usr/share/nodejs</b><i> or </i><b>/usr/lib/&lt;gnu-arch&gt;/nodejs</b><i>)</i>  </dd>
</dl>  <p><b>NB</b>: To install a component in another directory, set its files in <b>debian/install</b>.</p>
<p>Example:</p>
 <dl> 
<dt>•</dt> 
<dd>debian/control  </dd>
</dl> <pre>...
Testsuite: autopkgtest-pkg-nodejs
Build-Depends: dh-sequence-nodejs
...</pre>  <dl> 
<dt>•</dt> 
<dd>debian/tests/pkg-js/test  </dd>
</dl> <pre>mocha -R spec</pre> <p>See also <a href="../autopkgtest/README.md"><i>pkg-js-autopkgtest README</i></a>.</p> <h3>Multiple binary packages</h3>
<p>When <b>debian/control</b> provides more than one binary package, <b>dh_auto_install</b> <br/> populates a <b>debian/tmp</b> and <b>dh_install</b> install files in each package. In <br/> this case, you must write a <b>debian/&lt;package&gt;.install</b> for each binary <br/> package. Each line with only one argument is related to <b>debian/tmp</b>. <br/> Examples:</p>
 <ul> <li>debian/node-arch-indep.install: pick files from <b>debian/tmp</b> <br/> <b>usr/share/nodejs/foo/</b></li> <li>debian/node-arch-dep.install: pick files from <b>debian/tmp</b> <br/> <b>usr/lib/*/nodejs/foo/</b></li> <li>debian/libjs.install: pick files from sources <br/> <b>dist/* usr/share/javascript/foo/</b>  </li>
</ul> <h3>Links</h3>
<p>Since path is not fixed for arch-dependent package, you must write <br/> <b>debian/nodejs/links</b>:</p> <pre># debian/nodejs/links
foo/bin/cli.js  /usr/bin/foo</pre> <p>With a arch independent package, pkg-js-tools transforms this into:</p> <pre>/usr/share/nodejs/foo/bin/cli.js    /usr/bin/foo</pre> <p>and for a arch dependent package, it uses <b>DEB_GNU_ARCH</b>. Example with amd64:</p> <pre>/usr/lib/x86_64-linux-gnu/foo/bin/cli.js  /usr/bin/foo</pre> <p>All fields that does not start with <b>/</b> are prefixed with the good nodejs path</p> <h3>Component docs</h3>
<p>Starting from version 0.13.0, <b>pkg-js-tools</b> provides <b>dh_nodejs_autodocs</b>. <br/> This tool automatically install README.md, CONTRIBUTING.md,... for each <br/> root component in its <b>/usr/share/doc/node-&lt;name&gt;</b> directory. And if no <br/> <b>debian/*docs</b> is found, it does the same for the main component. To use it:</p> <pre>override_dh_installdocs:
 dh_installdocs
 dh_nodejs_autodocs</pre> <h3>.eslint* files</h3>
<p>pkg-js-tools auto installer always removes <b>.eslint*</b> files unless it <br/> is explicitly specified in <b>debian/nodejs/**/files</b> or <br/> <b>debian/nodejs/**/install</b>.</p> <h3>Having different test between build and autopkgtest</h3>
<p>When <b>debian/nodejs/test</b> exists, this file is used during build test instead <br/> of <b>debian/tests/pkg-js/test</b>. This permits one to have a different test. You can <br/> also overwrite <b>dh_auto_test</b> step in <b>debian/rules</b>:</p> <pre>override_dh_auto_test:
      # No test during build (test needs Internet)</pre> <h3>Autopkgtest additional test packages or test restrictions</h3>
<p>autodep8 allows one to add additional packages during autopkgtest (and/or <br/> additional restrictions) by using a debian/tests/autopkgtest-pkg-nodejs.conf <br/> file:</p> <pre>extra_depends=mocha, npm
extra-restrictions=needs-internet</pre> <h2>LINTIAN PROFILES</h2>
<p>pkg-js-tools provides a lintian profile:</p>
 <dl> 
<dt>•</dt> 
<dd>pkg-js-extra: launches additional checks <i>(repo consistency see</i> <br/> debcheck-node-repo below)  </dd>
</dl> <p>To use them:</p> <pre>lintian --profile pkg-js-extra ../node-foo_1.2.3-1.changes</pre> <h2>OTHER TOOLS</h2>
<p>See related manpages.</p>
 <ul> <li><b>add-node-component</b>: automatically modifies gbp.conf and debian/watch to add <br/> a node component. See <br/> <a href="https://wiki.debian.org/Javascript/GroupSourcesTutorial"><i>JS Group Sources Tutorial</i></a>. <p>It can also list components or modules (real names)</p> </li> <li><b>getFromNpmCache</b>: export npm cache content to standard output</li> <li><b>github-debian-upstream</b>: launches it in source repo to create a <br/> debian/upstream/metadata <i>(works only if upstream repo is on GitHub)</i></li> <li><b>nodepath</b>: shows the path of a node module (npm name). You can use <b>-p</b> to <br/> show also the Debian package. Option <b>-o</b> shows only Debian package name.</li> <li><b>debcheck-node-repo</b>: checks repo consistency: compares vcs repo registered <br/> in npm registry with the source repo declared in debian/watch&quot;</li> <li><b>dh_nodejs_autodocs</b>: automatically select and install documentation files <br/> toinstall for each component</li> <li><b>dh_nodejs_build_debug_package</b>: move sourcemap files from binary <br/> packages to a separated debug package</li> <li><b>mjs2cjs</b>: build commonjs file using rollup</li> <li><b>pkgjs-audit</b>: creates a temporary <b>package-lock.json</b> file using Debian <br/> package values used by the module to analyze, and launch a <b>npm audit</b>. If <br/> module is a bundle <i>(and then has a </i><b>pkgjs-lock.json</b><i>)</i>, pkgjs-audit uses <br/> <b>pkgjs-lock.json</b>, else it generates its package-lock.json using available <br/> values</li> <li><b>pkgjs-depends</b>: search recursively dependencies of the given module name <br/> (if not given, use current package.json) and displays related Debian packages <br/> and missing dependencies</li> <li><b>pkgjs-install</b>: same as <b>npm install</b> but uses Debian JS modules when <br/> available</li> <li><b>pkgjs-install-minimal</b>: same as pkgjs-install but uses only available <br/> Debian modules. It is included in dh-nodejs so can be used during build</li> <li><b>pkgjs-ls</b>: same as <b>npm ls</b> but it search also in global nodejs paths</li> <li><b>pkgjs-run</b>: same as <b>npm run</b></li> <li><b>pkgjs-lerna run</b>: same as <b>lerna run</b> <i>(only run command is implemented)</i></li> <li><b>pkgjs-utils</b>, <b>pkgjs-ln</b>, <b>pkgjs-main</b>, <b>pkgjs-pjson</b>: various <br/> utilities. See <b>pkgjs-utils(1)</b> manpage</li> <li><b>pkgjs</b>: try to reproduce <b><a href="/docs/linux/man/1-yarnpkg/">yarnpkg</a>(1)</b> commands with <b>pkgjs-*</b> scripts.  </li>
</ul> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-debhelper/">debhelper</a>(7), pkg-js-autopkgtest(7), <a href="/docs/linux/man/1-uscan/">uscan</a>(1), add-node-component(1), <br/> github-debian-upstream(1), nodepath(1), mjs2cjs(1), pkgjs-ls(1), <br/> pkgjs-depends(1), pkgjs-audit(1), pkgjs-utils(1), pkgjs-install(1)</p> <h2>FEATURES HISTORY</h2>
<table style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td>TOOL</td> <td>Minimal version</td> </tr> <tr style="border-bottom-style: solid;"> <td>add-node-component</td> <td>0.8.14</td> </tr> <tr style="border-bottom-style: solid;"> <td>add-node-component --cmp-tree</td> <td>0.9.22</td> </tr> <tr style="border-bottom-style: solid;"> <td>debcheck-node-repo</td> <td>0.8.14</td> </tr> <tr style="border-bottom-style: solid;"> <td>dh_nodejs_autodocs</td> <td>0.13.0</td> </tr> <tr style="border-bottom-style: solid;"> <td>dh_nodejs_autodocs auto_dispatch</td> <td>0.14.5</td> </tr> <tr style="border-bottom-style: solid;"> <td>dh_nodejs_build_debug_package</td> <td>0.15.5</td> </tr> <tr style="border-bottom-style: solid;"> <td>dh_nodejs_substvars</td> <td>0.14.5</td> </tr> <tr style="border-bottom-style: solid;"> <td>dh-make-node</td> <td>0.9.18</td> </tr> <tr style="border-bottom-style: solid;"> <td>getFromNpmCache</td> <td>0.14.32</td> </tr> <tr style="border-bottom-style: solid;"> <td>mjs2cjs</td> <td>0.12.3</td> </tr> <tr style="border-bottom-style: solid;"> <td>mjs2cjs -a</td> <td>0.14.14</td> </tr> <tr style="border-bottom-style: solid;"> <td>pkgjs</td> <td>0.15.21</td> </tr> <tr style="border-bottom-style: solid;"> <td>pkgjs-audit</td> <td>0.11.2</td> </tr> <tr style="border-bottom-style: solid;"> <td>pkgjs-depends</td> <td>0.9.54</td> </tr> <tr style="border-bottom-style: solid;"> <td>pkgjs-depends --graph</td> <td>0.14.34</td> </tr> <tr style="border-bottom-style: solid;"> <td>pkgjs-install</td> <td>0.14.20</td> </tr> <tr style="border-bottom-style: solid;"> <td>pkgjs-install-minimal</td> <td>0.14.27</td> </tr> <tr style="border-bottom-style: solid;"> <td>pkgjs-ln</td> <td>0.9.76</td> </tr> <tr style="border-bottom-style: solid;"> <td>pkgjs-lerna</td> <td>0.15.13</td> </tr> <tr style="border-bottom-style: solid;"> <td>pkgjs-ls</td> <td>0.9.30</td> </tr> <tr style="border-bottom-style: solid;"> <td>pkgjs-main</td> <td>0.9.76</td> </tr> <tr style="border-bottom-style: solid;"> <td>pkgjs-pjson</td> <td>0.9.76</td> </tr> <tr style="border-bottom-style: solid;"> <td>pkgjs-run</td> <td>0.14.22</td> </tr> <tr> <td>pkgjs-utils</td> <td>0.9.75</td> </tr>
</table>
<table style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td>FEATURE</td> <td>Minimal version</td> </tr> <tr style="border-bottom-style: solid;"> <td>additional_components</td> <td>0.9.11</td> </tr> <tr style="border-bottom-style: solid;"> <td>auto build (grunt)</td> <td>0.9.3</td> </tr> <tr style="border-bottom-style: solid;"> <td>autopkgtest skip</td> <td>0.9.30</td> </tr> <tr style="border-bottom-style: solid;"> <td>auto-install (arch-dep)</td> <td>0.9.27</td> </tr> <tr style="border-bottom-style: solid;"> <td>build order</td> <td>0.9.10</td> </tr> <tr style="border-bottom-style: solid;"> <td>dh-sequence-nodejs</td> <td>0.9.41</td> </tr> <tr style="border-bottom-style: solid;"> <td>follow lerna.json#useWorkspaces</td> <td>0.14.8</td> </tr> <tr style="border-bottom-style: solid;"> <td>.npmignore support</td> <td>0.9.53</td> </tr> <tr style="border-bottom-style: solid;"> <td>support lerna.conf</td> <td>0.12.0</td> </tr> <tr style="border-bottom-style: solid;"> <td>support workspaces</td> <td>0.12.7</td> </tr> <tr style="border-bottom-style: solid;"> <td>debian/nodejs/main</td> <td>0.9.11</td> </tr> <tr style="border-bottom-style: solid;"> <td>debian/tests/test_modules</td> <td>0.9.33</td> </tr> <tr style="border-bottom-style: solid;"> <td>debian/build_modules</td> <td>0.9.33</td> </tr> <tr style="border-bottom-style: solid;"> <td>${nodejs:BuiltUsing}</td> <td>0.11.8</td> </tr> <tr style="border-bottom-style: solid;"> <td>${nodejs:Provides}</td> <td>0.9.10</td> </tr> <tr style="border-bottom-style: solid;"> <td>${nodejs:Version}</td> <td>0.9.38</td> </tr> <tr style="border-bottom-style: solid;"> <td>${nodeFoo:Provides}</td> <td>0.14.5</td> </tr> <tr style="border-bottom-style: solid;"> <td>ordered_components_list</td> <td>0.15.13</td> </tr> <tr> <td>packages_list</td> <td>0.15.13</td> </tr>
</table> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright Yadd &lt;yadd@debian.org&gt;</p>
<p>This library is free software; you can redistribute it and/or modify <br/> it under the terms of the GNU General Public License as published by <br/> the Free Software Foundation; either version 2, or (at your option) <br/> any later version.</p>
<p>This program is distributed in the hope that it will be useful, <br/> but WITHOUT ANY WARRANTY; without even the implied warranty of <br/> MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the <br/> GNU General Public License for more details.</p>
<p>On Debian systems, the complete text of version 2 of the GNU General <br/> Public License can be found in `/usr/share/common-licenses/GPL-2'. <br/> If not, see <a href="http://www.gnu.org/licenses/"><i>GNU licenses</i></a>;</p>

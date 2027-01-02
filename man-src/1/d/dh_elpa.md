---
title: "dh_elpa(1)"
name: "dh_elpa"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_elpa/"
description: "dh_elpa – install emacs lisp packages into package build directories"
---

<p>dh_elpa – install emacs lisp packages into package build directories</p> <h2>SYNOPSIS</h2>
<pre><code>dh_elpa [debhelper options] [pkg-file]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_elpa</b> is a debhelper program that is responsible for installing elpa style emacs lisp packages into package build directories.</p>
<p><b>dh_elpa</b> will attempt to run ERT and Buttercup test suites using <b>dh_elpa_test</b>(1) if the debhelper compat level is 10 or higher. This will override <b><a href="/docs/linux/man/1-dh_auto_test/">dh_auto_test</a></b>(1). To disable this behaviour, or tweak it if it is failing to run the tests as they should be run, see <b>dh_elpa_test</b>(1).</p> <h2>FILES</h2>
<dl> 
<dt>debian/<i>package</i>.elpa</dt> 
 
<dt>debian/elpa</dt> 
<dd>List of files to be installed into <i>package</i> (respectively into the first binary package) as an elpa package. The format is a set of lines, where each line is either (i) a single filename or glob, or (ii) a space-separated list of one or more filenames or globs, followed by the name of a destination subdirectory (which should not begin with a slash). <p>For lines with a single file or glob, <b>dh_elpa</b> will install matching file(s) into the top level elpa package directory.</p> <p>For lines which include a destination subdirectory, <b>dh_elpa</b> will install matching file(s) into the named subdirectory.</p> <p>Only elisp files in the top level elpa package directory will be automatically byte-compiled.</p> </dd> 
<dt><i>elpa-package</i>-pkg.el</dt> 
<dd>This file contains packaging metadata for a multi-file package -- see the Emacs manual on the subject of &quot;Packaging&quot; for full details. <p>This file is often part of the upstream source, but when it is not, dh_elpa will try to create it at package build time. If it cannot, and you need to create one manually, you can add it to the upstream source, or create the file in &quot;debian/&quot; and list it in debian/<i>package</i>.elpa.</p> </dd> 
<dt><i>elpa-package</i>-autoloads.el</dt> 
<dd>This file is used by the Emacs packaging system to collect autoloads from the Emacs Lisp sources. It is usually generated at package build time, and should not usually exist in the upstream source.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--byte-compile</b>, <b>--no-byte-compile</b></dt> 
<dd>Enable (default) or disable byte compilation of installed emacs lisp files. Disabling byte compilation changes the destination directory to one that is found by the emacs package system.</dd> 
<dt><b>--emacs-loadpath</b> <i>path</i></dt> 
<dd>A colon separated list of directories to add to the Emacs load path for byte compilation (e.g. for a non elpa-* dependency).</dd> 
<dt><b>--fix-autoload-date</b>, <b>--no--fix-autoload-date</b></dt> 
<dd>Enable (default) or disable munging the dates in Emacs generated autoload files to match debian/changelog.</dd>
</dl> <h2>SUBSTVARS</h2>
<p>dh_elpa currently defines three substvars (cf. <b><a href="/docs/linux/man/5-deb-substvars/">deb-substvars</a></b>(5)) that can be used in debian/control</p>
<dl> 
<dt>${misc:Depends}</dt> 
<dd>These are dependencies needed by every dh_elpa based package.</dd> 
<dt>${elpa:Depends}</dt> 
<dd>These are dependencies on other ELPA packages as given in the Package-Requires: line of the package's main Emacs Lisp file. <p>Note that Emacs Lisp dependencies packaged outside the elpa-* dpkg namespace must be specified manually. For example, the s.el library was once provided by the binary package s-el, and at that time packages depending on it required an explicit dependency on s-el. A dependency on s.el is now fulfilled automatically by elpa-s via ${elpa:Depends}.</p> <p>If dh_elpa adds dependency elpa-x where x is an Emacs Lisp binary package outside the elpa-* namespace, please file a bug against dh_elpa to have an exclusion added.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Here is an example of using the helper in a <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1) style debian/rules</p>

<pre>    #!/usr/bin/make -f
    %:
        dh $@ --with elpa
</pre>
<p>Here is a more complex <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1) style debian/rules, where the package needs some non-dh-elpa emacs addon <i>fubar-el</i></p>

<pre>    #!/usr/bin/make -f
    %:
        dh $@ --with elpa
    override_dh_elpa:
        dh_elpa --emacs-loadpath=&quot;/usr/share/emacs/site-lisp/fubar-el&quot;
</pre>
<p>Here is an example of a binary package stanza using dh_elpa generated substvars</p>

<pre>    Package: elpa-hello
    Architecture: all
    Depends: ${misc:Depends}, ${elpa:Depends}
    Description: Emacs addon to say hello
     The Emacs editor addon likes to wave and say hello.
</pre> <h2>HINTS</h2> <h3>Specifying the package version</h3>
<p>If dh_elpa can't determine the package version by looking at *.el files (usually because upstream has failed to include the proper headers or *-pkg.el file), it will fallback to the DEB_UPSTREAM_VERSION and DEB_VERSION_UPSTREAM environment variables. An easy way to set one of these based on your latest Debian changelog entry is just to prepend the following to your rules file:</p>

<pre>    include /usr/share/dpkg/pkg-info.mk
    export DEB_VERSION_UPSTREAM
</pre>
<p>Certain Debian upstream version strings cannot be translated into version strings Emacs will accept (see the docstring for the Emacs function `version-to-list' for details). dh_elpa will error out if the version cannot be translated. You should resort to patching in a Package-Version header or adding a *-pkg.el file.</p> <h3>Specifying the Emacs package name</h3>
<p>Every Emacs package has a name (e.g. &quot;magit&quot;, &quot;circe&quot;, or &quot;tetris&quot;). For a simple package this is the filename without the '.el' extension; for a multi-file package, it is given in the &quot;*-pkg.el&quot; file. The Emacs package name is often distinct from the name of the upstream repository or the name of the Debian source package.</p>
<p><b>dh_elpa</b> needs to know what the Emacs package name is, but it does not examine the upstream source code to find it. Instead, by default, it assumes that the Emacs package name is the name of the binary package, stripped of any 'elpa-' prefix (which will be present for packages compliant with the Debian Emacsen Team addons policy (&lt;https://wiki.debian.org/EmacsenTeam&gt;).</p>
<p>To override that assumption, you can export the <b>ELPA_NAME</b> environment variable in debian/rules:</p>

<pre>    ELPA_NAME=tpp-mode
    export ELPA_NAME
</pre>
<p>You can also specify the name on a per binary package basis with &quot;ELPA_NAME_binary-package-name&quot;=tpp-mode.</p> <h3>Debian-specific Lisp customizations</h3>
<p>With <b>dh_elpa</b>, the file &quot;debian/emacsen-startup&quot; is no longer required to ensure that &quot;load-path&quot; is properly set. This means that most packages do not require a &quot;debian/emacsen-startup&quot; file at all.</p>
<p>If you do need other configuration to be executed, add the special <i>autoload cookie</i> in front of a form, and it will be run at package initialization time. This is better than using &quot;debian/emacsen-startup&quot; because the forms are then added to <i>elpa-package</i>-autoloads.el, rather than a file in &quot;/etc/&quot;, as the contents of &quot;debian/emacsen-startup&quot; was. This simplifies package maintenance.</p>
<p>These cookies can either annotate upstream source, or be added (along with the relevant forms) to a file in &quot;debian/&quot;, by convention &quot;debian/debian-autoloads.el&quot;. That file must then be listed in debian/<i>package</i>.elpa.</p>
<dl> 
<dt>Autoload a function</dt> 
<dd>In general definitions of which functions to autoload belong in the upstream source beside the function definition.  <pre>    ;;;###autoload
    (defun hello ()
    &quot;wave in a friendly manner&quot;
    (interactive)
    ...)
    </pre> <p>One option is to patch in the autoload cookie (if needed) and send those patches upstream. If that is not possible, you can manually create the autoload form and add it to &quot;debian-autoloads.el&quot;.</p>  <pre>    ;;;###autoload
    (autoload 'hello &quot;goodbye.el&quot; &quot;wave in a friendly manner&quot; t)
    </pre> </dd> 
<dt>Other customizations</dt> 
<dd>Other customizations (e.g. key bindings or setting variables) can be handled similarly to autoloading functions.  <pre>    ;;;###autoload
    (setq the-package-setting 42)
    </pre> <p>The Emacs package system will copy an arbitrary (non-defun) form to the package autoloads file. Changing the behaviour of the package (as opposed to making it work) should in most cases happen in upstreamed patches.</p> </dd>
</dl>

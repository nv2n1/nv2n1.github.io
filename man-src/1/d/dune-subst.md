---
title: "dune-subst(1)"
name: "dune-subst"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dune-subst/"
description: "dune-subst – Substitute watermarks in source files."
---

<p>dune-subst – Substitute watermarks in source files.</p> <h2>SYNOPSIS</h2>
<pre><code>dune subst [--build-info] [OPTION]…</code></pre><h2>DESCRIPTION</h2>
<p>Substitute <b>%%ID%%</b> strings in source files, in a similar fashion to what topkg does in the default configuration.</p>
<p>This command is only meant to be called when a user pins a package to its development version. Especially it replaces <b>%%VERSION%%</b> strings by the version obtained from the vcs. Currently only git is supported and the version is obtained from the output of:</p>

<pre>  $ git describe --always --dirty --abbrev=7</pre>
<p><b>dune subst</b> substitutes the variables that topkg substitutes with the default configuration:</p>

<p>- <b>%%NAME%%</b>, the name of the project (from the dune-project file)</p>

<p>- <b>%%VERSION%%</b>, output of <b>git describe --always --dirty --abbrev=7</b></p>

<p>- <b>%%VERSION_NUM%%</b>, same as <b>%%VERSION%%</b> but with a potential leading 'v' or 'V' dropped</p>

<p>- <b>%%VCS_COMMIT_ID%%</b>, commit hash from the vcs</p>

<p>- <b>%%PKG_MAINTAINER%%</b>, contents of the <b>maintainer:</b> field from the opam file</p>

<p>- <b>%%PKG_AUTHORS%%</b>, contents of the <b>authors:</b> field from the opam file</p>

<p>- <b>%%PKG_HOMEPAGE%%</b>, contents of the <b>homepage:</b> field from the opam file</p>

<p>- <b>%%PKG_ISSUES%%</b>, contents of the <b>issues:</b> field from the opam file</p>

<p>- <b>%%PKG_DOC%%</b>, contents of the <b>doc:</b> field from the opam file</p>

<p>- <b>%%PKG_LICENSE%%</b>, contents of the <b>license:</b> field from the opam file</p>

<p>- <b>%%PKG_REPO%%</b>, contents of the <b>repo:</b> field from the opam file</p>
<p>In order to call <b>dune subst</b> when your package is pinned, add this line to the <b>build:</b> field of your opam file:</p>

<pre>  [dune &quot;subst&quot;] {pinned}</pre>
<p>Note that this command is meant to be called only from opam files and behaves a bit differently from other dune commands. In particular it doesn't try to detect the root and must be called from the root of the project.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--build-info</b></dt> 
<dd>Show build information.</dd>
</dl> <h2>COMMON OPTIONS</h2>
<p>These options are common to all commands.</p>
<dl> 
<dt><b>--debug-backtraces</b></dt> 
<dd>Always print exception backtraces.</dd> 
<dt><b>--help</b>[=<i>FMT</i>] (default=<b>auto</b>)</dt> 
<dd>Show this help in format <i>FMT</i>. The value <i>FMT</i> must be one of <b>auto</b>, <b>pager</b>, <b>groff</b> or <b>plain</b>. With <b>auto</b>, the format is <b>pager</b> or <b>plain</b> whenever the <b>TERM</b> env var is <b>dumb</b> or undefined.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>MORE HELP</h2>
<p>Use `<b>dune</b> <i>COMMAND</i> --help' for help on a single command.</p> <h2>EXIT STATUS</h2>
<p><b>dune subst</b> exits with:</p>
<dl> 
<dt>0</dt> 
<dd>on success.</dd> 
<dt>1</dt> 
<dd>if an error happened.</dd> 
<dt>130</dt> 
<dd>if it was interrupted by a signal.</dd>
</dl> <h2>BUGS</h2>
<p>Check bug reports at https://github.com/ocaml/dune/issues</p> <h2>SEE ALSO</h2>
<p>dune(1)</p>
